"""
MSD解析と拡散係数計算チュートリアル
==================================

msd_data.csvファイルを読み込み、scikit-learnの線形回帰で
拡散係数Dを計算します。

理論:
    MSD = <|r(t) - r(0)|²> = 6Dt  (3次元)
    D = slope / 6

事前に実行:
    python 02_mdanalysis_basics.py

実行方法:
    python 04_msd_diffusion.py

出力:
    - water_msd.png : MSDと線形フィッティングのプロット
"""

import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
import warnings

# 日本語フォント警告を抑止
warnings.filterwarnings('ignore', category=UserWarning, message='.*Glyph.*missing from font.*')

print("=" * 70)
print("MSD解析と拡散係数計算チュートリアル")
print("=" * 70)


# =============================================================================
# 1. データの読み込み
# =============================================================================
print("\n--- 1. データの読み込み ---")

# CSVファイルからMSDデータを読み込み
try:
    data = np.loadtxt('msd_data.csv', delimiter=',', skiprows=1)
    time = data[:, 0]  # 時間 (ps)
    msd = data[:, 1]   # MSD (Å²)
    print(f"データ読み込み成功: {len(time)} データポイント")
    
    # NaN値を除去
    valid_mask = np.isfinite(msd) & np.isfinite(time)
    if not np.all(valid_mask):
        print(f"警告: {np.sum(~valid_mask)} 個の無効データを検出し、除去しました。")
        time = time[valid_mask]
        msd = msd[valid_mask]
    
    # 有効なデータが残っているかチェック
    if len(time) == 0:
        print("エラー: すべてのMSDデータが無効です。")
        print("02_mdanalysis_basics.py が正常に実行されたか確認してください。")
        exit(1)
    
    print(f"時間範囲: 0 - {time[-1]:.2f} ps")
    print(f"MSD範囲: {msd[0]:.6f} - {msd[-1]:.6f} Å²")
    
    # MSD曲線の線形性を評価
    if len(msd) > 1:
        # 1フレーム目から最後のフレーム目までの傾き
        overall_slope = (msd[-1] - msd[0]) / (time[-1] - time[0]) if time[-1] > time[0] else 0
        print(f"全体の平均傾き: {overall_slope:.6f} Å²/ps")
        
        # 前半と後半の傾きを比較して線形性を評価
        mid_idx = len(time) // 2
        if mid_idx > 1:
            slope_first = (msd[mid_idx] - msd[0]) / (time[mid_idx] - time[0])
            slope_second = (msd[-1] - msd[mid_idx]) / (time[-1] - time[mid_idx])
            linearity = abs(slope_first - slope_second) / max(abs(slope_first), abs(slope_second))
            print(f"線形性評価: {linearity*100:.1f}% (0%が完全に線形)")
        
except FileNotFoundError:
    print("エラー: msd_data.csv が見つかりません。")
    print("先に python 02_mdanalysis_basics.py を実行してください。")
    exit(1)


# =============================================================================
# 2. フィッティング範囲の決定
# =============================================================================
print("\n--- 2. Fitting Range Decision ---")
print("Select linear region of MSD for fitting.")
print("Short time: ballistic motion (MSD ∝ t²)")
print("Long time: diffusive motion (MSD ∝ t)")
print("Using middle region (20%-80%).\n")

# フィッティング範囲
fit_start_fraction = 0.2
fit_end_fraction = 0.8

start_idx = int(len(time) * fit_start_fraction)
end_idx = int(len(time) * fit_end_fraction)

time_fit = time[start_idx:end_idx]
msd_fit = msd[start_idx:end_idx]

# データ品質チェック
if np.max(msd_fit) < 0.01:
    print("警告: MSD値が非常に小さいです（< 0.01 Å²）")
    print("      シミュレーションが短すぎるか、データが不完全な可能性があります。")
    print("      バルク水系では、より長いシミュレーション軌跡が推奨されます。")

print(f"Fitting range: {time_fit[0]:.2f} - {time_fit[-1]:.2f} ps")
print(f"Data points: {len(time_fit)}")


# =============================================================================
# 3. scikit-learnによる線形フィッティング
# =============================================================================
print("\n--- 3. scikit-learn LinearRegression でフィッティング ---")

# データを2次元配列に変換（sklearn用）
X = time_fit.reshape(-1, 1)
y = msd_fit

# LinearRegressionモデルの作成とフィッティング
model = LinearRegression()
model.fit(X, y)

# フィッティング結果
slope = model.coef_[0]      # 傾き (Å²/ps)
intercept = model.intercept_ # 切片 (Å²)
r_squared = model.score(X, y)  # R²スコア

print(f"傾き (slope): {slope:.4f} Å²/ps")
print(f"切片 (intercept): {intercept:.4f} Å²")
print(f"R²スコア: {r_squared:.6f}")


# =============================================================================
# 4. 拡散係数の計算
# =============================================================================
print("\n--- 4. 拡散係数の計算 ---")
print("アインシュタインの関係式: MSD = 6Dt (3次元)")
print("D = slope / 6\n")

# 拡散係数の計算
# 単位変換: Å²/ps → cm²/s
# 1 Å² = 10⁻¹⁶ cm²
# 1 ps = 10⁻¹² s
# → 1 Å²/ps = 10⁻⁴ cm²/s

D_A2_ps = slope / 6.0  # Å²/ps
D_cm2_s = D_A2_ps * 1e-4  # cm²/s

print("=== 拡散係数 D ===")
print(f"D = {D_A2_ps:.6f} Å²/ps")
print(f"D = {D_cm2_s:.2e} cm²/s")
print(f"D = {D_cm2_s * 1e5:.4f} × 10⁻⁵ cm²/s")

# 参考値との比較
D_water_exp = 2.3e-5  # cm²/s (25°C での実験値)
D_tip3p = 5.0e-5  # cm²/s (TIP3Pモデルの典型値)

print(f"\n参考値:")
print(f"  水 (25°C, 実験値): {D_water_exp:.1e} cm²/s")
print(f"  TIP3P水モデル: {D_tip3p:.1e} cm²/s")


# =============================================================================
# 5. プロット作成
# =============================================================================
print("\n--- 5. Plot Creation ---")

plt.rcParams['figure.figsize'] = (12, 10)
plt.rcParams['font.size'] = 12

fig, axes = plt.subplots(2, 2, figsize=(12, 10))

# (1) MSD全体とフィッティング
ax1 = axes[0, 0]
ax1.plot(time, msd, linewidth=2, color='blue', label='MSD (Data)')

# フィッティング結果の描画
time_pred = np.linspace(time_fit[0], time_fit[-1], 100)
msd_pred = model.predict(time_pred.reshape(-1, 1))
ax1.plot(time_pred, msd_pred, 'r--', linewidth=2, 
         label=f'Linear Fit (D={D_cm2_s:.2e} cm²/s)')

# フィッティング範囲を示す
ax1.axvline(x=time_fit[0], color='gray', linestyle=':', alpha=0.5)
ax1.axvline(x=time_fit[-1], color='gray', linestyle=':', alpha=0.5)
ax1.fill_between([time_fit[0], time_fit[-1]], 0, max(msd)*1.1, 
                  alpha=0.1, color='green', label='Fitting Range')

ax1.set_xlabel('Time t (ps)', fontsize=12)
ax1.set_ylabel('MSD (Angstrom²)', fontsize=12)
ax1.set_title('Mean Squared Displacement (MSD) and Linear Fitting', fontsize=14)
ax1.legend(fontsize=10)
ax1.grid(True, alpha=0.3)

# (2) D(t) = MSD/6t プロット（収束確認）
ax2 = axes[0, 1]
# t=0 を避けて計算
D_time = msd[1:] / (6 * time[1:]) * 1e-4  # cm²/s
ax2.plot(time[1:], D_time, linewidth=2, color='green', alpha=0.7)
ax2.axhline(y=D_cm2_s, color='red', linestyle='--', linewidth=2,
            label=f'D = {D_cm2_s:.2e} cm²/s')
ax2.axhline(y=D_water_exp, color='blue', linestyle=':', linewidth=1.5,
            label=f'Experimental: {D_water_exp:.1e} cm²/s')

ax2.set_xlabel('Time t (ps)', fontsize=12)
ax2.set_ylabel('D(t) = MSD/6t (cm²/s)', fontsize=12)
ax2.set_title('Diffusion Coefficient Time Dependence', fontsize=14)
ax2.legend(fontsize=10)
ax2.grid(True, alpha=0.3)

# (3) Log-Log plot
ax3 = axes[1, 0]
ax3.loglog(time[1:], msd[1:], linewidth=2, color='purple', label='MSD')

# Reference lines
t_ref = np.logspace(np.log10(time[1]), np.log10(time[-1]), 50)
scale_ballistic = msd[5] / (time[5]**2)
scale_diffusive = msd[len(msd)//2] / time[len(time)//2]

ax3.loglog(t_ref, scale_ballistic * t_ref**2, 'g--', alpha=0.5, 
           linewidth=1.5, label='proportional t² (ballistic)')
ax3.loglog(t_ref, scale_diffusive * t_ref, 'r--', alpha=0.5, 
           linewidth=1.5, label='proportional t (diffusive)')

ax3.set_xlabel('Time t (ps)', fontsize=12)
ax3.set_ylabel('MSD (Angstrom²)', fontsize=12)
ax3.set_title('MSD Log-Log Plot (Scaling Check)', fontsize=14)
ax3.legend(fontsize=10)
ax3.grid(True, alpha=0.3)

# (4) Residual plot
ax4 = axes[1, 1]
msd_pred_fit = model.predict(X)
residuals = msd_fit - msd_pred_fit

ax4.scatter(time_fit, residuals, alpha=0.6, color='orange', s=15)
ax4.axhline(y=0, color='black', linestyle='-', linewidth=1)
ax4.fill_between(time_fit, -np.std(residuals)*2, np.std(residuals)*2,
                  alpha=0.2, color='gray', label='±2σ')

ax4.set_xlabel('Time t (ps)', fontsize=12)
ax4.set_ylabel('Residual (Angstrom²)', fontsize=12)
ax4.set_title('Fitting Residuals', fontsize=14)
ax4.legend(fontsize=10)
ax4.grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('water_msd.png', dpi=150, bbox_inches='tight')
print("MSD plot saved as 'water_msd.png'.")
plt.close()


# =============================================================================
# まとめ
# =============================================================================
print("\n" + "=" * 70)
print("MSD・拡散係数解析 まとめ")
print("=" * 70)
print(f"""
scikit-learn LinearRegression によるフィッティング結果:
  - 傾き: {slope:.4f} Å²/ps
  - R²スコア: {r_squared:.6f}

拡散係数:
  - D = {D_cm2_s:.2e} cm²/s
  - D = {D_cm2_s * 1e5:.4f} × 10⁻⁵ cm²/s

理論的背景:
  - アインシュタインの関係式: MSD = 6Dt (3次元)
  - 拡散係数: D = slope / 6

参考値との比較:
  - 水 (25°C, 実験値): {D_water_exp:.1e} cm²/s
  - TIP3P水モデル: {D_tip3p:.1e} cm²/s

生成ファイル:
  - water_msd.png : MSDと拡散係数のプロット
""")
print("=" * 70)
