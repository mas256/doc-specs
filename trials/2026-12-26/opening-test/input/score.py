# -*- coding: utf-8 -*-
"""使い方: python3 score.py [答えのディレクトリ] [key.json]"""
import json, re, sys
from math import comb
from pathlib import Path

BASE = Path('/tmp/claude-0/s/870303317650/scratchpad/opening')
LINE = re.compile(r'^([123])位[::]\s*\[(\d+)\]\s*([^\[\s].*)$')
CONDS = [('ex', '例あり'), ('noex', '例なし')]


def read_answer(path, n):
    if not path.exists():
        return None
    lines = [l.strip() for l in path.read_text(encoding='utf-8-sig', errors='replace').splitlines() if l.strip()]
    if len(lines) != 3:
        return None
    picks = []
    for rank, line in enumerate(lines, 1):
        m = LINE.match(line)
        if not m or int(m.group(1)) != rank or not 1 <= int(m.group(2)) <= n:
            return None
        picks.append((rank, int(m.group(2)), m.group(3)))
    return picks


def chance(n, m):
    return 1 - comb(n - m, 3) / comb(n, 3)


def main():
    out_dir = Path(sys.argv[1]) if len(sys.argv) > 1 else BASE / 'out'
    key_path = Path(sys.argv[2]) if len(sys.argv) > 2 else BASE / 'key.json'
    key = json.loads(key_path.read_text(encoding='utf-8'))

    rows, bad, reasons = [], [], []
    for rid in sorted(key):
        k = key[rid]
        picks = read_answer(out_dir / (rid + '.md'), k['N'])
        if picks is None:
            bad.append(rid + ('' if (out_dir / (rid + '.md')).exists() else '(ファイルなし)'))
            continue
        chosen = {p[1] for p in picks}
        for num, t in k['targets'].items():
            num = int(num)
            hit = bool(chosen & set(t))
            near = not hit and any(abs(c - x) == 1 for c in chosen for x in t)
            rows.append({'cond': k['cond'], 'doc': k['doc'], 'num': num, 'hit': hit, 'near': near,
                         'p': chance(k['N'], len(t)) if t else 0.0})
            for rank, s, why in picks:
                if s in t:
                    reasons.append((rid, k['cond'], num, rank, s, why))

    def total(cond, keep=lambda r: True):
        sel = [r for r in rows if r['cond'] == cond and keep(r)]
        return '%d/%d回 (でたらめの見込み %.1f)' % (sum(r['hit'] for r in sel), len(sel), sum(r['p'] for r in sel))

    print('読めなかった答え: ' + (', '.join(bad) if bad else 'なし'))
    for title, keep in [('入った回数', lambda r: True),
                        ('trial7 だけ', lambda r: r['doc'] == 'trial7'),
                        ('指摘9と11を除く', lambda r: r['num'] not in (9, 11))]:
        print('\n## ' + title)
        for c, name in CONDS:
            print('%s: %s' % (name, total(c, keep)))

    print('\n## 対象の文のすぐ隣だけを選んだ回数')
    for c, name in CONDS:
        print('%s: %d回' % (name, sum(r['near'] for r in rows if r['cond'] == c)))

    print('\n## 指摘ごと')
    print('| 指摘 | 例あり | 例なし |\n| --- | --- | --- |')
    for num in sorted({int(n) for k in key.values() for n in k['targets']}):
        cells = []
        for c, _ in CONDS:
            sel = [r for r in rows if r['cond'] == c and r['num'] == num]
            cells.append('%d/%d' % (sum(r['hit'] for r in sel), len(sel)))
        print('| %d | %s | %s |' % (num, *cells))

    print('\n## 入った回の理由')
    for rid, cond, num, rank, s, why in sorted(reasons, key=lambda x: (x[2], x[1], x[0], x[3])):
        print('%s %s 指摘%d %d位 [%d] %s' % (rid, dict(CONDS)[cond], num, rank, s, why))


if __name__ == '__main__':
    main()
