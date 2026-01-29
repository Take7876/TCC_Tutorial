# データディレクトリ

このディレクトリには、チュートリアルで使用するサンプルデータファイルを配置します。

## 含まれるファイル

MDAnalysisの組み込みテストデータを使用するため、特別なデータファイルのダウンロードは不要です。

チュートリアル内で以下のテストデータを使用します：
- `PSF`: タンパク質構造ファイル（トポロジー情報）
- `DCD`: トラジェクトリファイル（座標の時間発展）

## 自分のデータを使用する場合

独自のMDシミュレーションデータを使用する場合は、このディレクトリに配置してください。

対応フォーマット例：
- トポロジー: PDB, PSF, GRO, TPRなど
- トラジェクトリ: DCD, XTC, TRR, NC, H5MDなど

詳細は[MDAnalysis対応フォーマット一覧](https://docs.mdanalysis.org/stable/documentation_pages/coordinates/init.html#supported-coordinate-formats)を参照してください。
