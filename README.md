# チャットのワードクラウド

日付行とタブ区切りの発言から名詞を集計し、ワードクラウドを画像にします。架空のサンプルを用意しました。

## 制作状況

開発版。入力・期間・フォント・出力先を指定できるようにしました。

## 動作環境

Python 3.11。Windowsは仮想環境内の `python`、macOS/Linuxは同じく `python` で起動します。 Janome、wordcloud、利用可能な日本語フォント。

## 実行方法

リポジトリ直下で実行します。Windowsではコマンド内の `.venv/bin/python` を `.venv\Scripts\python.exe` に読み替えてください。

```sh
python -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python talk.py sample.txt --font /path/to/font.ttf --output word-cloud.png
```

## 制約と残作業

対応するログ形式は README のサンプルと同じ形式です。改行を含む発言や別形式のログの対応が残っています。
