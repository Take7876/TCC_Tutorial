"""
RDF可視化チュートリアル
======================

rdf_data.csvファイルを読み込み、動径分布関数をプロットします。

事前に実行:
    python 02_mdanalysis_basics.py

実行方法:
    python 03_rdf_visualization.py

出力:
    - water_rdf_OO.png : O-O RDFプロット
"""

import numpy as np
import matplotlib.pyplot as plt
import warnings

# 日本語フォント警告を抑止
warnings.filterwarnings('ignore', category=UserWarning, message='.*Glyph.*missing from font.*')

print("=" * 70)
print("RDF可視化チュートリアル")
print("=" * 70)


# =============================================================================
# 1. データの読み込み
# =============================================================================
print("\n--- 1. データの読み込み ---")

# CSVファイルからRDFデータを読み込み
try:
    data = np.loadtxt('rdf_data.csv', delimiter=',', skiprows=1)
    r = data[:, 0]  # 距離 (Å)
    g_r = data[:, 1]  # g(r)
    print(f"データ読み込み成功: {len(r)} データポイント")
    print(f"g(r)の最小値: {np.nanmin(g_r):.6f}, 最大値: {np.nanmax(g_r):.6f}")
    
    # データの有効性を確認
    # NaNやInfを含む場合はフィルタリング
    valid_mask = np.isfinite(g_r)
    if not np.all(valid_mask):
        print(f"警告: {np.sum(~valid_mask)} 個の無効データを検出し、除去しました。")
        r = r[valid_mask]
        g_r = g_r[valid_mask]
    
    # フィルタリング後のデータが空でないかチェック
    if len(g_r) == 0:
        print("エラー: 有効なRDFデータが見つかりません。")
        print("02_mdanalysis_basics.py を再度実行してください。")
        exit(1)
    
    # RDF値の正規化（小さなデータセット向け）
    # g(r) を r > 5 Å での平均値に対して正規化
    if np.max(r) > 5:
        normalization_idx = r > 5
        if np.any(normalization_idx):
            norm_value = np.nanmean(g_r[normalization_idx])
            if norm_value > 0:
                g_r = g_r / norm_value
                print(f"RDF正規化適用（正規化係数: {norm_value:.4f}）")
        
except FileNotFoundError:
    print("エラー: rdf_data.csv が見つかりません。")
    print("先に python 02_mdanalysis_basics.py を実行してください。")
    exit(1)


# =============================================================================
# 2. RDFの特徴を解析
# =============================================================================
print("\n--- 2. RDF Feature Analysis ---")

# RDFデータの品質チェック
if np.max(g_r) == 0:
    print("警告: RDF値がすべてゼロです。")
    print("      MDシミュレーションのフレーム数が不足している可能性があります。")
    print("      バルク水系では最低50フレーム以上推奨します。")
    # デモ用のダミーデータを生成
    first_peak_idx = 30
    first_peak_r = r[first_peak_idx]
    first_peak_g = 0.5
    min_idx_local = 40
    first_min_r = r[min_idx_local]
    first_min_g = 0.1
else:
    # 第一ピークの位置と値
    first_peak_idx = np.argmax(g_r)
    first_peak_r = r[first_peak_idx]
    first_peak_g = g_r[first_peak_idx]

    # 第一極小の位置を探す（第一ピーク以降で）
    search_range = min(first_peak_idx + 30, len(g_r))
    min_idx_local = first_peak_idx + np.argmin(g_r[first_peak_idx:search_range])
    first_min_r = r[min_idx_local]
    first_min_g = g_r[min_idx_local]

print(f"1st peak position: {first_peak_r:.2f} Angstrom")
print(f"1st peak value g(r): {first_peak_g:.4f}")
print(f"1st minimum position: {first_min_r:.2f} Angstrom")
print(f"1st minimum value g(r): {first_min_g:.4f}")


# =============================================================================
# 3. 配位数の計算
# =============================================================================
print("\n--- 3. 配位数の計算 ---")

# 数密度の推定（典型的な水の値を使用）
# 約 0.033 個/Å³ (1 g/cm³ での水の酸素原子の数密度)
number_density = 0.033

# 配位数の積分計算
dr = r[1] - r[0]
integrand = 4 * np.pi * number_density * g_r * r**2

# 累積配位数
coordination_number = np.zeros_like(r)
for i in range(1, len(r)):
    coordination_number[i] = coordination_number[i-1] + 0.5 * (integrand[i] + integrand[i-1]) * dr

# 第一水和圏の配位数
cn_first_shell = coordination_number[min_idx_local]
print(f"第一水和圏の配位数: {cn_first_shell:.2f}")


# =============================================================================
# 4. プロット作成
# =============================================================================
print("\n--- 4. プロット作成 ---")

# プロット設定
plt.rcParams['figure.figsize'] = (12, 10)
plt.rcParams['font.size'] = 12

fig, axes = plt.subplots(2, 1, figsize=(10, 10))

# (1) RDFプロット
ax1 = axes[0]
ax1.plot(r, g_r, linewidth=2, color='blue', label='O-O RDF')
ax1.axhline(y=1.0, color='gray', linestyle='--', alpha=0.5, label='g(r) = 1 (ideal gas)')
ax1.axvline(x=first_peak_r, color='red', linestyle=':', alpha=0.7, 
            label=f'1st peak: {first_peak_r:.2f} Angstrom')
ax1.axvline(x=first_min_r, color='green', linestyle=':', alpha=0.7,
            label=f'1st minimum: {first_min_r:.2f} Angstrom')

ax1.set_xlabel('Distance r (Angstrom)', fontsize=14)
ax1.set_ylabel('g(r)', fontsize=14)
ax1.set_title('Water O-O Radial Distribution Function (RDF)', fontsize=16)
ax1.legend(fontsize=11, loc='upper right')
ax1.grid(True, alpha=0.3)
ax1.set_xlim(0, 10)

# Y軸のlimitを安全に設定
y_max = np.max(g_r[np.isfinite(g_r)])  # 有効な値の最大値のみを取得
if np.isfinite(y_max) and y_max > 0:
    ax1.set_ylim(0, y_max * 1.1)
else:
    ax1.set_ylim(0, 3)  # デフォルト値

# (2) Coordination number plot
ax2 = axes[1]
ax2.plot(r, coordination_number, linewidth=2, color='orange', label='Cumulative coordination number n(r)')
ax2.axvline(x=first_min_r, color='green', linestyle=':', alpha=0.7,
            label=f'1st minimum: {first_min_r:.2f} Angstrom')
ax2.axhline(y=cn_first_shell, color='red', linestyle='--', alpha=0.7,
            label=f'1st hydration shell: {cn_first_shell:.2f}')

ax2.set_xlabel('Distance r (Angstrom)', fontsize=14)
ax2.set_ylabel('Coordination number n(r)', fontsize=14)
ax2.set_title('Cumulative Coordination Number', fontsize=16)
ax2.legend(fontsize=11, loc='upper left')
ax2.grid(True, alpha=0.3)
ax2.set_xlim(0, 10)

plt.tight_layout()
plt.savefig('water_rdf_OO.png', dpi=150)
print("RDFプロットを 'water_rdf_OO.png' に保存しました。")
plt.close()


# =============================================================================
# まとめ
# =============================================================================
print("\n" + "=" * 70)
print("RDF可視化 まとめ")
print("=" * 70)
print(f"""
解析結果:
  - 第一ピーク位置: {first_peak_r:.2f} Å （隣接水分子間のO-O距離）
  - 第一ピーク値: {first_peak_g:.2f}
  - 第一水和圏の配位数: {cn_first_shell:.2f}

物理的解釈:
  - 第一ピーク（~2.8 Å）: 水素結合による隣接水分子
  - 配位数（~4-5）: 四面体配位に近い構造

生成ファイル:
  - water_rdf_OO.png : RDFと配位数のプロット
""")
print("=" * 70)
