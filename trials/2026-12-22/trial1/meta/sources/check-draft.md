# 初稿(04-draft-v1.md)の事実確認

2026-12-22。原稿は書き換えていない。突き合わせ先は check-result.md とその追記、および今回開いた許可済みのページ。百科事典は二次の資料。

## 誤り

### 1. 注7の出典が、本文の数の根拠になっていない(部分4)
- 場所: 「[^7]: RISKS Digest 20.56(…)」
- RISKS にあるのは、手順の公開、0時からのミリ秒、遊び用の場だけで試したこと。8,640万、約20万通り、手札2枚と場の3枚は無い。これらは Datamation の記事にある("86,400,000 milliseconds"、"on the order of 200,000 possibilities"、"the two cards … plus the first three community cards")。
- 直す案: 「RISKS Digest 20.56(…)と、実演した側の解説(https://www.datamation.com/applications/how-to-cheat-at-online-poker-a-study-in-software-security/)。実演に使ったのは遊び用の場で、お金を賭ける場では使っていません。」

### 2. 列の初めの部分もアプリに渡るように読める(部分5)
- 場所: 「アプリなどが乱数を求めると、この列が渡されます。四番目に、引き出した列の初めの部分で鍵を上書きし、古い鍵は捨てます。」
- 正しくは、初めの部分は次の鍵に使い、渡すのは残り。"use the first few to overwrite the key used by that stream cipher, to have forward security, and return the rest to the caller."
- 直す案: 「三番目に、その鍵を種にして、ChaCha(チャチャ)という暗号用の計算で、長い数の列を引き出します。四番目に、列の初めの部分で鍵を上書きして古い鍵を捨て、残りを、乱数を求めたアプリなどに渡します。」

### 3. 未解決なのは「誰にも破れない」作り方の有無ではない(部分6)
- 場所: 「誰にも破れない疑似乱数の作り方があるのかどうかは、数学の未解決の問題とされています。」
- 出典が未解決とするのは「計算量的に安全な疑似乱数生成器」の存在(現実的な手間では見破れない、という意味)。計算の手間に限りがなければ、種を総当たりできるので、「誰にも破れない」は別の話になる。
- 直す案: 「現実的な手間ではだれにも見破れない疑似乱数の作り方が本当に存在するのかは、数学の未解決の問題とされています。」

## 言い過ぎ

### 4. 「逆算の手がかりを与えない計算」(部分6の答え)
- 直前の段落の「方法が知られていないだけで、証明はない」と食い違う。
- 直す案: 「そこで今のコンピュータは、外の世界から揺らぎを分けてもらい、逆算の方法が知られていない計算でそれを増やしています。」

### 5. 「同じ並びは二度と出てきません」(部分2)
- 出た数を記録しておけば読み直せる。
- 直す案: 「出た数を書き残しておかないかぎり、同じ並びは二度と手に入りません。」

### 6. 「列を眺めるだけでは、作り方が健全かどうかは見抜けません」(部分6)
- 故障による偏りは統計の検査で見つかることがある(部分2の ERNIE の検査と合わない)。
- 直す案: 「出てきた数字の列を調べて怪しい点がなくても、作り方が健全だと言い切ることはできません。」

### 7. 「1947年に専用の装置を作りました」(部分2)
- 記事では、Douglas 社と組んで作り、組み立てたのは Douglas 社。
- 直す案: 「1947年、航空機会社と組んで専用の装置を作りました。」

### 8. 注10「次に新しい揺らぎが混ざるまでの数は読まれるおそれ」(軽微)
- 混ざる揺らぎが少ないと、混ぜた後も言い当てられる余地がある(zx2c4 の "premature next" の説明)。
- 直す案: 「十分な量の新しい揺らぎが混ざるまでの数は読まれるおそれがあります。」

## 未確認

### 9. キーを打つ時刻の細かさ(部分5)
- 場所: 「キーを打つ瞬間を、本人が百万分の1秒の単位でそろえることはできません。」「読みにくいのは、そのいちばん細かい端数の部分です。」
- Linux がキーやマウスの時刻を材料にすることは確認できた(https://en.wikipedia.org/wiki/Entropy_(computing) "keyboard timings, mouse movements")。百万分の1秒という単位と、端数が読みにくいという説明は、開けた資料に無い。
- 直す案: 「百万分の1秒」を外し、「キーを打つ瞬間を、ごく細かい時間まで狙ってそろえるのは、まず無理でしょう。」と推量にする。

## 注の出典の不足(誤りではないが、足したほうがよい)
- 注1: https://en.wikipedia.org/wiki/A_Million_Random_Digits_with_100,000_Normal_Deviates
- 注4: https://en.wikipedia.org/wiki/Middle-square_method
- 注5: https://en.wikipedia.org/wiki/RANDU
- 注6: 623次元の均等分布は https://www.math.sci.hiroshima-u.ac.jp/m-mat/MT/ewhat-is-mt.html 。多くの検査を通ることと TestU01 は https://en.wikipedia.org/wiki/Mersenne_Twister
- 注8: 624個の根拠は上の Mersenne Twister の記事。開発者の注意書きは https://www.math.sci.hiroshima-u.ac.jp/m-mat/MT/efaq.html 、Python は https://docs.python.org/3/library/random.html
- 注9: https://en.wikipedia.org/wiki/Lavarand
- 注10: https://en.wikipedia.org/wiki/Salsa20
- 注13: https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/pdf/1351-3.pdf 、https://en.wikipedia.org/wiki/Dual_EC_DRBG 、https://www.nist.gov/news-events/news/2014/04/nist-removes-cryptography-algorithm-random-number-generator-recommendations

## 確認できたもの(参考)
- 計算: 1234→5227→3215→3362、57個目が0、3792は固定。52!=8.07×10^67。8,640万。2^19937 は6,002桁(約6,000桁)。RANDU の式。1万回以内に前の数へ戻ること。
- 追加の記述: a(https://factorable.net/weakkeys12.conference.pdf の鍵の説明の範囲)、b(https://en.wikipedia.org/wiki/Premium_Bond)、c(https://en.wikipedia.org/wiki/Cloudflare)、e(Mersenne Twister の記事: 内部状態624語、出力の変形は逆にできる)、f(NIST の発表)、g(暗号学的ハッシュ関数の一般の性質。https://en.wikipedia.org/wiki/Cryptographic_hash_function)、h(妥当。混ぜることの根拠は Cloudflare の解説)、j(論文の共通因数の説明と一致)。i は上の4。
