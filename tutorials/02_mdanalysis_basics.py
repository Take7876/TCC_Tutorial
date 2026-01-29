"""
MDAnalysis基礎チュートリアル - RDF・MSD解析とデータ出力
======================================================

このスクリプトでは、MDAnalysisを使った溶媒系（水）のMDシミュレーションデータの
基本的な解析を行い、結果をCSVファイルに出力します。

解析内容:
    - 動径分布関数 (RDF) の計算 → rdf_data.csv
    - 平均二乗変位 (MSD) の計算 → msd_data.csv

実行方法:
    python 02_mdanalysis_basics.py

必要なライブラリ:
    - MDAnalysis
    - NumPy
"""

# =============================================================================
# 1. ライブラリのインポート
# =============================================================================
import MDAnalysis as mda
from MDAnalysis.analysis import rdf, msd
from MDAnalysis.tests.datafiles import waterPSF, waterDCD
import numpy as np

print("=" * 70)
print("MDAnalysis基礎チュートリアル - RDF・MSD解析")
print("=" * 70)
print(f"MDAnalysisバージョン: {mda.__version__}\n")


# =============================================================================
# 2. データの読み込み
# =============================================================================
print("\n--- 2. データの読み込み ---")
print("水分子系のトラジェクトリデータを読み込みます。\n")

# Universeオブジェクトの作成
u = mda.Universe(waterPSF, waterDCD)

print(f"総原子数: {len(u.atoms)}")
print(f"残基数（水分子数）: {len(u.residues)}")
print(f"フレーム数: {len(u.trajectory)}")
print(f"タイムステップ: {u.trajectory.dt} ps")
print(f"総シミュレーション時間: {u.trajectory.totaltime:.2f} ps")


# =============================================================================
# 3. 原子の選択
# =============================================================================
print("\n--- 3. 原子の選択 ---")

# 酸素原子のみを選択（TIP3水モデルでは 'OH2' または 'name O*'）
oxygen = u.select_atoms("name OH2")
if len(oxygen) == 0:
    # 代替案：ワイルドカード使用
    oxygen = u.select_atoms("name O*")
if len(oxygen) == 0:
    # 代替案：タイプ指定
    oxygen = u.select_atoms("type O*")

print(f"酸素原子数: {len(oxygen)}")
if len(oxygen) == 0:
    print("エラー: 酸素原子が見つかりません。")
    print("データの原子命名体系を確認してください。")
    exit(1)


# =============================================================================
# 4. 動径分布関数 (RDF) の計算
# =============================================================================
print("\n--- 4. 動径分布関数 (RDF) の計算 ---")
print("水分子の酸素-酸素間の動径分布関数を計算します。\n")

# O-O RDFの計算
rdf_OO = rdf.InterRDF(
    oxygen, oxygen,
    nbins=75,
    range=(0.0, 15.0),
    exclusion_block=(1, 1)
)
rdf_OO.run()

# 結果の取得
rdf_bins = rdf_OO.results.bins
rdf_values = rdf_OO.results.rdf

# 無効な値をNaNに設定してから除去
rdf_values = np.where(np.isfinite(rdf_values) & (rdf_values >= 0), rdf_values, np.nan)

# 統計値の計算
valid_values = rdf_values[np.isfinite(rdf_values)]
if len(valid_values) > 0:
    rdf_mean = np.nanmean(rdf_values)
    rdf_std = np.nanstd(rdf_values)
    # 異常な外れ値を除去（平均±3σ以外を削除）
    rdf_values = np.where(
        np.abs(rdf_values - rdf_mean) <= 3 * rdf_std,
        rdf_values,
        np.nan
    )

print(f"RDF計算完了")
print(f"第一ピーク位置: {rdf_bins[np.nanargmax(rdf_values)]:.2f} Å")
print(f"第一ピーク値: {np.nanmax(rdf_values):.4f}")

# CSVファイルに保存
rdf_data = np.column_stack((rdf_bins, rdf_values))
np.savetxt('rdf_data.csv', rdf_data, delimiter=',', 
           header='r(Angstrom),g(r)', comments='')
print("RDFデータを 'rdf_data.csv' に保存しました。")


# =============================================================================
# 5. 平均二乗変位 (MSD) の計算
# =============================================================================
print("\n--- 5. 平均二乗変位 (MSD) の計算 ---")
print("水分子の酸素原子のMSDを計算します。\n")

# フレーム数が少ない場合は警告を出す
if len(u.trajectory) < 50:
    print(f"警告: フレーム数が少なくなっています（{len(u.trajectory)}フレーム）")
    print("      正確なMSD計算には最低50フレーム以上が推奨されます。")
    print(f"      統計平均: {len(oxygen)}粒子")

# MSDの計算
# fft=False を使用してより安定した計算を行う（小さいデータセット向け）
MSD_analysis = msd.EinsteinMSD(oxygen, select='all', msd_type='xyz', fft=False)
MSD_analysis.run()

# 結果の取得
# ラグタイムを計算（タイムステップ × フレーム数）
lagtimes = np.arange(len(MSD_analysis.results.timeseries)) * u.trajectory.dt
msd_values = MSD_analysis.results.timeseries

# MSD値をクリップして、異常値を除去（負の値は物理的に不可能）
msd_values = np.maximum(msd_values, 0)

# 各ラグタイムでの統計情報を出力
print(f"MSD計算完了")
print(f"粒子数: {len(oxygen)}")
print(f"フレーム数: {len(u.trajectory)}")
print(f"統計サンプル数: {len(oxygen)} 粒子 × {len(u.trajectory)} フレーム = {len(oxygen) * len(u.trajectory)} 組み合わせ")
print(f"最大ラグタイム: {lagtimes[-1]:.2f} ps")

# ラグタイム、MSD値の分布を確認
valid_idx = msd_values > 0
if np.sum(valid_idx) > 0:
    print(f"有効なMSD値: {np.sum(valid_idx)}/{len(msd_values)} ")
    print(f"MSD範囲: {np.min(msd_values[valid_idx]):.6f} - {np.max(msd_values):.6f} Å²")
else:
    print("警告: すべてのMSD値が0です。")
print(f"時間範囲: {lagtimes[0]:.2f} - {lagtimes[-1]:.2f} ps")
print(f"最大MSD: {msd_values[-1]:.4f} Å²")

# 線形性の評価
if len(msd_values) > 2:
    # MSD vs時間の線形フィッティング
    time_fit = lagtimes[lagtimes > 0]
    msd_fit = msd_values[:len(time_fit)]
    if len(time_fit) > 1:
        # 線形回帰で傾きを計算
        slope = np.polyfit(time_fit, msd_fit, 1)[0]
        print(f"MSD線形傾き（平均）: {slope:.6f} Å²/ps")
        if slope < 0.001:
            print("警告: MSD傾きが非常に小さいです。")
            print("      分子の動きが小さすぎるか、統計が不足している可能性があります。")

# データ品質の確認
if np.max(msd_values) < 0.01:
    print("警告: MSD値が非常に小さいです（< 0.01 Å²）")
    print("      シミュレーションが短すぎるか、原子の運動が小さい可能性があります。")

print("\n注意:")
print("  このサンプルデータはチュートリアル用です。")
print("  本来のMSD計算には500～1000フレーム以上の長いトラジェクトリが必要です。")

# CSVファイルに保存
msd_data = np.column_stack((lagtimes, msd_values))
np.savetxt('msd_data.csv', msd_data, delimiter=',',
           header='time(ps),MSD(Angstrom^2)', comments='')
print("MSDデータを 'msd_data.csv' に保存しました。")


# =============================================================================
# まとめ
# =============================================================================
print("\n" + "=" * 70)
print("まとめ")
print("=" * 70)
print("""
解析完了！以下のファイルが生成されました：

  - rdf_data.csv : 動径分布関数 g(r) のデータ
  - msd_data.csv : 平均二乗変位 MSD(t) のデータ

次のステップ:
  python 03_rdf_visualization.py  # RDFの可視化
  python 04_msd_diffusion.py      # MSDから拡散係数を計算

参考リンク:
  - MDAnalysis公式ドキュメント: https://docs.mdanalysis.org/
""")
print("=" * 70)
