import argparse
import re
import unicodedata
from datetime import datetime
from janome.tokenizer import Tokenizer
from wordcloud import WordCloud
from collections import Counter

parser = argparse.ArgumentParser()
parser.add_argument("input")
parser.add_argument("--font", required=True)
parser.add_argument("--output", default="word-cloud.png")
parser.add_argument("--start", type=datetime.fromisoformat, default=datetime.min)
parser.add_argument("--end", type=datetime.fromisoformat, default=datetime.max)
args = parser.parse_args()
START_DATE, END_DATE = args.start, args.end

# テキスト読み込み
with open(args.input, encoding='utf-8') as f:
    raw = f.readlines()

clean_text_list = []
current_date = None

# LINE形式の判定
date_pattern = re.compile(r'(\d{4}/\d{1,2}/\d{1,2})')
line_pattern = re.compile(r'(\d{1,2}:\d{1,2})\t(.+?)\t(.+)')

for line in raw:
    line = line.strip()

    # 日付行の判定
    d = date_pattern.match(line)
    if d:
        current_date = datetime.strptime(d.group(1), "%Y/%m/%d")
        continue

    # current_date がまだ無い＝日付判定不能な行 →スキップ
    if current_date is None:
        continue

    # 指定期間外 →スキップ
    if not (START_DATE <= current_date <= END_DATE):
        continue

    # 発言行の判定
    m = line_pattern.match(line)
    if m:
        text = m.group(3)  # 発言者名(2番目)は完全無視
        clean_text_list.append(text)

# まとめて処理
text = ''.join(clean_text_list)

# URL除去
text = re.sub(r'https?://\S+|www\.\S+|http\S+', '', text)

# 記号等除去
text = re.sub('[「」()（）・\u3000]', '', text)

# Unicode正規化
text_sample = unicodedata.normalize('NFKC', text)


# 形態素解析
t = Tokenizer()
words = []
for token in t.tokenize(text_sample):
    surface = token.surface
    hinshi = token.part_of_speech.split(',')[0]
    hinshi2 = token.part_of_speech.split(',')[1]

    # 名詞で、カウント不要な種別を除外
    if hinshi == "名詞" and hinshi2 not in ["数", "代名詞", "非自立"]:
        words.append(surface)

wakachi = " ".join(words)

# ストップワード
stopWords = ['スタンプ','写真','http','https','www','jp','com',"ファイル","動画","追加","コンテンツ","アルバム","ボイス","メッセージ","ノート"]

# WordCloud生成
font = args.font
if not words:
    parser.exit(1, '対象となる単語がありません。\n')
wc = WordCloud(
    font_path=font,
    width=1500, height=900,
    stopwords=set(stopWords),
    background_color='white',
    collocations=False,
    max_words=400,
    min_font_size=5
).generate(wakachi)

# ===== ▼ここでTOP20ワードを表示 =====
counter = Counter(words)
top20 = counter.most_common(20)

print("\n=== 出現数 TOP20 ===")
for word, count in top20:
    print(f"{word}: {count}")


wc.to_file(args.output)
