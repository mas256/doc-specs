# 使い方: mkreq.py 番号 出力名 書き込む先 "渡すもの..." [追記]
import re,sys
C='/tmp/claude-0/s/870303317650/scratchpad/cmp/short/'; B='/home/user/doc-specs/docs/drafts/short-spec/'
n,name,out,give=sys.argv[1:5]; extra=sys.argv[5] if len(sys.argv)>5 else ''
r=open(B+'requests.md').read()
def sec(k):
    s=next(x for x in re.split(r'\n## ',r)[1:] if x.startswith(k+'. '))
    return '\n'.join(l[2:] if l.startswith('> ') else '' for l in s.split('\n') if l.startswith('>'))
b=sec(n).replace('{字数の上限}','3,000字')
if n=='2': b+='\n\n### 「見出しと題名」の決まり\n\n'+sec('11')
P=C+'project/'
t=f"# 依頼文\n\n{b}\n\n## 渡すファイル\n\n"+'\n'.join('* '+(g if g.startswith('/') else P+g) for g in give.split(','))+f"\n\n## 書き込む先\n\n{out}\n{extra}\n\n---\n\n"
open(C+'req/'+name+'.md','w').write(t+open(B+'common.md').read())
