# -*- coding: utf-8 -*-
import json, random, re
from pathlib import Path

ROOT = Path('/home/user/doc-specs')
BASE = Path('/tmp/claude-0/s/870303317650/scratchpad/opening')

# 文書: (元のファイル, 範囲の終わりになる見出しの行を見分ける式, その式に何回目に当たった行か)
DOCS = {
    'trial1':     ('trials/2026-12-22/trial1/final.md', r'^## 2\.', 1),
    'trial1-5.5': ('trials/2026-12-22/trial1-5.5/final.md', r'^## 乱数が本として売られていた', 1),
    'trial3':     ('trials/2026-12-22/trial3/final.md', r'^### 誰にも当てられないくじ', 1),
    'trial5':     ('trials/2026-12-22/trial5/final.md', r'^## 1', 1),
    'trial6':     ('trials/2026-12-22/trial6/final.md', r'^## 乱数を本で売っていた時代', 1),
    'trial7':     ('trials/2026-12-23/trial7/records/04-draft-v3.md', r'^## ', 2),
}

# (番号, 文書, [語句], 次の文も含むか, 依頼者の言葉)
FINDINGS = [
    (1, 'trial1-5.5', ['けれども、先に人間で試してみると'], False, '「けれども」が、逆接として何に対するものなのかが不明'),
    (2, 'trial1-5.5', ['紙を持っている人には、次の目は丸見えです'], False, '当たり前すぎて何がいいたいか分かりません'),
    (3, 'trial1-5.5', ['それとも、先を読ませないことでしょうか'], False, 'この疑問自体が急に湧き出てきてただ困惑を与えるだけです'),
    (4, 'trial1', ['どれもが同じものを欲しがっているわけではありません', '模擬実験なら、数に偏りや規則がなければ十分で', '鍵の正体'], False,
        'ここがあまり必要に感じません。模擬実験と乱数がどう繋がっているかがあまり想像できないからだと思います'),
    (5, 'trial3', ['これほど頼もしい性質もありません'], False, '少し違和感のある日本語です'),
    (6, 'trial3', ['物の世界から取れば公平'], False, '結論を出す前にも関わらずそれが既に読者が分かっていることかのように扱っています'),
    (7, 'trial5', ['インターネットのポーカーで、相手の手札も'], True, '引きを作っているのはいいですが弱いです'),
    (8, 'trial6', ['寸分たがわず同じ目を'], False, '少し混乱しました。同じ条件で投げるから同じ目が出る、という話が見えてこないためです'),
    (9, 'trial7', ['なぜ汚れていても読めるのでしょう'], False, '「でしょうか。」にしてより問いかけ感を出したいです'),
    (10, 'trial7', ['汚れていない姿を見ておきます'], True, '「1度QRコードを観察してみましょう。」ぐらいの表現で、観察に移っていいです'),
    (11, 'trial7', ['表の自覚があるかは分かりません'], False, 'という表現はいりません'),
    (12, 'trial7', ['黒いマスは1、白いマスは0'], False, '0,1が急に現れると困惑します'),
]

OPEN = '「『((【'
CLOSE = '」』))】'
END = '。?!?!'


def strip_marks(s):
    s = re.sub(r'\[\^[^\]]*\]', '', s)
    return re.sub(r'[((]注\s*\d+[))]', '', s)


def split_sentences(line):
    out, buf, depth, i = [], '', 0, 0
    while i < len(line):
        c = line[i]
        buf += c
        if c in OPEN:
            depth += 1
        elif c in CLOSE:
            depth = max(0, depth - 1)
        elif c in END and depth == 0:
            while i + 1 < len(line) and line[i + 1] in CLOSE + END:
                i += 1
                buf += line[i]
            out.append(buf.strip())
            buf = ''
        i += 1
    if buf.strip():
        out.append(buf.strip())
    return out


def opening(doc):
    """(書き出しの表示, 文のリスト) を返す。"""
    path, end_re, nth = DOCS[doc]
    lines = (ROOT / path).read_text(encoding='utf-8').splitlines()
    assert lines[0].startswith('# '), doc
    body, seen = [], 0
    for line in lines[1:]:
        if re.match(end_re, line):
            seen += 1
            if seen == nth:
                break
        body.append(line)
    else:
        raise SystemExit('範囲の終わりが見つからない: ' + doc)
    sents, blocks = [], []
    for line in body:
        line = strip_marks(line).strip()
        if not line:
            continue
        if line.startswith('#'):
            blocks.append(line)
            continue
        rows = []
        for s in split_sentences(line):
            sents.append(s)
            rows.append('[%d] %s' % (len(sents), s))
        blocks.append('\n'.join(rows))
    return '\n\n'.join(blocks), sents


def targets(sents, phrases, with_next):
    found, missing = set(), []
    for p in phrases:
        hit = [i + 1 for i, s in enumerate(sents) if p in s]
        if len(hit) != 1:
            missing.append((p, hit))
            continue
        found.add(hit[0])
        if with_next:
            found.add(hit[0] + 1)
    return sorted(found), missing


def quality_quote():
    lines = (ROOT / 'docs/drafts/2026-12-26-spec-review.md').read_text(encoding='utf-8').splitlines()
    start = next(i for i, l in enumerate(lines) if l.startswith('### 3-2.'))
    out = []
    for l in lines[start + 1:]:
        if l.startswith('#'):
            break
        if l.startswith('>'):
            out.append(l[2:] if l.startswith('> ') else l[1:])
    return '\n'.join(out)


TEXT = {d: opening(d) for d in DOCS}
TARGETS = {}
for num, doc, phrases, with_next, _ in FINDINGS:
    idx, missing = targets(TEXT[doc][1], phrases, with_next)
    for p, hit in missing:
        print('対象の文が一つに決まらない: 指摘%d 語句「%s」 当たり %s' % (num, p, hit))
    TARGETS[num] = idx


def example(doc, idx):
    sents = TEXT[doc][1]
    show = ([idx[0] - 1] if idx[0] > 1 else []) + idx
    out, prev = '', None
    for i in show:
        if prev is not None and i != prev + 1:
            out += '……'
        out += '「%s」' % sents[i - 1]
        prev = i
    return out


def build(doc, cond, out_path):
    question = ('QRコードは、なぜ汚れていても読めるのか' if doc == 'trial7'
                else 'コンピュータは、なぜでたらめな数を作るのが苦手なのか')
    parts = [
        '# 頼むこと',
        '下の「書き出し」は、ある文書の最初の節です。文には番号が付いています。下の「読者」になったつもりで頭から読み、読者が立ち止まりそうな文を、立ち止まりそうな順に三つ選んでください。',
        '立ち止まるとは、前に戻って読み直す、何のための話か分からなくなる、言い方に引っかかる、先を読む気が弱まる、のどれかが起きることです。',
        '* 書かれている事実の正しさは、調べなくてよいです。\n* このファイルのほかは読まず、検索もしないでください。',
        '## 読者',
        '* 出発点の問い: %s\n* 読者: この話に興味はあるが、中身はまだ知らない人。自分の楽しみのために読む。始めに知っていることは、一般的な中学生ぐらい。' % question,
        '## 良い文書とは何か',
        quality_quote(),
    ]
    if cond == 'ex':
        items = [(d, TARGETS[n], w) for n, d, _, _, w in FINDINGS if d != doc and TARGETS[n]]
        rows = ['%d. 文: %s / 依頼者: 「%s」' % (k, example(d, t), w) for k, (d, t, w) in enumerate(items, 1)]
        parts += [
            '## 依頼者が、これまでの書き出しに付けた指摘',
            'この文書の依頼者が、ほかの文書の書き出しに付けた指摘です。依頼者ならどこで立ち止まるかを考える手がかりにしてください。',
            '\n'.join(rows),
        ]
    parts += [
        '## 書き出し',
        TEXT[doc][0],
        '## 返すもの',
        '次の三行だけを、%s に書いてください。ほかの説明は要りません。' % out_path,
        '1位: [番号] 理由を一文\n2位: [番号] 理由を一文\n3位: [番号] 理由を一文',
    ]
    return '\n\n'.join(parts) + '\n'


def main():
    (BASE / 'out').mkdir(parents=True, exist_ok=True)
    runs = [(d, c) for d in DOCS for c in ('ex', 'noex') for _ in range(2)]
    random.seed(20261227)
    random.shuffle(runs)
    key = {}
    for k, (doc, cond) in enumerate(runs, 1):
        rid = 'r%02d' % k
        (BASE / (rid + '.md')).write_text(build(doc, cond, BASE / 'out' / (rid + '.md')), encoding='utf-8')
        key[rid] = {
            'doc': doc, 'cond': cond, 'N': len(TEXT[doc][1]),
            'targets': {str(n): TARGETS[n] for n, d, *_ in FINDINGS if d == doc},
        }
    (BASE / 'key.json').write_text(json.dumps(key, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')


if __name__ == '__main__':
    main()
