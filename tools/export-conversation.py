"""Claude Code の会話を、要約せずに records/conversation.md へ書き出す。

使い方: python3 -I tools/export-conversation.py <作業フォルダ>/records/conversation.md [会話の記録.jsonl]

載せるもの: 依頼者の発言、窓口の返答、選択ボタンの質問・選択肢・答え、送ったファイルの名前。
載せないもの: 道具の実行とその結果、AI の内部の考え、担当どうしのやり取り。
同じ会話なら上書きする。別の会話の記録や、今より長い記録があれば、消さずに -2, -3 … へ書く。
"""
import glob, json, os, re, sys


def find_log():
    sid = os.environ.get("CLAUDE_CODE_SESSION_ID")
    base = os.environ.get("CLAUDE_CONFIG_DIR") or os.path.expanduser("~/.claude")
    hits = glob.glob(os.path.join(base, "projects", "*", f"{sid}.jsonl")) if sid else []
    if not hits:
        sys.exit("この会話の記録が見つかりません。jsonl の場所を2番目の引数で渡すか、返答のたびに会話を書き足してください。")
    return hits[0]


def clean(s):
    s = re.sub(r"<([a-z_-]*reminder)>.*?</\1>", "", s, flags=re.S)
    return s.strip()


def text_of(c):
    if isinstance(c, str):
        return c
    if not isinstance(c, list):
        return ""
    return "\n".join(b.get("text", "") for b in c if isinstance(b, dict) and b.get("type") == "text")


def question(inp):
    out = ["(選択ボタンの質問)"]
    for q in inp.get("questions", []):
        out.append(f"\n* {q.get('question', '')}")
        for o in q.get("options", []):
            d = o.get("description")
            out.append(f"  * {o.get('label', '')}" + (f": {d}" if d else ""))
    return "\n".join(out)


def entries(path):
    asked = {}
    for line in open(path, encoding="utf-8"):
        try:
            o = json.loads(line)
        except ValueError:
            continue
        if o.get("isSidechain") or o.get("isMeta") or o.get("isCompactSummary"):
            continue
        ts = (o.get("timestamp") or "")[:16].replace("T", " ")
        c = (o.get("message") or {}).get("content")
        if o.get("type") == "attachment":  # 作業の途中で届いた発言
            a = o.get("attachment") or {}
            if a.get("type") == "queued_command" and (a.get("origin") or {}).get("kind") == "human":
                t = clean(text_of(a.get("prompt")))
                if t:
                    yield "依頼者", ts, t
        elif o.get("type") == "user":
            for b in c if isinstance(c, list) else []:
                if isinstance(b, dict) and b.get("type") == "tool_result" and b.get("tool_use_id") in asked:
                    r = o.get("toolUseResult")
                    ans = r.get("answers") if isinstance(r, dict) else None
                    if ans:
                        t = "(選択ボタンの答え)\n\n" + "\n".join(f"* {q} → {a}" for q, a in ans.items())
                        notes = [n.get("notes") for n in (r.get("annotations") or {}).values() if isinstance(n, dict)]
                        t += "".join(f"\n* 添え書き: {n}" for n in notes if n)
                    else:
                        t = "(選択ボタンへの返り)\n\n" + clean(text_of(b.get("content")))
                    yield "依頼者", ts, t
            kind = (o.get("origin") or {}).get("kind")
            t = clean(text_of(c))
            if t and kind in (None, "human") and not t.startswith("[Request interrupted") \
                    and not t.startswith("This session is being continued"):
                yield "依頼者", ts, t
        elif o.get("type") == "assistant" and isinstance(c, list):
            for b in c:
                if b.get("type") == "text":
                    t = b["text"].strip()
                    if t and t != "No response requested.":
                        yield "窓口", ts, t
                elif b.get("type") == "tool_use" and b.get("name") == "AskUserQuestion":
                    asked[b["id"]] = True
                    yield "窓口", ts, question(b["input"])
                elif b.get("type") == "tool_use" and b.get("name") == "SendUserFile":
                    names = ", ".join(os.path.basename(f) for f in b["input"].get("files", []))
                    yield "窓口", ts, f"(ファイルを送付: {names})\n\n{b['input'].get('caption', '')}".strip()


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    dst = sys.argv[1]
    src = sys.argv[2] if len(sys.argv) > 2 else find_log()
    mark = f"<!-- 会話 {os.path.basename(src)[:8]} -->"
    out, last, prev = ["# 依頼者との会話の記録", mark, ""], None, None
    n = 0
    for who, ts, t in entries(src):
        if (who, t) == prev:  # 同じ発言が二重に残っているとき
            continue
        prev = (who, t)
        n += 1
        t = re.sub(r"^(#{1,3}) ", lambda m: "#" * (len(m.group(1)) + 2) + " ", t, flags=re.M)
        out += ([] if who == last else [f"## {who}({ts} UTC)", ""]) + [t, ""]
        last = who
    body = "\n".join(out)
    root, ext = os.path.splitext(dst)
    i, path = 1, dst
    while os.path.exists(path):
        old = open(path, encoding="utf-8").read()
        if mark in old[:200] and len(old) <= len(body):
            break
        i += 1
        path = f"{root}-{i}{ext}"
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(body)
    print(f"{path} に {n} 件の発言を書き出しました")


main()
