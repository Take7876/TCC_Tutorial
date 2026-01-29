# Linuxコマンド基礎チュートリアル

このチュートリアルでは、よく使われるLinuxコマンドの基本操作を学びます。

## 目次
1. [ファイルとディレクトリの操作](#1-ファイルとディレクトリの操作)
2. [ファイルの内容を見る](#2-ファイルの内容を見る)
3. [ファイルの検索](#3-ファイルの検索)
4. [パイプとリダイレクト](#4-パイプとリダイレクト)
5. [実習課題](#5-実習課題)

---

## 1. ファイルとディレクトリの操作

### 現在のディレクトリを確認
```bash
pwd
```
現在いるディレクトリのフルパスを表示します（Print Working Directory）。

### ディレクトリの内容を表示
```bash
ls          # 基本的なリスト表示
ls -l       # 詳細情報を含めて表示
ls -la      # 隠しファイルも含めて表示
ls -lh      # ファイルサイズを人間が読みやすい形式で表示
```

### ディレクトリの移動
```bash
cd tutorials           # tutorialsディレクトリに移動
cd ..                 # 一つ上のディレクトリに移動
cd ~                  # ホームディレクトリに移動
cd -                  # 直前のディレクトリに戻る
```

### ディレクトリの作成
```bash
mkdir practice        # practiceディレクトリを作成
mkdir -p dir1/dir2/dir3  # 親ディレクトリも含めて作成
```

### ファイルのコピー、移動、削除
```bash
cp file1.txt file2.txt     # ファイルをコピー
cp -r dir1 dir2            # ディレクトリを再帰的にコピー
mv file1.txt newname.txt   # ファイル名を変更（移動）
rm file.txt                # ファイルを削除
rm -r directory            # ディレクトリを削除（注意！）
```

---

## 2. ファイルの内容を見る

### ファイル全体を表示
```bash
cat file.txt              # ファイル全体を表示
less file.txt             # ページャーで表示（qで終了）
head file.txt             # 先頭10行を表示
head -n 20 file.txt       # 先頭20行を表示
tail file.txt             # 末尾10行を表示
tail -n 20 file.txt       # 末尾20行を表示
```

### ファイルの行数、単語数、文字数を数える
```bash
wc file.txt               # 行数、単語数、文字数を表示
wc -l file.txt            # 行数のみ表示
```

---

## 3. ファイルの検索

### ファイル名で検索
```bash
find . -name "*.txt"      # カレントディレクトリ以下の.txtファイルを検索
find . -type f -name "*.py"  # Pythonファイルのみを検索
```

### ファイル内容で検索
```bash
grep "keyword" file.txt           # ファイル内でキーワードを検索
grep -i "keyword" file.txt        # 大文字小文字を区別せずに検索
grep -r "keyword" .               # ディレクトリ内を再帰的に検索
grep -n "keyword" file.txt        # 行番号付きで表示
```

---

## 4. パイプとリダイレクト

### パイプ（|）: コマンドの出力を次のコマンドの入力に渡す
```bash
ls -l | grep ".txt"               # .txtを含むファイルのみ表示
cat file.txt | wc -l              # ファイルの行数を数える
ls | sort | head -n 5             # 最初の5つのファイル名をソート表示
```

### リダイレクト: 出力をファイルに保存
```bash
ls -l > output.txt                # 出力をファイルに保存（上書き）
ls -l >> output.txt               # 出力をファイルに追記
cat file1.txt file2.txt > merged.txt  # 複数ファイルを結合
```

---

## 5. 実習課題

以下の課題に取り組んでみましょう：

### 課題1: ディレクトリ構造の作成
```bash
# 1. practiceディレクトリを作成
mkdir practice
cd practice

# 2. data, scripts, results の3つのサブディレクトリを作成
mkdir data scripts results

# 3. 構造を確認
ls -l
```

### 課題2: ファイル操作
```bash
# 1. dataディレクトリにtest.txtファイルを作成
echo "This is a test file" > data/test.txt

# 2. ファイルの内容を確認
cat data/test.txt

# 3. ファイルをコピー
cp data/test.txt data/test_backup.txt

# 4. 結果を確認
ls -l data/
```

### 課題3: パイプとフィルタリング
```bash
# 1. カレントディレクトリのファイル一覧を取得し、行数を数える
ls -l | wc -l

# 2. .mdファイルのみを検索して表示
find . -name "*.md" -type f

# 3. tutorialsディレクトリ内のすべてのファイルで"MDAnalysis"という単語を検索
grep -r "MDAnalysis" ../tutorials/
```

---

## よく使うコマンド一覧

| コマンド | 説明 |
|---------|------|
| `pwd` | 現在のディレクトリを表示 |
| `ls` | ファイル一覧を表示 |
| `cd` | ディレクトリを移動 |
| `mkdir` | ディレクトリを作成 |
| `cp` | ファイルをコピー |
| `mv` | ファイルを移動/名前変更 |
| `rm` | ファイルを削除 |
| `cat` | ファイル内容を表示 |
| `grep` | テキストを検索 |
| `find` | ファイルを検索 |
| `wc` | 行数/単語数を数える |
| `head` | ファイルの先頭を表示 |
| `tail` | ファイルの末尾を表示 |

---

## 次のステップ

Linuxコマンドの基礎を学んだら、次は[MDAnalysis入門](02_mdanalysis_basics.ipynb)に進みましょう！

## 参考リンク

- [Linux Command Line Basics](https://ubuntu.com/tutorials/command-line-for-beginners)
- [GNU Coreutils Manual](https://www.gnu.org/software/coreutils/manual/)
