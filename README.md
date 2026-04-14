# Identify Hinatazaka46 Members

日向坂46のメンバーを写真から識別し、名前のラベルを付けた画像を生成するツールです。
[InsightFace](https://github.com/deepinsight/insightface) を使用して顔認識を行っています。

## 特徴

- **自動識別:** ディープラーニングを用いて日向坂46のメンバーを高精度で識別します。
- **アノテーション出力:** 検出されたメンバーの顔を枠で囲み、名前をラベル付けした新しい画像を生成します。
- **拡張可能なデータベース:** ローカルの画像フォルダに新しい写真を追加することで、識別対象を簡単に更新できます。

## 必要条件

- Python 3.8以上
- [InsightFace](https://github.com/deepinsight/insightface)
- OpenCV (`opencv-python`)
- NumPy
- python-dotenv
- [hinatazaka46](https://github.com/ryoryo25/hinatazaka46-python) Pythonパッケージ

## セットアップ

1.  **リポジトリのクローン:**
    ```bash
    git clone https://github.com/ryoryo25/IdentifyHinatazakaMembers.git
    cd IdentifyHinatazakaMembers
    ```

2.  **依存関係のインストール:**
    ```bash
    pip install insightface opencv-python numpy python-dotenv
    pip install "git+https://github.com/ryoryo25/hinatazaka46-python.git@$(curl -s https://api.github.com/repos/ryoryo25/hinatazaka46-python/releases/latest | jq -r '.tag_name')"
    ```

3.  **環境設定:**
    ルートディレクトリに `.env` ファイルを作成し、メンバーの画像が格納されているディレクトリを `ARTIST_PHOTO_PATH` として設定します。
    ```env
    ARTIST_PHOTO_PATH=./hinata-artist-photo
    ```

4.  **メンバーデータベースの準備:**
    `ARTIST_PHOTO_PATH` 内には、`01-mao-iguchi` のように `ID-名前` の形式で名前を付けたサブディレクトリを配置し、その中に各メンバーのアーティスト写真を保存してください。

## 使い方

`bot-header.py` スクリプトに対象となる写真のパスを引数として渡して実行します。

```bash
python bot-header.py path/to/your/photo.jpg
```

実行後の流れ：
1.  メンバーの顔データベースを初期化します（`.npy` ファイルとしてキャッシュされていない場合）。
2.  入力画像から顔を検出します。
3.  保存された特徴量に基づいてメンバーを識別します。
4.  名前ラベルを付けた新しい画像（例: `path/to/your/photo_header.jpg`）を保存します。

## プロジェクト構成

- `analyzerbase.py`: 顔分析のベースクラス。
- `analyzerif.py`: InsightFace を使用した分析の実装。
- `bot-header.py`: メンバー識別と画像生成を行うメインスクリプト。
- `constants.py`: プロジェクト定数と環境変数の読み込み。
- `hinata-artist-photo/`: メンバーの参照用写真が格納されるディレクトリ。
