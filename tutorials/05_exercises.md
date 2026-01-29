# MDAnalysis実習課題

このファイルには、MDAnalysisの理解を深めるための追加課題が含まれています。
チュートリアルで学んだ内容を応用して、水分子系の解析をさらに深めてみましょう。

## 前提知識

チュートリアルでは以下を学びました：
- 02: RDFとMSDの計算、CSVファイルへの出力
- 03: RDFの可視化と第一近接ピークの解析
- 04: scikit-learnを使った線形フィッティングで拡散係数を計算

---

## 課題1: H-H間のRDFを計算

O-O間のRDFだけでなく、H-H間のRDFを計算してみてください。

```python
# ヒント: 
# hydrogens = u.select_atoms("name H1 H2")
# rdf_hh = InterRDF(hydrogens, hydrogens)
```

### 考察ポイント
- O-O間のRDFとH-H間のRDFの違いは何ですか？
- 第一ピークの位置の違いから何がわかりますか？

---

## 課題2: O-H間のRDFを計算（水素結合の解析）

O原子とH原子の間のRDFを計算してください。これは水素結合の情報を含みます。

```python
# ヒント:
# oxygens = u.select_atoms("name OH2")
# hydrogens = u.select_atoms("name H1 H2")
# rdf_oh = InterRDF(oxygens, hydrogens)
```

### 考察ポイント
- 第一ピークの位置（約1.8Å付近）は何を表していますか？
- 配位数の計算から、1つの酸素原子に何個の水素原子が近接していますか？

---

## 課題3: 拡散係数の異方性解析

x, y, z方向別にMSDを計算し、拡散係数の異方性を調べてください。

```python
# ヒント: EinsteinMSD で msd_type を指定
# msd_x = EinsteinMSD(u, select="name OH2", msd_type="x")
# msd_y = EinsteinMSD(u, select="name OH2", msd_type="y")
# msd_z = EinsteinMSD(u, select="name OH2", msd_type="z")
```

### 考察ポイント
- 等方的な系（バルク水）ではDx ≈ Dy ≈ Dz になるはずです
- 異方性がある場合、それは何を意味しますか？

---

## 課題4: カスタム解析スクリプトの作成

`exercises.py`ファイルを作成して、上記の課題を解いてください。

実行方法:
```bash
cd tutorials
python exercises.py
```

### 出力形式
- 計算結果はCSVファイルに出力
- グラフはPNGファイルとして保存
- scikit-learnの`LinearRegression`を使ってフィッティング

---

## ボーナス課題: 速度自己相関関数（VACF）

速度自己相関関数を計算し、Green-Kuboの式から拡散係数を求めてください。

```python
# ヒント: VACFの計算（概念的なコード）
# velocities = []
# for ts in u.trajectory:
#     velocities.append(selection.velocities.copy())
# 
# VACF(t) = <v(0)·v(t)>
# D = (1/3) ∫₀^∞ VACF(t) dt
```

### 考察ポイント
- Einstein関係式とGreen-Kubo関係式の違い
- 両方の方法で得られたDの比較

---

## 参考文献

- [MDAnalysis Documentation](https://docs.mdanalysis.org/)
- [scikit-learn LinearRegression](https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.LinearRegression.html)
- Allen & Tildesley, "Computer Simulation of Liquids" (Oxford University Press)
