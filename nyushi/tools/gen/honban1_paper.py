# 本番形式①の問題用紙（印刷用）。python3 honban1_paper.py OUTDIR → 国語・英語・社会の HTML
import sys, os
CSS="""<style>
@page{size:A4;margin:14mm 14mm 14mm 14mm}
body{font-family:"Noto Sans CJK JP","Noto Sans JP",sans-serif;font-size:11pt;line-height:1.65;color:#111}
h1{font-size:16pt;margin:0 0 2mm;border-bottom:2px solid #111;padding-bottom:2mm}
.note{font-size:10pt;border:1px solid #555;padding:2mm 3mm;margin:2mm 0 4mm}
h2{break-after:avoid;font-size:12.5pt;margin:5mm 0 1.5mm;background:#eee;padding:1mm 2mm}
.q{margin:1.2mm 0 1.2mm 0;break-inside:avoid}
.pt{font-size:9pt;color:#444}
.box{break-inside:avoid;border:1px solid #333;padding:2.5mm 4mm;margin:2mm 0;font-size:10.8pt}
.ch{margin-left:6mm}
table{border-collapse:collapse;margin:2mm 0}td,th{border:1px solid #333;padding:1mm 3mm;font-size:10pt}
.br{page-break-before:always}
.small{font-size:9.5pt}
</style>"""
HEAD=lambda t: f"<!DOCTYPE html><html lang='ja'><head><meta charset='utf-8'><title>{t}</title>{CSS}</head><body>"
NOTE=lambda m: f"<div class='note'>時間 {m}分・50点。<b>答えは別紙の解答用紙に書く</b>。わからない問題はとばして、最後にもどる。終わったら、入試対策アプリの「答え合わせ」のコマで1問ずつ入力する。</div>"
KOKUGO=HEAD("本番形式① 国語")+"<h1>本番形式① 国語（私立入試の形）　12月25日</h1>"+NOTE(50)+"""
<h2>問題一　漢字 <span class=pt>（各1点）</span></h2>
<div class=q>次の――の漢字の読みをひらがなで書きなさい。</div>
<div class=ch>(1) 会議で意見を<u>述</u>べる。　(2) <u>穏</u>やかな天気。　(3) 責任を<u>負</u>う。　(4) 新しい技術を<u>導入</u>する。</div>
<div class=q>次の――のカタカナを漢字に直しなさい。</div>
<div class=ch>(5) 体を<u>キタ</u>える。　(6) 伝統を<u>ケイショウ</u>する。　(7) 声が<u>トド</u>く。　(8) 研究の<u>セイカ</u>を発表する。</div>
<h2>問題二　語句・文法 <span class=pt>（各2点）</span></h2>
<div class=q>(1) 「この話はおもしろく<u>ない</u>」の「ない」と同じ用法のものを、ア〜エから一つ選びなさい。<br>
<span class=ch>ア　雨が降ら<u>ない</u>。　イ　今日は寒く<u>ない</u>。　ウ　お金が<u>ない</u>。　エ　その人を知ら<u>ない</u>。</span></div>
<div class=q>(2) 「先生が<u>来る</u>」の「来る」を、尊敬語に直しなさい。</div>
<div class=q>(3) 「勉強する」の活用の種類を書きなさい。</div>
<div class=q>(4) 「一度に二つの利益を得ること」という意味の四字熟語を書きなさい。</div>
<div class=q>(5) 「すずめの涙」の意味を書きなさい。</div>
<h2>問題三　古文 <span class=pt>（12点）</span></h2>
<div class=q>次の文章を読んで、あとの問いに答えなさい。</div>
<div class=box>仁和寺にある法師、年寄るまで石清水を拝まざりければ、心うく覚えて、ある時<u>思ひ立ちて</u>、ただひとり、徒歩よりまうでけり。極楽寺・高良などを拝みて、かばかりと心得て帰りにけり。<br>
さて、かたへの人にあひて、「年ごろ思ひつること、果たし侍りぬ。聞きしにも過ぎて<u>尊くこそおはしけれ</u>。そも、参りたる人ごとに山へ登りしは、何事かありけん、<u>ゆかしかりしかど</u>、神へ参るこそ本意なれと思ひて、山までは見ず。」とぞ言ひける。<br>
少しのことにも、先達はあらまほしき事なり。<span class=small>（『徒然草』より）</span></div>
<div class=small>（注）石清水＝石清水八幡宮。山の上にある神社。　極楽寺・高良＝山のふもとにある寺と神社。　かたへの人＝仲間。　先達＝案内してくれる人。</div>
<div class=q>(1) 「思ひ立ちて」を現代仮名遣いに直して、すべてひらがなで書きなさい。<span class=pt>（2点）</span></div>
<div class=q>(2) 「ゆかしかりしかど」の意味として最も適切なものを、ア〜エから選びなさい。<span class=pt>（2点）</span><br>
<span class=ch>ア　行きたくなかったが　イ　知りたかったけれど　ウ　悲しかったが　エ　疲れていたが</span></div>
<div class=q>(3) 「尊くこそおはしけれ」では、「こそ」に応じて文末が「けれ」という形になっている。このきまりを何というか。<span class=pt>（2点）</span></div>
<div class=q>(4) 法師が山まで登らなかったのはなぜか。現代語で書きなさい。<span class=pt>（3点）</span></div>
<div class=q>(5) 法師はどのような失敗をしたのか。現代語で説明しなさい。<span class=pt>（3点）</span></div>
<h2>問題四　説明的文章 <span class=pt>（12点）</span></h2>
<div class=q>次の文章を読んで、あとの問いに答えなさい。</div>
<div class=box>私たちは、忘れないようにするためにメモをとる。しかし、メモの役割はそれだけではない。書くことによって、自分の考えを整理することもできるのである。<br>
頭の中だけで考えていると、考えはあちこちに広がり、まとまりにくい。【　A　】、思いついたことを紙に書き出してみると、どの考えが大切で、どの考えとどの考えがつながっているのかが、目に見えるようになる。<u>これ</u>は、考えを自分の外に出して、少し離れたところからながめることができるからだ。<br>
また、書き出したものを見直すと、自分が何をわかっていないのかに気づくこともある。説明しようとして言葉が出てこない部分こそ、まだ理解できていない部分なのだ。【　B　】、メモは、自分の理解を確かめる道具にもなる。<br>
このように、メモは記録のためだけのものではなく、考えるための道具でもある。手を動かして書くことは、考えることそのものだと言ってもよいだろう。</div>
<div class=q>(1) 【A】に入る言葉を、ア〜エから選びなさい。<span class=pt>（2点）</span>　ア　ところが　イ　だから　ウ　たとえば　エ　そして</div>
<div class=q>(2) 【B】に入る言葉を、ア〜エから選びなさい。<span class=pt>（2点）</span>　ア　しかし　イ　つまり　ウ　なぜなら　エ　ところで</div>
<div class=q>(3) 「これ」が指す内容を書きなさい。<span class=pt>（3点）</span></div>
<div class=q>(4) 筆者は、説明しようとして言葉が出てこない部分を、何だと述べているか。本文から12字で抜き出しなさい。<span class=pt>（2点）</span></div>
<div class=q>(5) この文章で筆者が最も伝えたいことを、30字以内で書きなさい。<span class=pt>（3点）</span></div>
<h2>問題五　文学的文章 <span class=pt>（8点）</span></h2>
<div class=q>次の文章を読んで、あとの問いに答えなさい。</div>
<div class=box>合唱コンクールの練習が始まって二週間がたっても、ぼくたちのクラスの歌はばらばらだった。休み時間になると、みんな思い思いに教室を出て行く。指揮者の美咲は、黒板の前で一人、楽譜をにぎりしめていた。<br>
「もう一回だけ、練習しない？」<br>
美咲の声は小さかったが、教室に残っていたぼくにははっきり聞こえた。<u>ぼくは返事ができなかった</u>。正直に言えば、早く外に行きたかったのだ。<br>
けれど、美咲の手が少しふるえているのを見たとき、<u>ぼくは自分がはずかしくなった</u>。ぼくは立ち上がり、廊下にいた友だちに声をかけた。<br>
「おい、もう一回だけ歌おうぜ。」<br>
一人、また一人と教室にもどってきた。その日の歌は、まだばらばらだった。それでも、歌い終わったとき、<u>美咲は顔を上げて、少しだけ笑った</u>。</div>
<div class=q>(1) 「ぼくは返事ができなかった」のはなぜか。書きなさい。<span class=pt>（2点）</span></div>
<div class=q>(2) 「ぼくは自分がはずかしくなった」のは、何を見たからか。書きなさい。<span class=pt>（2点）</span></div>
<div class=q>(3) 「美咲は顔を上げて、少しだけ笑った」ときの美咲の気持ちとして最も適切なものを選びなさい。<span class=pt>（2点）</span><br>
<span class=ch>ア　歌がうまくなったので満足している。　イ　みんなが練習にもどってきてくれたことがうれしい。<br>ウ　「ぼく」に笑われてはずかしい。　エ　練習がやっと終わってほっとした。</span></div>
<div class=q>(4) この文章の表現の特徴として最も適切なものを選びなさい。<span class=pt>（2点）</span><br>
<span class=ch>ア　会話文を使わずに、登場人物の心情を説明している。　イ　「ぼく」の視点から、心情の変化をえがいている。<br>ウ　美咲の視点から、出来事を順にえがいている。　エ　たとえ（比喩）を多く使って、場面をえがいている。</span></div>
</body></html>"""
EIGO=HEAD("本番形式① 英語")+"<h1>本番形式① 英語（私立入試の形）　12月25日</h1>"+NOTE(50)+"""
<h2>問題1　リスニング <span class=pt>（8点）</span></h2>
<div class=q><b>入試対策アプリの英語のコマにある「🔊 放送」ボタンを、A No.1 から順に押す。英文は2回ずつ流れる。</b></div>
<div class=q>A　会話と質問を聞いて、答えとして最も適切なものを選びなさい。<span class=pt>（各1点）</span><br>
<span class=ch>No.1　ア　野球をする　イ　宿題をする　ウ　買い物に行く　エ　公園で走る</span><br>
<span class=ch>No.2　ア　駅の前　イ　公園の中　ウ　病院のとなり　エ　学校の向かい</span></div>
<div class=q>B　会話を聞いて、Aが次に言う言葉として最も適切なものを選びなさい。<span class=pt>（各1点）</span><br>
<span class=ch>No.1　ア　By train.　イ　For three days.　ウ　Last year.　エ　With my sister.</span><br>
<span class=ch>No.2　ア　How about this one?　イ　You're welcome.　ウ　I'm not hungry.　エ　See you tomorrow.</span><br>
<span class=ch>No.3　ア　That's a good idea.　イ　You should go to bed early tonight.　ウ　I like studying, too.　エ　Here you are.</span></div>
<div class=q>C　リサのスピーチを聞いて、質問に答えなさい。<br>
<span class=ch>No.1　リサが日本に来たのはいつか。日本語で書きなさい。<span class=pt>（1点）</span></span><br>
<span class=ch>No.2　What did Lisa do for the first time last Saturday?　英語で答えなさい。<span class=pt>（2点）</span></span></div>
<h2>問題2　（　）に入る英語を1語で書きなさい。<span class=pt>（各2点）</span></h2>
<div class=ch>(1) 1年の8番目の月を英語で書きなさい。<br>
(2) I'm (　　) in Japanese history.（〜に興味がある）<br>
(3) My sister is a (　　). She works at a restaurant and cooks food.<br>
(4) Thursday comes after (　　).<br>
(5) I have to (　　) my room before dinner.（掃除する）</div>
<h2>問題3　（　）に入るものを書きなさい。<span class=pt>（各2点）</span></h2>
<div class=ch>(1) If it (　　) tomorrow, we will not go to the zoo.　（rain を適切な形に）<br>
(2) This is the most (　　) movie I have ever seen.　ア interest　イ interesting　ウ interested　エ interests<br>
(3) Ken has (　　) in Kagawa since he was born.　（live を適切な形に）<br>
(4) The letter (　　) by my grandmother was very long.　（write を適切な形に）<br>
(5) I wish I (　　) a bird.　ア am　イ was　ウ were　エ be</div>
<h2>問題4　（　）内の語を並べかえて、文を完成させなさい。<span class=pt>（各2点）</span></h2>
<div class=ch>(1) ( I / you / want / to / help ) me.<br>
(2) Do you know ( is / who / that / man )?<br>
(3) This is the bag ( bought / my / me / father / for ).</div>
<h2>問題5　対話文 <span class=pt>（5点）</span></h2>
<div class=box>Emma: Hi, Taro. What are you reading?<br>
Taro: It's a book about sanuki udon. I'm going to make a speech about it in English class next week.<br>
Emma: Sounds interesting. Why did you choose udon?<br>
Taro: Because I want people from other countries to know about Kagawa. Udon is famous, but many people don't know the history.<br>
Emma: I see. (　①　)<br>
Taro: It is said that udon came to Kagawa more than 1,000 years ago. Kagawa has a lot of good salt and wheat, so people began to make udon here.<br>
Emma: Wow, I didn't know that. I want to listen to your speech.<br>
Taro: Thank you. I'll practice hard.</div>
<div class=q>(1) ①に入る文を選びなさい。<span class=pt>（2点）</span><br><span class=ch>ア　How long does it take?　イ　How old is the history of udon in Kagawa?　ウ　Where is the udon shop?　エ　What time is it?</span></div>
<div class=q>(2) 太郎がうどんを選んだ理由を、日本語で書きなさい。<span class=pt>（2点）</span></div>
<div class=q>(3) 対話の内容に合うものを選びなさい。<span class=pt>（1点）</span><br><span class=ch>ア　Emma will make a speech about udon.　イ　Taro is going to make a speech next week.<br>ウ　Udon came to Kagawa 100 years ago.　エ　Taro doesn't like udon.</span></div>
<h2>問題6　長文 <span class=pt>（8点）</span></h2>
<div class=box>Haruto is a junior high school student. He has been a member of the baseball team for three years. When he was a first-year student, he could not play well. He often made mistakes in games, and he wanted to quit the team.<br>
One day, his coach said to him, "Haruto, you are always the first person to come to practice, and you clean the ground after practice. That is very important for our team." Haruto was surprised. He thought that only good players were important.<br>
After that, Haruto began to practice harder. He also started to talk to younger members and help them. Little by little, he became a better player. In his last summer tournament, he hit the ball well and helped his team win the game.<br>
Now Haruto says, "I learned that everyone has a role on a team. I want to keep trying hard in high school, too."</div>
<div class=q>(1) 1年生のころ、ハルトはどう思っていたか。日本語で書きなさい。<span class=pt>（2点）</span></div>
<div class=q>(2) コーチが「大切だ」と言ったハルトの行動を2つ、日本語で書きなさい。<span class=pt>（2点）</span></div>
<div class=q>(3) Did Haruto help his team win the game in his last summer tournament?　英語で答えなさい。<span class=pt>（2点）</span></div>
<div class=q>(4) 本文の内容に合うものを選びなさい。<span class=pt>（2点）</span><br><span class=ch>ア　Haruto was a good player from the beginning.　イ　The coach told Haruto to quit the team.<br>ウ　Haruto helped younger members of the team.　エ　Haruto doesn't want to play baseball in high school.</span></div>
<h2>問題7　英作文 <span class=pt>（3点）</span></h2>
<div class=q>あなたが好きな季節を1つ選び、その理由をふくめて、2文以上の英語で書きなさい。</div>
</body></html>"""
SHAKAI=HEAD("本番形式① 社会")+"<h1>本番形式① 社会（公立入試の練習）</h1>"+NOTE(50)+"""
<h2>問題1　世界の地理 <span class=pt>（8点）</span></h2>
<div class=q>資料Ⅰは、ブラジル・オーストラリア・サウジアラビア・ドイツの主な輸出品（上位2品目）を表したものである。</div>
<table><tr><th>資料Ⅰ</th><th>主な輸出品</th></tr><tr><td>ア</td><td>原油・石油製品</td></tr><tr><td>イ</td><td>鉄鉱石・石炭</td></tr><tr><td>ウ</td><td>大豆・原油</td></tr><tr><td>エ</td><td>機械類・自動車</td></tr></table>
<div class=q>(1) ブラジルにあたるものを、資料Ⅰのア〜エから選びなさい。<span class=pt>（2点）</span></div>
<div class=q>(2) EU（ヨーロッパ連合）の多くの国で使われている共通通貨を何というか。<span class=pt>（2点）</span></div>
<div class=q>(3) 一年中寒く、短い夏にだけこけ類などが生える気候を何というか。<span class=pt>（1点）</span></div>
<div class=q>(4) イギリスのロンドンは札幌より北にあるが、冬は札幌より温暖である。その理由を、「暖流」「偏西風」という語を使って書きなさい。<span class=pt>（3点）</span></div>
<h2>問題2　日本の地理 <span class=pt>（8点）</span></h2>
<div class=q>(1) 2万5千分の1の地形図で、地図上の長さが6cmのとき、実際の距離は何mか。<span class=pt>（2点）</span></div>
<div class=q>(2) 川が山地から平地に出たところにできる、扇のような形の地形を何というか。<span class=pt>（1点）</span></div>
<div class=q>(3) 香川県で、雨の少ない気候に備えて昔から多く作られてきたものは何か。<span class=pt>（2点）</span></div>
<div class=q>(4) 高知平野や宮崎平野で行われている、温暖な気候を生かして野菜を早い時期に出荷する栽培方法を何というか。<span class=pt>（1点）</span></div>
<div class=q>(5) 瀬戸内の気候の特徴として最も適切なものを選びなさい。<span class=pt>（2点）</span><br>
<span class=ch>ア　冬に雪や雨が多い。　イ　一年を通して降水量が少なく、温暖である。<br>ウ　夏に降水量が多く、冬は乾燥する。　エ　冬の平均気温が0℃を下回る。</span></div>
<h2>問題3　歴史（古代〜近世） <span class=pt>（9点）</span></h2>
<div class=q>(1) 聖徳太子が、役人の心構えを示すために定めたものを何というか。<span class=pt>（1点）</span></div>
<div class=q>(2) 次のできごとを、古い順に並べかえなさい。<span class=pt>（2点）</span><br><span class=ch>ア　応仁の乱　イ　大化の改新　ウ　関ヶ原の戦い　エ　承久の乱</span></div>
<div class=q>(3) 鎌倉幕府で、将軍が御家人に領地を与え、御家人が戦いのときに命がけで働いた関係を何というか。<span class=pt>（2点）</span></div>
<div class=q>(4) 室町時代に足利義満が始めた、勘合を使った明との貿易を何というか。<span class=pt>（1点）</span></div>
<div class=q>(5) 江戸時代の参勤交代が、大名にとって大きな負担になった理由を書きなさい。<span class=pt>（3点）</span></div>
<h2>問題4　歴史（近代〜現代） <span class=pt>（9点）</span></h2>
<div class=q>(1) 地租改正で、税は地価の何％を現金で納めることになったか。<span class=pt>（2点）</span></div>
<div class=q>(2) 日清戦争の講和条約を何というか。<span class=pt>（1点）</span></div>
<div class=q>(3) 1925年の普通選挙法で、選挙権をもつことになったのはどのような人か。<span class=pt>（2点）</span></div>
<div class=q>(4) 第二次世界大戦後に行われた農地改革の内容を、「地主」「小作人」という語を使って書きなさい。<span class=pt>（3点）</span></div>
<div class=q>(5) 1956年、日本が国際連合に加盟するきっかけとなった、ソ連との間で出された宣言を何というか。<span class=pt>（1点）</span></div>
<h2>問題5　公民（政治） <span class=pt>（8点）</span></h2>
<div class=q>(1) 日本国憲法の三つの基本原理をすべて書きなさい。<span class=pt>（2点）</span></div>
<div class=q>(2) 衆議院の優越が認められている理由を、「任期」「解散」という語を使って書きなさい。<span class=pt>（3点）</span></div>
<div class=q>(3) 重大な刑事裁判の第一審に、国民が参加する制度を何というか。<span class=pt>（1点）</span></div>
<div class=q>(4) 住民が条例の制定を請求するには、有権者の（　①　）以上の署名を集めて、（　②　）に請求する。①・②に入る語を書きなさい。<span class=pt>（2点）</span></div>
<h2>問題6　公民（経済） <span class=pt>（8点）</span></h2>
<div class=q>(1) ある商品の需要量が供給量を上回ると、価格は一般にどうなるか。<span class=pt>（1点）</span></div>
<div class=q>(2) 日本銀行の役割のうち、紙幣を発行する役割を何というか。<span class=pt>（1点）</span></div>
<div class=q>(3) 所得が多い人ほど税率が高くなるしくみを何というか。<span class=pt>（2点）</span></div>
<div class=q>(4) 欠陥商品によって被害を受けたとき、製造業者の過失を証明しなくても賠償を求めることができると定めた法律を何というか。<span class=pt>（1点）</span></div>
<div class=q>(5) 資料Ⅲは、ある年度の国の歳入の内訳である。公債金の割合が高いことには、どのような問題があるか。書きなさい。<span class=pt>（3点）</span></div>
<table><tr><th>資料Ⅲ　国の歳入</th><th>租税</th><th>公債金</th><th>その他</th></tr><tr><td>割合</td><td>約60％</td><td>約35％</td><td>約5％</td></tr></table>
<div class=small>（注）公債金＝国債を発行して借りたお金。</div>
</body></html>"""
SUGAKU=HEAD("本番形式① 数学")+"<h1>本番形式① 数学（私立入試の形）　12月25日</h1>"+NOTE(50)+"""
<h2>問題1　計算 <span class=pt>（各3点）</span></h2>
<div class=ch>(1) −7＋3×(−2)　　(2) (−2)²−3²　　(3) 2(3a−b)−(a−4b)<br>(4) 12a²b÷4ab　　(5) √12＋√27　　(6) (x＋3)(x−5) を展開しなさい</div>
<h2>問題2　小問 <span class=pt>（各3点）</span></h2>
<div class=q>(1) 方程式 3x−4＝11 を解きなさい。</div>
<div class=q>(2) 連立方程式 x＋y＝7、2x−y＝2 を解きなさい。</div>
<div class=q>(3) x²−9x＋20 を因数分解しなさい。</div>
<div class=q>(4) 2次方程式 x²−5x＋6＝0 を解きなさい。</div>
<div class=q>(5) y は x に反比例し、x＝3 のとき y＝4 である。x＝6 のときの y の値を求めなさい。</div>
<div class=q>(6) 赤玉3個と白玉2個が入った袋から、同時に2個取り出す。2個とも赤玉である確率を求めなさい。</div>
<h2>問題3　関数 <span class=pt>（7点）</span></h2>
<div class=q>放物線 y＝x² と直線 y＝x＋6 が、2点A、Bで交わっている。点Aの x座標は負、点Bの x座標は正である。Oは原点とする。</div>
<div class=q>(1) 点Aの座標を求めなさい。<span class=pt>（3点）</span><br>(2) 点Bの座標を求めなさい。<span class=pt>（2点）</span><br>(3) △OAB の面積を求めなさい。<span class=pt>（2点）</span></div>
<h2>問題4　図形 <span class=pt>（7点）</span></h2>
<div class=q>(1) 正五角形の1つの内角の大きさを求めなさい。<span class=pt>（2点）</span></div>
<div class=q>(2) 直角をはさむ2辺の長さが3cmと4cmの直角三角形の、斜辺の長さを求めなさい。<span class=pt>（2点）</span></div>
<div class=q>(3) 相似な2つの三角形があり、相似比は2：3である。小さいほうの面積が20cm²のとき、大きいほうの面積を求めなさい。<span class=pt>（3点）</span></div>
<div class=q style="margin-top:6mm">（計算はこの用紙の余白を使ってよい）</div>
</body></html>"""

out=sys.argv[1]; os.makedirs(out,exist_ok=True)
for nm,h in (("国語",KOKUGO),("英語",EIGO),("社会",SHAKAI),("数学",SUGAKU)):
    open(os.path.join(out,f"本番形式1_{nm}.html"),"w").write(h)
print("ok")
