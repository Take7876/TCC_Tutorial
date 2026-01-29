# TCC_Tutorial

MDAnalysisとLinuxコマンド操作のチュートリアルへようこそ！

このリポジトリは、GitHub Codespacesを使って、分子動力学シミュレーションデータの解析ツールであるMDAnalysisと、基本的なLinuxコマンド操作を学ぶためのチュートリアルです。

## 📚 チュートリアル内容

1. **Linuxコマンド基礎** - 基本的なコマンドライン操作を学ぶ
2. **MDAnalysis入門** - 分子動力学データの読み込みと基本的な解析

## 🚀 開始方法

### GitHub Codespacesで開く（推奨）

このチュートリアルは **GitHub Codespaces** で実行することを前提に作成されています。

1. このリポジトリの **"Code"** ボタンをクリック
2. **"Codespaces"** タブを選択
3. **"Create codespace on main"** をクリック

数分待つと、ブラウザ内でVS Codeが起動し、以下が自動的にセットアップされます：
- Python 3.11環境
- MDAnalysisと必要なライブラリ
- ターミナル環境

**セットアップ後の確認：**
```bash
# Pythonバージョンの確認
python --version

# MDAnalysisのインストール確認
python -c "import MDAnalysis; print(MDAnalysis.__version__)"
```

### ローカル環境で実行

```bash
# リポジトリのクローン
git clone https://github.com/Take7876/TCC_Tutorial.git
cd TCC_Tutorial

# 依存関係のインストール
pip install -r requirements.txt
```

## 📖 チュートリアルを始める

### ステップ0: 環境構築（重要！）
初めての方は、必ず[Step 0: 環境構築ガイド](tutorials/00_step0_environment_setup.md)を読んで、以下を確認してください：
- GitHub Codespacesの自動インストール機能
- requirements.txt による依存関係の確認
- インストール完了の確認方法

### ステップ1: Linuxコマンドの基礎を学ぶ
[Step 1: Linuxコマンド基礎](tutorials/01_linux_basics.md)を開いて、基本的なコマンドライン操作を学びましょう。

このマークダウンファイルには以下が含まれています：
- ターミナルの基本的な使い方
- よく使うコマンド（ls, cd, pwd, mkdir など）
- ファイル操作の実践的な例

GitHub Codespacesの下部にあるターミナルで、実際にコマンドを実行しながら進めることができます。

### ステップ2: MDAnalysisの理論を理解する（推奨）
本格的に解析する前に、[MDAnalysis理論解説](tutorials/02_mdanalysis_theory.md)を読んで、以下について理解しましょう：
- 動径分布関数（RDF）とは何か
- 平均二乗変位（MSD）と拡散係数の関係
- ターンバーテンポ水系の構造

このドキュメントを読むことで、スクリプトの処理内容がより深く理解できます。

### ステップ3: MDAnalysisで解析を実行する
次に、[Step 2: MDAnalysis入門](tutorials/02_mdanalysis_basics.py)のPythonスクリプトで、実際に解析を実行します。

ターミナルで以下のコマンドを順番に実行します：
```bash
cd tutorials

# 1. RDFとMSDを計算してCSVファイルを出力
python 02_mdanalysis_basics.py

# 2. RDFを可視化
python 03_rdf_visualization.py

# 3. MSDから拡散係数Dを計算（scikit-learn使用）
python 04_msd_diffusion.py
```

スクリプトが実行され、以下が生成されます：
- `rdf_data.csv` : RDFデータ
- `msd_data.csv` : MSDデータ
- `water_rdf_OO.png` : RDFプロット
- `water_msd.png` : MSD・拡散係数プロット

### ステップ4: 実習課題に挑戦
基礎を学んだら、[Step 5: 実習課題](tutorials/05_exercises.md)に挑戦しましょう。

このマークダウンファイルには以下の課題が含まれています：
- 既存スクリプトの応用問題
- RDF・MSDの異なるパラメータでの計算
- 結果の考察問題

自分のスクリプトを書いて、新しい分析に挑戦できます。

### 付録: 統計的考慮事項
このチュートリアルのサンプルデータは学習用に設計されています。実際の解析で気をつけるべき統計的な側面については、[統計的考慮事項](tutorials/06_statistical_considerations.md)を参照してください。

このドキュメントでは以下について詳しく説明しています：
- サンプルデータの統計的制限
- アンサンブル平均と時間平均について
- より正確な解析に必要な条件
- 自分のデータで行うべきチェック

## 必要要件

**推奨環境: GitHub Codespaces** ☁️

このチュートリアルはGitHub Codespacesでの実行を想定しています。ローカル環境でのインストールは不要です。

<details>
<summary>ローカル環境で実行する場合</summary>

- Python 3.8以上
- MDAnalysis
- NumPy
- Matplotlib
- scikit-learn

すべての依存関係は`requirements.txt`に記載されています。

```bash
pip install -r requirements.txt
```
</details>

## 📁 プロジェクト構造

```
TCC_Tutorial/
├── .devcontainer/                 # Codespaces設定
├── tutorials/                      # チュートリアルファイル
│   ├── 00_step0_environment_setup.md       # 環境構築ガイド（最初に読む！）
│   ├── 01_linux_basics.md                  # Linuxコマンド基礎
│   ├── 02_mdanalysis_theory.md             # MDAnalysis理論解説
│   ├── 02_mdanalysis_basics.py             # RDF・MSD計算（データ出力）
│   ├── 03_rdf_visualization.py             # RDF可視化
│   ├── 04_msd_diffusion.py                 # 拡散係数計算（sklearn）
│   ├── 05_exercises.md                     # 実習課題
│   └── 06_statistical_considerations.md    # 統計的考慮事項（参考資料）
├── data/                           # サンプルデータ
├── requirements.txt                # Python依存関係
└── README.md                       # このファイル
```