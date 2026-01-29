# Step 0: 環境構築ガイド

このステップでは、GitHub Codespacesを使ってチュートリアル環境をセットアップします。

## GitHub Codespacesとは？

GitHub Codespacesは、ブラウザ上でフルの開発環境を提供するクラウドベースのサービスです。ローカルにPythonやその他のツールをインストールする必要がなく、すぐに始められます。

**重要：GitHub Codespacesの自動セットアップ機能**

GitHub Codespacesでは、プロジェクトに `requirements.txt` ファイルがある場合、Codespace起動時に **自動的に** `pip install -r requirements.txt` が実行されます。つまり、Codespacesを起動するだけで必要なパッケージが自動でインストールされます！

- ✅ Codespacesを作成・起動
- ✅ requirements.txtが自動検出される
- ✅ 依存パッケージが自動インストール（数分待つだけ）
- ✅ すぐにチュートリアルを開始できる

## 環境のセットアップ

### ステップ1: 自動インストール状況の確認

Codespacesが起動した後、自動インストールが完了しているか確認します。

```bash
# requirements.txtの内容を確認
cat requirements.txt
```

**requirements.txtの内容:**
```
# Python依存関係
MDAnalysis>=2.7.0
numpy>=1.24.0
matplotlib>=3.7.0
pandas>=2.0.0

# データ処理と機械学習
scipy>=1.11.0
scikit-learn>=1.3.0

# プログレスバー表示
tqdm>=4.65.0

# MD計算用サンプルデータ
MDAnalysisTests>=2.7.0

# FFT based MSD 計算
tidynamics>=1.0.0
```

### ステップ2: インストール状況の確認

GitHub Codespacesが自動インストールを完了したか確認します。

```bash
# インストール済みパッケージを確認
pip list | grep MDAnalysis
```

**正常なインストール完了時の出力例：**
```
MDAnalysis    2.7.0
MDAnalysisTests 2.7.0
```

もし、パッケージが見つからない場合は、以下のステップ3で手動インストールしてください。

### ステップ3: 手動インストール（自動インストールが未完了の場合）

Codespacesの自動インストールが何らかの理由で完了していない場合は、以下のコマンドで手動インストールします。

```bash
# プロジェクトルートに移動
cd /workspaces/TCC_Tutorial

# requirements.txtから一括インストール
pip install -r requirements.txt
```

**インストールされるパッケージ:**
- ✅ **MDAnalysis** >= 2.7.0 - 分子動力学解析ライブラリ
- ✅ **MDAnalysisTests** >= 2.7.0 - MD計算用サンプルデータ
- ✅ **NumPy** >= 1.24.0 - 数値計算
- ✅ **Matplotlib** >= 3.7.0 - データ可視化
- ✅ **Pandas** >= 2.0.0 - データフレーム処理
- ✅ **SciPy** >= 1.11.0 - 科学計算
- ✅ **scikit-learn** >= 1.3.0 - 機械学習・回帰分析
- ✅ **tqdm** >= 4.65.0 - プログレスバー表示
- ✅ **tidynamics** >= 1.0.0 - FFT ベース MSD 計算

**実行例：**
```
$ pip install -r requirements.txt
Collecting MDAnalysis>=2.7.0
  Downloading MDAnalysis-2.7.0-...
Collecting numpy>=1.24.0
  ...
Successfully installed MDAnalysis-2.7.0 numpy-1.24.0 matplotlib-3.7.0 ...
```

### ステップ4: インストール確認

インストールが成功したか確認します。

```bash
# すべてのパッケージをリストアップ
pip list

# 重要なパッケージの確認
pip show MDAnalysis
pip show MDAnalysisTests
```

**出力例：**
```
Name: MDAnalysis
Version: 2.7.0
Summary: Analyze molecular dynamics trajectories...

Name: MDAnalysisTests
Version: 2.7.0
Summary: Test data and test modules for MDAnalysis
```

### ステップ5: サンプルデータの確認

MDAnalysisTestsから提供されるサンプルデータの場所を確認します。

```bash
# Pythonで確認
python << 'ENDPYTHON'
import MDAnalysisTests as mda_tests
print(f"✅ MDAnalysisTests正常にインストール完了")
print(f"サンプルデータが利用可能です")
ENDPYTHON
```

### ステップ6: チュートリアルスクリプトの動作確認

環境構築が完了したので、実際にチュートリアルスクリプトが動作するか確認します。

```bash
# チュートリアルディレクトリに移動
cd /workspaces/TCC_Tutorial/tutorials

# 最初のチュートリアルスクリプトを実行
python 02_mdanalysis_basics.py
```

**正常な実行の場合：**
- スクリプトが正常に実行されます
- 処理中に進捗表示が出力されます
- 最後に結果ファイル（`.csv` や `.png`）が生成されます

**エラーが出た場合：**
```
ImportError: MDAnalysisTests package not installed.
```
このエラーが出た場合は、以下のコマンドで確認・対応してください：
```bash
# MDAnalysisTests がインストールされているか確認
pip show MDAnalysisTests

# インストールされていない場合は再度インストール
pip install MDAnalysisTests
```

## pipについて

### pipの基本的な使い方

```bash
# パッケージをインストール
pip install パッケージ名

# 特定のバージョンをインストール
pip install パッケージ名==1.2.3

# パッケージをアップグレード
pip install --upgrade パッケージ名

# 複数のパッケージを一括インストール
pip install -r requirements.txt

# パッケージをアンインストール
pip uninstall パッケージ名

# インストール済みパッケージを確認
pip list
```

## 環境構築のトラブルシューティング

### MDAnalysisTests がインストールされていないエラー

**エラーメッセージ：**
```
ImportError: MDAnalysisTests package not installed.
```

**解決方法：**
```bash
# MDAnalysisTests を手動インストール
pip install MDAnalysisTests

# インストール確認
pip show MDAnalysisTests
```

このエラーが出る場合は、GitHub Codespacesの自動インストールが何らかの理由で完了していないことがあります。上記のコマンドで手動インストールしてください。

### その他のパッケージがインストールされていない場合

```bash
# 再度インストール
pip install -r requirements.txt

# 特定のパッケージのみ手動インストール
pip install MDAnalysis --upgrade
```

### Pythonのバージョン確認

```bash
python --version
# または
python3 --version
```

### パッケージの詳細情報確認

```bash
pip show MDAnalysis
pip show MDAnalysisTests
```

## VS Codeインターフェースの使い方

### 左サイドバー
- **Explorer（ファイル）**: プロジェクトのファイルとフォルダを表示
- **Search**: ファイル内のテキストを検索
- **Source Control**: Git操作
- **Extensions**: 拡張機能の管理

### 中央エリア
- **エディター**: ファイルを編集するメインエリア
- **Python実行**: `.py`ファイルを開いて実行可能

### 下部パネル
- **ターミナル**: Linuxコマンドを実行
- **問題**: コードのエラーや警告
- **出力**: 拡張機能やタスクの出力

## ターミナルの使い方

### ターミナルを開く
- メニューから: `Terminal` → `New Terminal`
- ショートカット: `` Ctrl + ` `` （バッククォート）

### 基本的なコマンド
```bash
# 現在のディレクトリを確認
pwd

# ファイル一覧を表示
ls -la

# ディレクトリを移動
cd tutorials

# Pythonスクリプトを実行
python script.py

# Pythonの対話モード
python
```

## Pythonスクリプトの実行方法

### スクリプトを開く
1. 左サイドバーの`tutorials`フォルダを開く
2. `02_mdanalysis_basics.py`をクリック

### スクリプトを実行

**方法1: ターミナルから実行（推奨）**
```bash
cd tutorials
python 02_mdanalysis_basics.py
```

**方法2: エディター右上の実行ボタン**
- ファイルを開いた状態で右上の▶️ボタンをクリック

**方法3: 右クリックメニュー**
- エディター内で右クリック → 「ターミナルでPythonファイルを実行」

### 出力の確認
- **ターミナル**: テキスト出力が表示される
- **ファイル**: プロット画像が生成される（`.png`ファイル）

## 便利なショートカット

| 操作 | Windows/Linux | Mac |
|------|---------------|-----|
| ターミナルを開く | `` Ctrl + ` `` | `` Cmd + ` `` |
| コマンドパレット | `Ctrl + Shift + P` | `Cmd + Shift + P` |
| ファイル検索 | `Ctrl + P` | `Cmd + P` |
| Pythonファイルを実行 | `Ctrl + Shift + P` → "Run Python File" | `Cmd + Shift + P` → "Run Python File" |
| 保存 | `Ctrl + S` | `Cmd + S` |

## 次のステップ

環境の準備ができたら、以下の順序でチュートリアルを進めてください：

1. ✅ **Step 0: 環境構築** (このページ) - pipで依存関係をインストール
2. ✅ [Step 1: Linuxコマンド基礎](01_linux_basics.md) - ターミナルでコマンドを練習
3. ✅ [Step 2: MDAnalysis入門](02_mdanalysis_basics.py) - 水分子の解析データを生成
4. ✅ [Step 3: RDF可視化](03_rdf_visualization.py) - 動径分布関数の可視化
5. ✅ [Step 4: MSD・拡散係数](04_msd_diffusion.py) - 拡散係数の計算
6. ✅ [Step 5: 実習課題](05_exercises.md) - 応用問題に挑戦

## リソース

- [GitHub Codespaces ドキュメント](https://docs.github.com/ja/codespaces)
- [VS Code キーボードショートカット](https://code.visualstudio.com/shortcuts/keyboard-shortcuts-linux.pdf)
- [MDAnalysis ドキュメント](https://docs.mdanalysis.org/)
- [MDAnalysisTests GitHub](https://github.com/MDAnalysis/mdanalysis)

準備ができたら、Step 1に進みましょう！🚀
