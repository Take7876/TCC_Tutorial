# MDAnalysisと分子動力学解析の理論

このドキュメントでは、MDAnalysisライブラリを使った分子動力学（MD）シミュレーションデータの解析について、理論的背景と実践的な使い方を説明します。

---

## 目次

1. [MDAnalysisとは](#mdanalysisとは)
2. [基本的な使い方](#基本的な使い方)
3. [動径分布関数 (RDF)](#動径分布関数-rdf)
4. [平均二乗変位 (MSD)](#平均二乗変位-msd)
5. [拡散係数の計算](#拡散係数の計算)
6. [その他の解析手法](#その他の解析手法)

---

## MDAnalysisとは

### 概要

**MDAnalysis**は、Pythonで分子動力学シミュレーションのトラジェクトリを解析するためのオープンソースライブラリです。

### 主な特徴

- 📁 **多様なファイル形式対応**: PSF, PDB, XTC, DCD, TRR など多くの形式を読み込み可能
- ⚡ **高速な解析**: NumPyベースの効率的な計算
- 🔧 **豊富な解析ツール**: RDF, MSD, 水素結合解析など組み込み機能
- 🎯 **柔軟な原子選択**: VMDスタイルの選択構文

### インストール

```bash
pip install MDAnalysis
```

---

## 基本的な使い方

### Universeオブジェクト

MDAnalysisの中心となるのが`Universe`オブジェクトです。トポロジーファイル（構造情報）とトラジェクトリファイル（座標の時系列データ）を読み込みます。

```python
import MDAnalysis as mda

# Universeの作成
u = mda.Universe('topology.psf', 'trajectory.dcd')

# 基本情報の確認
print(f"総原子数: {len(u.atoms)}")
print(f"残基数: {len(u.residues)}")
print(f"フレーム数: {len(u.trajectory)}")
print(f"タイムステップ: {u.trajectory.dt} ps")
```

### 原子選択 (AtomGroup)

特定の原子を選択するには`select_atoms()`メソッドを使用します。

```python
# 様々な選択方法
water_oxygen = u.select_atoms("name O or name OW")  # 酸素原子
protein = u.select_atoms("protein")                  # タンパク質全体
backbone = u.select_atoms("backbone")               # 主鎖
ca_atoms = u.select_atoms("name CA")                # αカーボン
residue_5 = u.select_atoms("resid 5")               # 残基番号5
```

### トラジェクトリの読み込み

```python
# フレームをイテレート
for ts in u.trajectory:
    print(f"フレーム {ts.frame}: 時間 = {ts.time} ps")
    positions = u.atoms.positions  # 現在の座標 (Å)

# 特定のフレームにジャンプ
u.trajectory[10]  # 11番目のフレームに移動
```

---

## 動径分布関数 (RDF)

### 理論的背景

**動径分布関数 (Radial Distribution Function)** $g(r)$ は、ある原子から距離 $r$ の位置に別の原子が存在する確率を、理想気体の場合と比較して表したものです。

$$g(r) = \frac{\langle n(r) \rangle}{4\pi r^2 \rho \, dr}$$

- $\langle n(r) \rangle$: 距離 $r$ から $r + dr$ の球殻内にある粒子数の平均
- $\rho$: 系の数密度（粒子数/体積）

### RDFの特徴

| 特徴 | 意味 |
|------|------|
| $g(r) = 0$ | その距離に粒子は存在しない |
| $g(r) = 1$ | 理想気体と同じ（相関なし） |
| $g(r) > 1$ | その距離に粒子が集まりやすい |
| $g(r) < 1$ | その距離に粒子が少ない |

### 水のO-O RDFの典型的なパターン

```
g(r)
  3 |    __
    |   /  \
  2 |  /    \
    | /      \____
  1 |/            ‾‾‾‾‾‾‾‾‾‾
    |
  0 |_________________________
    0  1  2  3  4  5  6  7  r(Å)
         ↑
       第一ピーク (~2.75 Å)
       最近接水分子の位置
```

- **第一ピーク（~2.75 Å）**: 最近接の水分子（水素結合）
- **第一極小（~3.5 Å）**: 第一水和圏の境界
- **第二ピーク（~4.5 Å）**: 第二水和圏

### MDAnalysisでのRDF計算

```python
from MDAnalysis.analysis import rdf

# 酸素原子を選択
oxygen = u.select_atoms("name O or name OW")

# O-O RDFの計算
rdf_OO = rdf.InterRDF(
    oxygen, oxygen,      # 2つのAtomGroup
    nbins=75,            # ビン数
    range=(0.0, 15.0),   # 距離範囲 (Å)
    exclusion_block=(1, 1)  # 自己相関を除外
)
rdf_OO.run()

# 結果の取得
r = rdf_OO.results.bins      # 距離 (Å)
g_r = rdf_OO.results.rdf     # g(r)
```

### 配位数の計算

第一水和圏内の粒子数（配位数）は、RDFを積分して求められます。

$$N(R) = 4\pi\rho \int_0^R g(r) r^2 \, dr$$

水の場合、第一水和圏の配位数は約 **4〜5** です（四面体構造）。

---

## 平均二乗変位 (MSD)

### 理論的背景

**平均二乗変位 (Mean Square Displacement)** は、粒子の拡散運動を定量化する指標です。

$$\text{MSD}(t) = \langle |\vec{r}(t) - \vec{r}(0)|^2 \rangle$$

- $\vec{r}(t)$: 時刻 $t$ での粒子の位置
- $\langle \cdots \rangle$: 全粒子・全時間原点での平均

### MSDの時間発展

MSDの時間依存性は、粒子の運動状態を反映します。

| 時間領域 | MSDの振る舞い | 運動の特徴 |
|----------|--------------|-----------|
| 短時間 | $\text{MSD} \propto t^2$ | 弾道的運動（慣性運動） |
| 中間時間 | 遷移領域 | ケージ効果 |
| 長時間 | $\text{MSD} \propto t$ | 拡散運動 |

### Log-Logプロットでの確認

```
log(MSD)
    |
    |              ___-------  傾き1（拡散）
    |         ___--
    |     ___/
    |   _/
    |  /
    | /  傾き2（弾道的）
    |/__________________________
                             log(t)
```

### MDAnalysisでのMSD計算

```python
from MDAnalysis.analysis import msd

# MSDの計算
MSD_analysis = msd.EinsteinMSD(
    oxygen,           # AtomGroup
    select='all',     # 選択した原子全て
    msd_type='xyz',   # 3次元MSD
    fft=True          # FFTで高速計算
)
MSD_analysis.run()

# 結果の取得
lagtimes = MSD_analysis.results.timeseries[:, 0]  # 時間 (ps)
msd_values = MSD_analysis.results.timeseries[:, 1]  # MSD (Å²)
```

---

## 拡散係数の計算

### アインシュタインの関係式

長時間の拡散領域では、MSDと拡散係数 $D$ の間に以下の関係が成り立ちます。

$$\text{MSD} = 2dDt$$

- $d$: 空間の次元（3次元なら $d = 3$）
- $D$: 拡散係数
- $t$: 時間

**3次元の場合**:
$$\text{MSD} = 6Dt$$
$$D = \frac{\text{slope}}{6}$$

### scikit-learnによる線形フィッティング

```python
from sklearn.linear_model import LinearRegression

# フィッティング範囲を選択（拡散領域: 20%-80%）
start_idx = int(len(time) * 0.2)
end_idx = int(len(time) * 0.8)

time_fit = time[start_idx:end_idx]
msd_fit = msd[start_idx:end_idx]

# 線形回帰
model = LinearRegression()
model.fit(time_fit.reshape(-1, 1), msd_fit)

slope = model.coef_[0]  # 傾き (Å²/ps)
r_squared = model.score(time_fit.reshape(-1, 1), msd_fit)

# 拡散係数の計算
D = slope / 6  # Å²/ps
```

### 単位変換

MDシミュレーションでは通常 Å（オングストローム）と ps（ピコ秒）を使用します。実験値と比較するために cm²/s に変換します。

$$1 \, \text{Å}^2/\text{ps} = 10^{-4} \, \text{cm}^2/\text{s}$$

**計算例**:
```python
D_A2_ps = slope / 6.0        # Å²/ps
D_cm2_s = D_A2_ps * 1e-4     # cm²/s
```

### 参考値

| 系 | 拡散係数 D (cm²/s) |
|----|-------------------|
| 水 (25°C, 実験値) | 2.3 × 10⁻⁵ |
| TIP3P水モデル | 5.0 × 10⁻⁵ |
| SPC/E水モデル | 2.4 × 10⁻⁵ |

---

## その他の解析手法

### 水素結合解析

```python
from MDAnalysis.analysis.hydrogenbonds import HydrogenBondAnalysis

hbonds = HydrogenBondAnalysis(
    u,
    donors_sel="protein and name N",
    hydrogens_sel="protein and name H",
    acceptors_sel="name O"
)
hbonds.run()
```

### RMSD（二乗平均平方根偏差）

タンパク質などの構造変化を追跡します。

```python
from MDAnalysis.analysis import rms

rmsd_analysis = rms.RMSD(
    u,
    select='backbone'
)
rmsd_analysis.run()

rmsd_values = rmsd_analysis.results.rmsd
```

### RMSF（二乗平均平方根ゆらぎ）

各原子のゆらぎ（柔軟性）を評価します。

```python
from MDAnalysis.analysis import rms

rmsf_analysis = rms.RMSF(protein)
rmsf_analysis.run()

rmsf_values = rmsf_analysis.results.rmsf
```

### 回転相関関数

分子の回転運動を解析します。

```python
from MDAnalysis.analysis import waterdynamics

rotational = waterdynamics.AngularDistribution(
    u, "name O or name OW"
)
rotational.run()
```

---

## まとめ

| 解析手法 | 物理量 | 主な用途 |
|---------|--------|---------|
| RDF | 構造相関 | 溶媒構造、配位数 |
| MSD | 拡散運動 | 拡散係数の計算 |
| RMSD | 構造変化 | タンパク質フォールディング |
| RMSF | 原子ゆらぎ | 柔軟領域の特定 |
| 水素結合解析 | 水素結合 | 相互作用の解析 |

---

## 参考リンク

- 📚 [MDAnalysis公式ドキュメント](https://docs.mdanalysis.org/)
- 📖 [MDAnalysis User Guide](https://userguide.mdanalysis.org/)
- 🔬 [MDAnalysis論文](https://doi.org/10.1002/jcc.21787)
- 🐍 [scikit-learn LinearRegression](https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.LinearRegression.html)

---

## チュートリアルとの対応

| ファイル | 内容 |
|---------|------|
| [02_mdanalysis_basics.py](02_mdanalysis_basics.py) | RDF・MSD計算とCSV出力 |
| [03_rdf_visualization.py](03_rdf_visualization.py) | RDFの可視化と配位数計算 |
| [04_msd_diffusion.py](04_msd_diffusion.py) | MSDから拡散係数を計算 |
