# GitHub Codespacesでの開始ガイド

このガイドでは、GitHub Codespacesを使ってチュートリアルを始める方法を説明します。

## GitHub Codespacesとは？

GitHub Codespacesは、ブラウザ上でフルの開発環境を提供するクラウドベースのサービスです。ローカルにPythonやその他のツールをインストールする必要がなく、すぐに始められます。

## 環境のセットアップ（自動）

Codespaceを作成すると、以下が自動的にインストールされます：

- ✅ Python 3.11
- ✅ MDAnalysis（分子動力学解析ライブラリ）
- ✅ NumPy、Matplotlib（数値計算・可視化）
- ✅ scikit-learn（機械学習・回帰分析）
- ✅ 必要なすべての依存関係

初回起動時に `pip install -r requirements.txt` が自動実行され、すべてのパッケージがインストールされます。

## pipによるライブラリのインストール

`pip`はPythonのパッケージ管理ツールです。必要なライブラリをインストール・管理できます。

### 基本的な使い方

```bash
# パッケージをインストール
pip install パッケージ名

# 特定のバージョンをインストール
pip install パッケージ名==バージョン

# パッケージをアップグレード
pip install --upgrade パッケージ名

# パッケージをアンインストール
pip install パッケージ名
```

### このチュートリアルで使うライブラリ

```bash
# MDAnalysis（分子動力学解析）
pip install MDAnalysis

# NumPy（数値計算）
pip install numpy

# Matplotlib（グラフ描画）
pip install matplotlib

# scikit-learn（機械学習・回帰分析）
pip install scikit-learn
```

### requirements.txtを使った一括インストール

プロジェクトで必要なライブラリは`requirements.txt`にまとめられています。

```bash
# requirements.txtの内容を確認
cat requirements.txt

# 一括インストール
pip install -r requirements.txt
```

### インストール済みパッケージの確認

```bash
# すべてのパッケージを一覧表示
pip list

# 特定のパッケージを検索
pip list | grep MDAnalysis

# パッケージの詳細情報
pip show MDAnalysis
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

## トラブルシューティング

### パッケージがインストールされていない
```bash
# 手動でインストール
pip install -r requirements.txt

# 特定のパッケージのみ
pip install MDAnalysis
```

### Pythonスクリプトが動作しない
1. Pythonがインストールされているか確認: `python --version`
2. 必要なパッケージがインストールされているか確認: `pip list | grep MDAnalysis`
3. 正しいディレクトリにいるか確認: `pwd`

### ターミナルが応答しない
- 新しいターミナルを開く: `Terminal` → `New Terminal`
- または `Ctrl + C` で現在のプロセスを中断

## 次のステップ

環境の準備ができたら、以下の順序でチュートリアルを進めてください：

1. ✅ [Linuxコマンド基礎](01_linux_basics.md) - ターミナルでコマンドを練習
2. ✅ [MDAnalysis入門](02_mdanalysis_basics.py) - 水分子の解析データを生成
3. ✅ [RDF可視化](03_rdf_visualization.py) - 動径分布関数の可視化
4. ✅ [MSD・拡散係数](04_msd_diffusion.py) - 拡散係数の計算
5. ✅ [実習課題](05_exercises.md) - 応用問題に挑戦

## 便利なショートカット

| 操作 | Windows/Linux | Mac |
|------|---------------|-----|
| ターミナルを開く | `` Ctrl + ` `` | `` Cmd + ` `` |
| コマンドパレット | `Ctrl + Shift + P` | `Cmd + Shift + P` |
| ファイル検索 | `Ctrl + P` | `Cmd + P` |
| Pythonファイルを実行 | `Ctrl + Shift + P` → "Run Python File" | `Cmd + Shift + P` → "Run Python File" |
| 保存 | `Ctrl + S` | `Cmd + S` |

## リソース

- [GitHub Codespaces ドキュメント](https://docs.github.com/ja/codespaces)
- [VS Code キーボードショートカット](https://code.visualstudio.com/shortcuts/keyboard-shortcuts-linux.pdf)
- [MDAnalysis ドキュメント](https://docs.mdanalysis.org/)

準備ができたら、チュートリアルを始めましょう！🚀
