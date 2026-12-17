# チャットのワードクラウド

チャットに何度も出てくる名詞を集め、よく出る単語ほど大きく表示したPNGを作ります。付属の `sample.txt` ですぐ試せます。

## 作り方

Python 3.11と日本語を表示できるフォントが必要です。下の `/path/to/font.ttf` は手元のフォントのパスに置き換えてください。

```sh
python -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python talk.py sample.txt --font /path/to/font.ttf --output word-cloud.png
```

Windowsでは `.venv/bin/python` の代わりに `.venv\Scripts\python.exe` を使います。

入力は、日付行のあとに「時刻・名前・発言」をタブで区切ったテキストです。期間を絞るときは `--start 2026-01-01`、`--end 2026-01-31` を指定します。複数行にまたがる発言には対応していません。
