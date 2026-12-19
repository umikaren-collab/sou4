# 12/20〜12/24 の新しい問題：社会⑤〜⑧（sj5〜sj8）、弱点プラス（pc2 社会・pk2 国語・pe3 英語・nm6 数学・nr5 理科）、音読の新しい8セット
# 弱点プラスは いつものドリル・声の一問一答・入試対策アプリで何度もまちがえた所から作った
import json
RK="正解と同じ用語なら正解。漢字で書く用語をひらがなで書いたものや、漢字のまちがいは不正解。2つ以上答える問題は順番は自由で、全部そろって正解。"
RD="要点が入っていれば正解。言い方は自由。要点が足りなければ不正解。"
RN="数値・式・単位が正解と同じなら正解（同じ値の別の書き方も正解。単位がある問題は単位も必要）。"
RJ="意味が合っていれば正解（言い方は自由）。文法の用語は正確に。"
RE="英語のつづり・形が正しければ正解。大文字小文字とピリオドの有無は問わない。正解と同じ意味の別の正しい英文も正解。"
SJ5=[  # 憲法と人権
("日本国憲法の三つの基本原理","国民主権・基本的人権の尊重・平和主義",""),
("日本国憲法が施行された年月日","1947年5月3日","公布は1946年11月3日。"),
("国民の自由と権利は、国民の「不断の努力」によって保持しなければならないと定めた条","第12条","何度もまちがえている所。"),
("表現の自由を定めた条","第21条",""),
("「健康で文化的な最低限度の生活」を営む権利（生存権）を定めた条","第25条",""),
("すべて国民は法の下に平等であると定めた条","第14条",""),
("人権が制限されることがある、社会全体の利益という考え方","公共の福祉",""),
("日照権などをふくむ、良い環境で生活する権利","環境権","新しい人権。"),
("自分の私生活を勝手に公開されない権利","プライバシーの権利",""),
("国や地方公共団体がもつ情報を手に入れることができる権利","知る権利","情報公開制度で保障。"),
("臓器提供意思表示カードなど、自分の生き方を自分で決める権利","自己決定権",""),
("労働三権（3つ）","団結権・団体交渉権・団体行動権|団結権・団体交渉権・争議権",""),
("国民の三大義務（3つ）","子どもに普通教育を受けさせる義務・勤労の義務・納税の義務",""),
("憲法改正の発議には、各議院の総議員の（　）以上の賛成が必要","3分の2",""),
("憲法改正の国民投票では、有効投票の（　）の賛成で承認","過半数",""),
("天皇は日本国と日本国民統合の何とされているか","象徴",""),
("天皇が内閣の助言と承認によって行う、形式的・儀礼的な行為","国事行為",""),
]
SJ6=[  # 国会・内閣・選挙
("国会は国権の最高機関で、国の唯一の（　）機関","立法",""),
("毎年1回、1月に召集され、会期が150日間の国会","常会|通常国会",""),
("衆議院の解散による総選挙の日から30日以内に召集される国会","特別会|特別国会",""),
("国会議員が、会期中は原則として逮捕されない特権","不逮捕特権","身分保障の1つ。何度もまちがえている所。"),
("国会議員が、議院で行った演説・発言・表決について、院外で責任を問われない特権","免責特権","身分保障の1つ。"),
("衆議院議員の任期","4年","解散がある。"),
("参議院議員の任期","6年","3年ごとに半数を改選。解散はない。"),
("衆議院だけに認められていること（2つ）","予算の先議・内閣不信任の決議|予算の先議権・内閣不信任決議",""),
("衆議院で可決し参議院で否決された法律案は、衆議院で出席議員の（　）以上の賛成で再可決すると法律になる","3分の2",""),
("内閣が国会の信任の上に成り立ち、国会に対して連帯して責任を負うしくみ","議院内閣制",""),
("内閣総理大臣は（　）の中から国会が指名する","国会議員",""),
("内閣不信任の決議が可決されると、内閣は10日以内に衆議院を解散するか、（　）しなければならない","総辞職",""),
("内閣総理大臣と国務大臣が開く会議","閣議",""),
("選挙の4原則","普通選挙・平等選挙・直接選挙・秘密選挙",""),
("選挙権をもつ年齢","満18歳以上|18歳以上",""),
("衆議院議員の被選挙権の年齢","満25歳以上|25歳以上",""),
("参議院議員の被選挙権の年齢","満30歳以上|30歳以上",""),
("選挙区ごとの有権者の数の差によって、1票の価値に差が出る問題","一票の格差",""),
("政権を担当している政党","与党","担当していない政党は野党。"),
]
SJ7=[  # 地方自治と財政
("地方自治の本旨の2つ","住民自治・団体自治","何度もまちがえている所。住民が自分たちで決める＝住民自治、国から独立して決める＝団体自治。"),
("住民が首長と地方議員の2種類の代表を直接選ぶしくみ","二元代表制",""),
("地方議会が法律の範囲内で定める、その地域だけのきまり","条例",""),
("条例の制定・改廃の請求に必要な署名と、請求先","有権者の50分の1以上・首長",""),
("首長や議員の解職請求（リコール）に必要な署名（原則）と、請求先","有権者の3分の1以上・選挙管理委員会",""),
("都道府県知事の被選挙権の年齢","満30歳以上|30歳以上",""),
("市町村長の被選挙権の年齢","満25歳以上|25歳以上",""),
("特定の問題について、住民の意思を投票で問うこと","住民投票",""),
("地方公共団体が自分で集める財源（地方税など）","自主財源",""),
("地方公共団体の間の財政の格差を小さくするため国から配分される、使い道が自由なお金","地方交付税交付金|地方交付税",""),
("国が使い道を指定して地方公共団体に支出するお金","国庫支出金",""),
("地方公共団体の借金","地方債",""),
("国の借金（国が発行する債券）","国債","何度もまちがえている所。"),
("所得が多い人ほど税率が高くなるしくみ","累進課税",""),
("消費税のように、税を納める人と負担する人がちがう税","間接税",""),
("政府が税金や公共事業によって景気を安定させようとする政策","財政政策","日本銀行が行うのは金融政策。"),
("日本銀行の3つの役割","発券銀行・銀行の銀行・政府の銀行",""),
]
SJ8=[  # 資料の読み取り
("割合（％）のグラフで、割合が下がっても実際の量が増えていることがある。その理由","全体の量が増えているから",""),
("「〜は〇倍以上になった」が正しいか確かめる計算","後の数÷前の数",""),
("全体が80万人で、その25％は何万人？","20万人",""),
("2万5千分の1の地形図で、等高線（主曲線）は何mごと？","10m",""),
("5万分の1の地形図で、等高線（主曲線）は何mごと？","20m",""),
("川が山地から平地に出たところにできる、扇の形の地形","扇状地","水はけがよく果樹園が多い。"),
("川の河口付近にできる、土砂が積もった平らな地形","三角州",""),
("夏に降水量が多く、冬は晴れて乾燥する日本の気候","太平洋側の気候",""),
("冬に雪や雨が多い日本の気候","日本海側の気候","北西の季節風の影響。"),
("一年を通して降水量が少なく、温暖な気候（香川県など）","瀬戸内の気候","夏も冬も山地が季節風をさえぎる。"),
("すそが広い「富士山型」の人口ピラミッドの国の特徴","出生率が高い|子どもが多い","発展途上国に多い。"),
("すそがせまい「つぼ型」の人口ピラミッドが表すこと","少子高齢化",""),
("グラフや表の問題で「正しいものをすべて」選ぶときのやり方","1つずつ資料と照らし合わせて〇か✕をつける",""),
("資料問題で、最初にたしかめること（2つ）","何と何を比べているか・単位",""),
]
PC2=[  # 社会 弱点プラス（声の一問一答・ドリルでまちがえた所）
("国が使い道を指定して地方公共団体に支出するお金","国庫支出金",""),
("『法の精神』で三権分立を説いたフランスの思想家","モンテスキュー",""),
("無実の罪","えん罪",""),
("非政府組織の略称（アルファベット3文字）","NGO",""),
("室町幕府で将軍を補佐した役職","管領",""),
("アマゾン川流域に広がる熱帯雨林","セルバ",""),
("企業の社会的責任の略称（アルファベット3文字）","CSR",""),
("浄土宗を開いた人物","法然",""),
("足利義満が始めた、勘合を使った明との貿易","勘合貿易|日明貿易",""),
("夏に乾燥に強いオリーブやぶどう、冬に小麦をつくる農業","地中海式農業",""),
("インドのICT（情報通信技術）産業の中心都市","ベンガルール|バンガロール",""),
("異なる通貨を交換するときの比率","為替相場|為替レート",""),
("障がいのある人もない人も、ともに生活できる社会をめざす考え方","ノーマライゼーション",""),
("経度が15度ちがうと、時差は何時間？","1時間",""),
("衆議院と参議院の議決が異なるときに開かれる会議","両院協議会",""),
("一年中寒く、短い夏にだけこけ類が生える気候","ツンドラ気候","ドリルで6回まちがえている所。"),
("元禄文化が栄えた地域","上方|大阪・京都","化政文化は江戸。"),
("化政文化の中心となった都市","江戸",""),
("裁判官をやめさせるかどうかを国会が判断する裁判","弾劾裁判",""),
("国民が最高裁判所の裁判官を適任かどうか審査する制度","国民審査",""),
]
PK2=[  # 国語 弱点プラス（古語・係り結び・文法）
("古語「ゆかし」の意味","見たい・聞きたい・知りたい|心ひかれる","ドリルで7回まちがえている所。"),
("古語「あさまし」の意味","驚きあきれる|意外だ",""),
("古語「あやし」の意味（1つ）","不思議だ|身分が低い|粗末だ",""),
("古語「をかし」の意味","趣がある|おもしろい",""),
("古語「あはれ」の意味","しみじみとした趣がある|しみじみと心が動く",""),
("古語「いと」の意味","とても|たいそう",""),
("古語「つとめて」の意味","早朝|翌朝",""),
("古語「うつくし」の意味","かわいらしい",""),
("古語「ありがたし」の意味","めったにない|珍しい",""),
("『枕草子』「やうやう白くなりゆく山ぎは」の「山ぎは」の意味","山に接する空のあたり|山の稜線に接する空",""),
("係り結びで、「こそ」があるとき、文末は何形になるか","已然形","ぞ・なむ・や・か は連体形。"),
("係り結びで、「ぞ・なむ・や・か」があるとき、文末は何形になるか","連体形",""),
("係助詞「や・か」の意味","疑問・反語",""),
("古文の助動詞「ず」の意味","打ち消し",""),
("「やうやう」を現代仮名遣いに","ようよう",""),
("「いふ」を現代仮名遣いに","いう",""),
("「勉強する」の活用の種類","サ行変格活用",""),
("「来る」の活用の種類","カ行変格活用",""),
("「この本はおもしろくない」の「ない」の品詞","補助形容詞|形容詞",""),
("接続語「または」の種類","対比・選択|選択",""),
]
PE3=[  # 英語 弱点プラス（関係代名詞・分詞・会話）
("Everything (　　) he said was true.（関係代名詞を1語）","that",""),
("The people (　　) work at this store are kind.（関係代名詞を1語）","who|that",""),
("I have a cat which (　　) white.（be動詞を適切な形に）","is",""),
("This is the book (　　) I bought yesterday.（関係代名詞を1語）","which|that",""),
("I have a friend (　　) father is a doctor.（関係代名詞を1語）","whose",""),
("The girl (　　) with Tom is my sister.（talk を適切な形に）","talking",""),
("This is a picture (　　) by my brother.（paint を適切な形に）","painted",""),
("The boy who (　　) next to me is Ken.（sit を「座っている」の意味になる形に・2語）","is sitting",""),
("Do you know what this word (　　)?（mean を適切な形に）","means","間接疑問の中は ふつうの文の語順・三単現の s。"),
("英語にする：この本は多くの人に読まれています。","This book is read by many people.",""),
("英語にする：私はテニスをしている女の子を知っています。","I know the girl playing tennis.|I know the girl who is playing tennis.",""),
("英語にする：これは私が昨日書いた手紙です。","This is the letter I wrote yesterday.|This is the letter which I wrote yesterday.|This is the letter that I wrote yesterday.",""),
("並べかえ：I don't know (where / lives / he).","I don't know where he lives.",""),
("「〜を説明する」を英語で","explain",""),
("「旅行の準備をする」を英語で（3語）","prepare for a trip","まだ✕の問題。"),
("the first month of the year","January",""),
("the day after Friday","Saturday",""),
("A: Shall I carry your bag?　B: (　　)（「はい、お願いします」2語）","Yes, please.",""),
("A: Would you like something to drink?　の意味","何か飲み物はいかがですか",""),
("「〜するのはどうですか（〜しませんか）」を Why で始めて（3語）","Why don't you|Why don't we",""),
]
NM6=[  # 数学 弱点プラス（ドリル・模試でまちがえた所）
("正五角形の1つの内角は何度？","108°",""),
("六角形の内角の和は何度？","720°","180°×(6−2)。"),
("正六角形の対角線の本数","9本","6×(6−3)÷2。2で割るのを忘れない。"),
("相似比2：3の2つの三角形。小さいほうの面積が20cm²のとき、大きいほうの面積","45cm²","面積比は2²：3²＝4：9。"),
("相似比2：3の2つの立体。小さいほうの体積が16cm³のとき、大きいほうの体積","54cm³","体積比は2³：3³＝8：27。"),
("2けたの自然数。十の位と一の位の和は11。位を入れかえた数はもとの数より27大きい。もとの数","47",""),
("放物線 y＝x² と直線 y＝x＋6 の交点のうち、x座標が負の点の座標","(−2, 4)",""),
("赤玉3個・白玉2個から2個同時に取り出す。2個とも赤玉の確率","3/10","取り出し方は全部で10通り。"),
("2(3a−b)−(a−4b) を計算","5a＋2b","まだ✕の問題。−(a−4b)＝−a＋4b。"),
("−3²＋(−2)³ を計算","−17","−3²＝−9、(−2)³＝−8。"),
("√12＋√27 を計算","5√3",""),
("6/√2 の分母を有理化","3√2",""),
("(x＋3)(x−5) を展開","x²−2x−15",""),
("x²−9x＋20 を因数分解","(x−4)(x−5)",""),
("2x²−8＝0 を解く","x＝±2",""),
("y＝ax² で、xが1から3まで増加するときの変化の割合が8。aの値","2","変化の割合＝a×(1＋3)。"),
("ある数を3倍して4をひくと11になる。ある数","5",""),
]
NR5=[  # 理科 弱点プラス（ドリル・模試でまちがえた所）
("水溶液にしたとき、水素イオンを生じる物質","酸","ドリルで6回まちがえている所。"),
("水溶液にしたとき、水酸化物イオンを生じる物質","アルカリ",""),
("1種類の物質が2種類以上の物質に分かれる化学変化","分解",""),
("ばねばかりではかることができるのは、重さと質量のどちらか","重さ","質量は上皿てんびんではかる。"),
("減数分裂でできた生殖細胞の染色体の数は、体細胞と比べてどうなるか","半分になる|半分",""),
("イカやアサリのように、内臓が外とう膜でおおわれている動物","軟体動物",""),
("液体を加熱して出てくる気体を冷やし、再び液体としてとり出す方法","蒸留",""),
("液体や気体が移動することで熱が運ばれる伝わり方","対流",""),
("塩化銅水溶液の色","青色",""),
("マグネシウムと酸素は3：2の質量比で結びつく。マグネシウム1.2gと結びつく酸素","0.8g",""),
("気温20℃（飽和水蒸気量17.3g/m³）で、水蒸気量8.65g/m³の空気の湿度","50%","8.65÷17.3×100。"),
("水90gに砂糖10gをとかした水溶液の質量パーセント濃度","10%","10÷(90＋10)×100。全体は水溶液の質量。"),
("質量2kgの物体を1.5m持ち上げる仕事（100gの物体にはたらく重力を1Nとする）","30J","20N×1.5m。"),
("6Vの電圧で2Aの電流が流れる電熱線の抵抗","3Ω",""),
("4Wの電熱線に5分間電流を流したときに発生する熱量","1200J","4W×300秒。分を秒に直す。"),
("酸化銅と炭素を加熱したときに発生する気体","二酸化炭素",""),
("北緯34°の地点での、秋分の日の太陽の南中高度","56°","90°−34°。"),
]
def esc(s): return json.dumps(s, ensure_ascii=False)
def items(L, pre, rule):
    return ",\n".join('A(%s,%s,%s,%s,%s,[])'%(esc(f"{pre}-{i}"),esc(q),esc(a.split('|')),esc(rule),esc(e)) for i,(q,a,e) in enumerate(L,1))
def blk(id,day,subj,title,L,rule):
    return '{ id:"%s", day:"%s", subj:"%s", type:"drill", min:50, title:%s, items:[\n%s\n] }'%(id,day,subj,esc(title),items(L,id,rule))
out=["/* 12/20〜12/24 の新しい問題：tools/gen/week1221.py */","BLOCKS.push("]
B=[blk("sj5","bank0","shakai","社会 弱点：憲法と人権",SJ5,RK),
   blk("sj6","bank0","shakai","社会 弱点：国会・内閣・選挙",SJ6,RK),
   blk("sj7","bank0","shakai","社会 弱点：地方自治と財政",SJ7,RK),
   blk("sj8","bank0","shakai","社会 弱点：資料の読み取り",SJ8,RD),
   blk("pc2","bank","shakai","社会 弱点プラス②（声の一問一答・ドリルでまちがえた所）",PC2,RK),
   blk("pk2","bank","kokugo","国語 弱点プラス②（古語・係り結び・文法）",PK2,RJ),
   blk("pe3","bank","eigo","英語 弱点プラス③（関係代名詞・分詞・会話）",PE3,RE),
   blk("nm6","bank","sugaku","数学 弱点プラス⑥（ドリル・模試でまちがえた所）",NM6,RN),
   blk("nr5","bank","rika","理科 弱点プラス⑤（ドリル・模試でまちがえた所）",NR5,RN)]
out.append(",\n".join(B)); out.append(");")
OND=[
{"id":"o-n1","kind":"文","title":"関係代名詞（who・which・that・whose）","tip":"関係代名詞の前で切らずに、名詞と説明をひと息で。","s":[
"I have a friend who lives in Canada.","The man who is talking with Ms. Green is our new teacher.","This is the bike which my father bought for me.","The bus that goes to the station leaves at seven.","She is the singer who everyone in my class likes.","I know a boy whose mother is a doctor.","The pictures which you took in Kyoto are beautiful.","Everything that he said was true.","Is there anything that I can do for you?","The students who are playing in the gym are my classmates."]},
{"id":"o-n2","kind":"文","title":"リスニングに出る会話表現","tip":"気持ちをこめて。Yes/No で答える疑問文は語尾を上げる。","s":[
"Excuse me. Could you tell me the way to the station?","How long does it take to get there?","Shall I help you with your bag?","Why don't we go shopping this weekend?","What's wrong? You look tired.","I'm sorry, but I can't go with you today.","May I speak to Mr. Tanaka, please?","Would you like something to drink?","That sounds great. What time should we meet?","Can I leave a message for her?"]},
{"id":"o-n3","kind":"文","title":"比較・接続詞（if・when・because・so）","tip":"長い文は、接続詞の前で軽く区切る。","s":[
"Mt. Fuji is the highest mountain in Japan.","This book is more interesting than that one.","Tom can run as fast as his brother.","Which do you like better, summer or winter?","If it is sunny tomorrow, we will play baseball.","When I got home, my mother was cooking dinner.","I think that English is very useful.","I was late for school because I got up late.","He studied hard, so he passed the test.","Kagawa is the smallest prefecture in Japan."]},
{"id":"o-n4","kind":"文","title":"意見を言う表現（英作文にそのまま使える）","tip":"I think・because・For example をはっきり。","s":[
"I think it is important to help each other.","I agree with your idea because it is good for the environment.","I don't think students should use smartphones in class.","In my opinion, reading books is better than watching TV.","There are two reasons.","First, we can learn a lot from other people.","Second, it is good for our health.","For example, we can walk to school every day.","I want to be a person who can help others.","That is why I like living in Kagawa."]},
{"id":"p-n1","kind":"文章","title":"職場体験","tip":"1文ずつ合格したら、最後に通して読む。","s":[
"Last month, I joined a work experience program.","I worked at a nursery school for three days.","At first, I didn't know how to talk with the children.","Then a teacher told me to smile and listen to them.","After that, the children began to play with me.","Through this experience, I learned the importance of communication."]},
{"id":"p-n2","kind":"文章","title":"外国の友だちへのメール","tip":"1文ずつ合格したら、最後に通して読む。","s":[
"Hi Emma, thank you for your e-mail.","I was happy to hear that you will come to Japan next spring.","I want to show you around Takamatsu.","We can visit Ritsurin Garden and eat sanuki udon together.","Please tell me what you want to do in Japan.","I'm looking forward to seeing you soon."]},
{"id":"p-n3","kind":"文章","title":"プラスチックごみ","tip":"1文ずつ合格したら、最後に通して読む。","s":[
"Plastic is very useful in our daily lives.","However, a lot of plastic waste goes into the sea every year.","Some sea animals eat it by mistake and die.","To solve this problem, we should use less plastic.","For example, we can bring our own bags when we go shopping.","Small actions can make a big difference."]},
{"id":"p-n4","kind":"文章","title":"野球とチームワーク","tip":"1文ずつ合格したら、最後に通して読む。","s":[
"I have been a member of the baseball team for three years.","Our team was not strong when I joined it.","We practiced hard every day, even on cold winter mornings.","I always tried to cheer up my teammates.","Last summer, we won our first game in the tournament.","I learned that teamwork is the key to success."]},
]
out.append("/* 音読の新しいセット（12/20〜）：文の4セットは「文」の最後、文章の4セットは「文章」の最後に入る */")
out.append("ONDOKU.push(%s);"%",\n".join(json.dumps(o,ensure_ascii=False) for o in OND))
print("\n".join(out))
