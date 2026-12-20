# 12/25（金）本番形式①（私立入試の3教科：国語・英語・社会 各50分・50点）
# 出力：data.js に入れる問題（hk1・he1・hs1）とリスニング（LISTEN）、印刷用の問題用紙（HTML）
import json, sys, html
RKG="記号が正解と同じなら正解（ア・イ・ウ・エ）。"
RK="正解と同じ用語なら正解。漢字で書く用語をひらがなで書いたものや、漢字のまちがいは不正解。2つ以上答える問題は順番は自由で、全部そろって正解。"
RD="要点が入っていれば正解。言い方は自由。要点が足りなければ不正解。"
RN="数値・単位が正解と同じなら正解。"
RE="英語のつづり・形が正しければ正解。大文字小文字とピリオドの有無は問わない。正解と同じ意味の別の正しい英文も正解。"
RJ="意味が合っていれば正解（言い方は自由）。"
RO="記号の順番が正解と同じなら正解（「→」「、」などで区切ってもよい）。"
RW="2文以上の英文で、選んだ季節とその理由が書かれていて、文法・つづりの大きなまちがいがなければ正解。"
# (番号, appの問題文, 答え(|で別解), ルール, 解説, 点, k)
K=[
("問題一(1)","「会議で意見を述べる」の「述べる」の読み","の","ひらがなが正解と同じなら正解。","",1,"mem"),
("問題一(2)","「穏やかな天気」の「穏やか」の読み","おだやか","ひらがなが正解と同じなら正解。","",1,"mem"),
("問題一(3)","「責任を負う」の「負う」の読み","おう","ひらがなが正解と同じなら正解。","",1,"mem"),
("問題一(4)","「新しい技術を導入する」の「導入」の読み","どうにゅう","ひらがなが正解と同じなら正解。","",1,"mem"),
("問題一(5)","体をキタえる（漢字で）","鍛える|鍛","漢字が正しければ正解（送りがなはなくてもよい）。","",1,"mem"),
("問題一(6)","伝統をケイショウする（漢字で）","継承","漢字が正しければ正解。","",1,"mem"),
("問題一(7)","声がトドく（漢字で）","届く|届","漢字が正しければ正解（送りがなはなくてもよい）。","",1,"mem"),
("問題一(8)","研究のセイカを発表する（漢字で）","成果","漢字が正しければ正解。","",1,"mem"),
("問題二(1)","「おもしろくない」の「ない」と同じ用法のもの（記号）","イ",RKG,"「寒くない」の「ない」も、形容詞のあとについて打ち消す補助形容詞。「降らない」「知らない」は助動詞、「お金がない」は形容詞。",2,"think"),
("問題二(2)","「先生が来る」の「来る」を尊敬語に","いらっしゃる|おいでになる|来られる|お見えになる","尊敬語の形が正しければ正解。","",2,"mem"),
("問題二(3)","「勉強する」の活用の種類","サ行変格活用",RK,"「する」「〜する」はサ行変格活用。",2,"mem"),
("問題二(4)","一度に二つの利益を得ることを表す四字熟語","一石二鳥",RK,"",2,"mem"),
("問題二(5)","「すずめの涙」の意味","ごくわずかなこと|ほんの少し",RJ,"",2,"mem"),
("問題三(1)","「思ひ立ちて」を現代仮名遣いに","おもいたちて","ひらがなが正解と同じなら正解。","語中・語尾の「ひ」は「い」。",2,"mem"),
("問題三(2)","「ゆかしかりしかど」の意味（記号）","イ",RKG,"「ゆかし」＝見たい・知りたい（心がひかれる）。",2,"mem"),
("問題三(3)","「尊くこそおはしけれ」の、「こそ」に応じて文末の形が変わるきまり","係り結び|係り結びの法則",RK,"「こそ」→ 已然形（けれ）。",2,"mem"),
("問題三(4)","法師が山まで登らなかった理由（現代語で）","神へお参りすることが本来の目的だと思ったから",RD,"「神へ参るこそ本意なれと思ひて」＝神社にお参りすることこそが本来の目的だと思って。",3,"think"),
("問題三(5)","法師の失敗（どんな失敗をしたか）","山の上の石清水八幡宮にお参りせず、ふもとの寺社だけを拝んで帰ってしまった",RD,"極楽寺・高良はふもとの寺社。本当の石清水は山の上にあった。だから「先達（案内する人）はあらまほしき事なり」。",3,"think"),
("問題四(1)","【A】に入る接続語（記号）","ア",RKG,"頭の中だけでは「まとまりにくい」→ 紙に書くと「目に見える」。前と反対の内容が続くので逆接「ところが」。",2,"think"),
("問題四(2)","【B】に入る接続語（記号）","イ",RKG,"前の内容をまとめて言いかえているので「つまり」。",2,"think"),
("問題四(3)","「これ」が指す内容","思いついたことを紙に書き出すと、どの考えが大切で、どの考えとどの考えがつながっているのかが目に見えるようになること",RD,"指示語は直前を見る。",3,"think"),
("問題四(4)","説明しようとして言葉が出てこない部分は何か（本文から12字で抜き出し）","まだ理解できていない部分",RK,"",2,"think"),
("問題四(5)","筆者の考え（30字以内）","メモは記録のためだけでなく、考えるための道具でもある。",RD,"最後の段落の「このように」のあとが筆者のまとめ。",3,"think"),
("問題五(1)","「ぼく」が返事ができなかった理由","早く外に行きたかったから",RD,"直後の「正直に言えば、早く外に行きたかったのだ」。",2,"think"),
("問題五(2)","「ぼく」が自分をはずかしく思ったのは、何を見たからか","美咲の手が少しふるえているのを見たから",RD,"",2,"think"),
("問題五(3)","最後の美咲の気持ち（記号）","イ",RKG,"歌は「まだばらばら」だったので「うまくなって満足」ではない。みんながもどってきてくれたことがうれしい。",2,"think"),
("問題五(4)","この文章の表現の特徴（記号）","イ",RKG,"「ぼく」の目から見た場面と、「ぼく」の気持ちの変化（返事ができない→はずかしい→声をかける）。",2,"think"),
]
E=[
("問題1 A No.1","リスニング A No.1（記号）","イ",RKG,"In the afternoon, I'll do my homework. → 午後は宿題。",1,"think"),
("問題1 A No.2","リスニング A No.2（記号）","ウ",RKG,"It's next to the hospital. → 病院のとなり。",1,"think"),
("問題1 B No.1","リスニング B No.1（記号）","イ",RKG,"How long will you stay there? → For three days.（期間を答える）",1,"think"),
("問題1 B No.2","リスニング B No.2（記号）","ア",RKG,"店員の May I help you? → 白いTシャツをさがしている → How about this one?（こちらはいかがですか）",1,"think"),
("問題1 B No.3","リスニング B No.3（記号）","イ",RKG,"You look tired. → 夜おそくまで勉強した → 今夜は早く寝たほうがいい。",1,"think"),
("問題1 C No.1","リスニング C No.1 リサが日本に来たのはいつか（日本語）","2週間前",RJ,"I came to Japan from Australia two weeks ago.",1,"think"),
("問題1 C No.2","リスニング C No.2 What did Lisa do for the first time last Saturday?","She made udon.|She made udon for the first time.",RE,"I made udon there for the first time.",2,"think"),
("問題2(1)","「1年の8番目の月」を英語で","August",RE,"",2,"mem"),
("問題2(2)","I'm (　　) in Japanese history.（興味がある）","interested",RE,"be interested in 〜",2,"mem"),
("問題2(3)","My sister is a (　　). She works at a restaurant and cooks food.","cook|chef",RE,"",2,"mem"),
("問題2(4)","Thursday comes after (　　).","Wednesday",RE,"",2,"mem"),
("問題2(5)","I have to (　　) my room before dinner.（掃除する）","clean",RE,"",2,"mem"),
("問題3(1)","If it (　　) tomorrow, we will not go to the zoo.（rain）","rains",RE,"if の文では、未来のことも現在形。主語 it なので rains。",2,"think"),
("問題3(2)","This is the most (　　) movie I have ever seen.（記号）","イ",RKG,"「おもしろい（物）」は interesting。most のあとなので形容詞。",2,"think"),
("問題3(3)","Ken has (　　) in Kagawa since he was born.（live）","lived",RE,"has ＋ 過去分詞（現在完了・継続）。",2,"think"),
("問題3(4)","The letter (　　) by my grandmother was very long.（write）","written",RE,"「祖母によって書かれた手紙」＝過去分詞の後置修飾。",2,"think"),
("問題3(5)","I wish I (　　) a bird.（記号）","ウ",RKG,"I wish I were 〜（仮定法）。",2,"think"),
("問題4(1)","(I / you / want / to / help) me.","I want you to help me.",RE+"語順が正しいこと。","want ＋ 人 ＋ to 〜（人に〜してほしい）。",2,"think"),
("問題4(2)","Do you know (is / who / that / man)?","Do you know who that man is?",RE+"語順が正しいこと。","間接疑問：疑問詞 ＋ 主語 ＋ 動詞。",2,"think"),
("問題4(3)","This is the bag (bought / my / me / father / for).","This is the bag my father bought for me.",RE+"語順が正しいこと。","名詞 ＋ 主語 ＋ 動詞（関係代名詞の省略）。",2,"think"),
("問題5(1)","対話文 ①に入る文（記号）","イ",RKG,"このあと太郎が「1000年以上前にうどんが香川に来た」と歴史を答えている。",2,"think"),
("問題5(2)","太郎がうどんを選んだ理由（日本語）","外国の人に香川のことを知ってもらいたいから",RD,"Because I want people from other countries to know about Kagawa.",2,"think"),
("問題5(3)","対話文の内容に合うもの（記号）","イ",RKG,"I'm going to make a speech about it in English class next week.",1,"think"),
("問題6(1)","1年生のころ、ハルトが思っていたこと（日本語）","チームをやめたいと思っていた",RD,"he wanted to quit the team.",2,"think"),
("問題6(2)","コーチが大切だと言ったハルトの行動（日本語・2つ）","いつも最初に練習に来ること・練習のあとグラウンドを掃除すること",RD+"2つそろって正解。","you are always the first person to come to practice, and you clean the ground after practice.",2,"think"),
("問題6(3)","Did Haruto help his team win the game in his last summer tournament?","Yes, he did.",RE,"Did 〜? → Yes, he did.",2,"think"),
("問題6(4)","本文の内容に合うもの（記号）","ウ",RKG,"He also started to talk to younger members and help them.",2,"think"),
("問題7","英作文：好きな季節とその理由（2文以上）","I like summer. Because I can swim in the sea.|I like spring because it is warm. I can see beautiful flowers.",RW,"例：I like winter. I can enjoy skiing with my family. ／ My favorite season is spring because it is warm.",3,"think"),
]
S=[
("問題1(1)","資料Ⅰのうちブラジル（記号）","ウ",RKG,"ブラジルは大豆・原油・鉄鉱石。ア＝サウジアラビア（原油）、イ＝オーストラリア（鉄鉱石・石炭）、エ＝ドイツ（機械類・自動車）。",2,"think"),
("問題1(2)","EU（ヨーロッパ連合）の多くの国が使う共通通貨","ユーロ",RK,"",2,"mem"),
("問題1(3)","一年中寒く、短い夏にこけ類が生える気候","ツンドラ気候",RK,"",1,"mem"),
("問題1(4)","ロンドンが札幌より北にあるのに冬が温暖な理由","暖流（北大西洋海流）の上をふく偏西風の影響を受けるから",RD+"「暖流」と「偏西風」の両方が入って正解。","",3,"think"),
("問題2(1)","2万5千分の1の地形図で6cmは実際の何m","1500m|1.5km",RN,"6cm×25000＝150000cm＝1500m。",2,"think"),
("問題2(2)","川が山地から平地に出たところにできる扇形の地形","扇状地",RK,"",1,"mem"),
("問題2(3)","香川県で、雨の少ない気候に備えて多く作られたもの","ため池",RK,"",2,"mem"),
("問題2(4)","温暖な気候を生かして、野菜を早い時期に出荷する栽培","促成栽培",RK,"",1,"mem"),
("問題2(5)","瀬戸内の気候の特徴（記号）","イ",RKG,"",2,"think"),
("問題3(1)","聖徳太子が役人の心構えを示したもの","十七条の憲法",RK,"",1,"mem"),
("問題3(2)","できごとを古い順に（記号）","イ→エ→ア→ウ",RO,"大化の改新（645）→ 承久の乱（1221）→ 応仁の乱（1467）→ 関ヶ原の戦い（1600）。",2,"think"),
("問題3(3)","将軍が領地を与え、御家人が戦いに参加する関係","御恩と奉公",RK,"",2,"mem"),
("問題3(4)","足利義満が始めた、勘合を使った明との貿易","勘合貿易|日明貿易",RK,"",1,"mem"),
("問題3(5)","参勤交代が大名にとって負担になった理由","領地と江戸の往復や江戸での生活に多くの費用がかかったから",RD,"",3,"think"),
("問題4(1)","地租改正で、税は地価の何％を現金で納めることになったか","3％|3%",RN,"",2,"mem"),
("問題4(2)","日清戦争の講和条約","下関条約",RK,"",1,"mem"),
("問題4(3)","1925年の普通選挙法で選挙権をもった人","満25歳以上のすべての男子|満25歳以上の男子|25歳以上の男子",RK+"「満25歳以上」と「男子」の両方で正解。","",2,"mem"),
("問題4(4)","戦後の農地改革の内容","政府が地主の土地を買い上げて小作人に安く売りわたし、自作農を増やした",RD,"",3,"think"),
("問題4(5)","1956年、日本の国際連合加盟のきっかけとなった宣言","日ソ共同宣言",RK,"",1,"mem"),
("問題5(1)","日本国憲法の三つの基本原理","国民主権・基本的人権の尊重・平和主義",RK,"",2,"mem"),
("問題5(2)","衆議院の優越が認められている理由","任期が短く解散もあるので、国民の意見をより反映しやすいから",RD,"",3,"think"),
("問題5(3)","重大な刑事裁判の第一審に国民が参加する制度","裁判員制度",RK,"",1,"mem"),
("問題5(4)","条例の制定の請求に必要な署名と、請求先","有権者の50分の1以上・首長",RK,"",2,"mem"),
("問題6(1)","需要量が供給量を上回ると、価格はどうなるか","上がる",RJ,"",1,"think"),
("問題6(2)","日本銀行が紙幣を発行する役割","発券銀行",RK,"",1,"mem"),
("問題6(3)","所得が多い人ほど税率が高くなるしくみ","累進課税",RK,"",2,"mem"),
("問題6(4)","欠陥商品の被害で、製造業者の過失を証明しなくても賠償を求められる法律","製造物責任法|PL法",RK,"",1,"mem"),
("問題6(5)","資料Ⅲ 公債金の割合が高いことの問題点","借金の返済や利子の支払いが、将来の世代の負担になる",RD,"公債金＝国の借金（国債）。",3,"think"),
]
M=[
("問題1(1)","−7＋3×(−2) を計算","−13",RN,"かけ算を先に。3×(−2)＝−6。",3,"think"),
("問題1(2)","(−2)²−3² を計算","−5",RN,"(−2)²＝4、3²＝9。",3,"think"),
("問題1(3)","2(3a−b)−(a−4b) を計算","5a＋2b",RN,"−(a−4b)＝−a＋4b。",3,"think"),
("問題1(4)","12a²b÷4ab を計算","3a",RN,"",3,"think"),
("問題1(5)","√12＋√27 を計算","5√3",RN,"2√3＋3√3。",3,"think"),
("問題1(6)","(x＋3)(x−5) を展開","x²−2x−15",RN,"",3,"think"),
("問題2(1)","3x−4＝11 を解く","x＝5|5",RN,"",3,"think"),
("問題2(2)","x＋y＝7、2x−y＝2 を解く","x＝3, y＝4",RN+"x と y の両方そろって正解。","2式をたすと 3x＝9。",3,"think"),
("問題2(3)","x²−9x＋20 を因数分解","(x−4)(x−5)",RN,"かけて20・たして−9 の2数は −4 と −5。",3,"think"),
("問題2(4)","x²−5x＋6＝0 を解く","x＝2, 3|2, 3",RN+"2つそろって正解。","(x−2)(x−3)＝0。",3,"think"),
("問題2(5)","y は x に反比例し、x＝3 のとき y＝4。x＝6 のときの y","2",RN,"xy＝12。",3,"think"),
("問題2(6)","赤玉3個・白玉2個から同時に2個取り出すとき、2個とも赤玉の確率","3/10|10分の3",RN,"取り出し方は全部で10通り、2個とも赤は3通り。",3,"think"),
("問題3(1)","点A（x座標が負の交点）の座標","(−2, 4)",RN,"x²＝x＋6 → (x＋2)(x−3)＝0。",3,"think"),
("問題3(2)","点Bの座標","(3, 9)",RN,"",2,"think"),
("問題3(3)","△OAB の面積","15",RN,"直線と y軸の交点(0, 6)で2つの三角形に分ける：6×2÷2＋6×3÷2＝15。",2,"think"),
("問題4(1)","正五角形の1つの内角","108°|108",RN,"内角の和 180°×3＝540°、540÷5。",2,"think"),
("問題4(2)","直角をはさむ2辺が3cmと4cmの直角三角形の斜辺","5cm|5",RN,"三平方の定理 3²＋4²＝5²。",2,"think"),
("問題4(3)","相似比2：3。小さいほうの面積が20cm²のとき大きいほうの面積","45cm²|45",RN,"面積比は 4：9。",3,"think"),
]

for nm,L in (("国語",K),("英語",E),("社会",S),("数学",M)):
    t=sum(x[5] for x in L); assert t==50,(nm,t)
LISTEN={
"A1":["A: Hi, Ken. What are you going to do this Sunday?","B: I'm going to play baseball in the park in the morning. In the afternoon, I'll do my homework.","Question: What will Ken do on Sunday afternoon?"],
"A2":["A: Excuse me. How can I get to the city library?","B: Go straight and turn left at the second corner. It's next to the hospital.","Question: Where is the city library?"],
"B1":["A: I'm going to visit Kyoto with my family tomorrow.","B: That's nice. How long will you stay there?","What will A say next?"],
"B2":["A: May I help you?","B: Yes. I'm looking for a white T-shirt.","What will A say next?"],
"B3":["A: You look tired, Mika.","B: Yes. I studied until late last night.","What will A say next?"],
"C":["Hello, everyone. I'm Lisa.","I came to Japan from Australia two weeks ago.","I'm staying with the Tanaka family in Takamatsu.","Last Saturday, Mrs. Tanaka took me to an udon shop.","I made udon there for the first time.","It was difficult, but it was fun.","Next month, I want to climb a mountain in Kagawa with my host family.","Thank you."],
}
def esc(s): return json.dumps(s, ensure_ascii=False)
def items(L, pre):
    out=[]
    for i,(ref,q,a,rule,exp,sc,k) in enumerate(L,1):
        out.append('Object.assign(A(%s,%s,%s,%s,%s,[]),{ref:%s,sc:%d,k:%s})'%(esc(f"{pre}-{i}"),esc(q),esc(a.split('|')),esc(rule),esc(exp),esc(ref),sc,esc(k)))
    return ",\n".join(out)
if sys.argv[1]=="js":
    print("/* 12/25 本番形式①（私立入試の3教科）：tools/gen/honban1.py */")
    print("BLOCKS.push(")
    print('{ id:"hk1", day:"bank0", subj:"kokugo", type:"drill", title:"本番形式① 国語", items:[\n%s\n] },'%items(K,"hk1"))
    print('{ id:"he1", day:"bank0", subj:"eigo", type:"drill", title:"本番形式① 英語", items:[\n%s\n] },'%items(E,"he1"))
    print('{ id:"hs1", day:"bank0", subj:"shakai", type:"drill", title:"本番形式① 社会", items:[\n%s\n] },'%items(S,"hs1"))
    print('{ id:"hm1", day:"bank0", subj:"sugaku", type:"drill", title:"本番形式① 数学", items:[\n%s\n] }'%items(M,"hm1"))
    print(");")
    print("const LISTEN = %s;"%json.dumps(LISTEN,ensure_ascii=False))
