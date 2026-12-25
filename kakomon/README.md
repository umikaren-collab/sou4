# 過去問アプリ（香川県公立・R4〜R8）

Drive：「過去問アプリ」フォルダ（id 1udLK2ke0P6vsZ8qCaNFmYJXxFFHNalon）に `過去問アプリ.html` を置く。
問題冊子・解答の写真、本人の答案（解答用紙）の写真、分析ファイル `過去問_分析_YYYYMMDD_HHMM.txt` も同じフォルダに入る。
localStorage：`sou4-kakomon-2027`（このアプリの記録）／`nyushi-shared-v1` の `kakomon`（弱点の共有）

## 流れ
1. ユーザーが問題冊子と解答（正答・配点）の写真を Drive に入れる → **Claude が読んで** `exams/k2026.json` などを作る（問題文・正解・配点・単元・✍/💬・解説・類似問題）
2. 本人が「▶ 解く」で時間を計って、紙で解く（解答用紙に書く）
3. 答案の写真が届く → **Claude が採点**して `marks/k2026-sugaku.json` を作る
4. ビルドして Drive を入れ替える → 本人が「結果・直す」で✕を直す（✍ カキ丸／💬 ロジ先生 → 類似問題で確認）→ 翌日以降に「3回目の確認」
5. 毎晩、分析ファイルを読む。単元ごとの失点から、入試対策アプリの予定・弱点プラスを作る

## exams/k2026.json
```json
{"id":"k2026","papers":{"sugaku":{"min":50,"full":50,"tip":"（任意）注意書き",
  "listen":[{"label":"No.1","text":["英文1","英文2"],"times":2}], "listenRef":"問題1",
  "items":[
   {"id":"kk26m-1","dai":"問題1","no":"(1)","tan":"正負の数","q":"問題文（HTML可）","a":["正解","別解"],
    "m":"exact|ai|self","rule":"採点のきまり（ai）","hint":"答え方（数字 など）","sc":2,"k":"mem|think",
    "fig":true,"exp":"解説","v":[{"q":"類似問題1","a":["…"],"m":"…"},{"q":"類似問題2（3回目の確認で使う）","a":["…"]}]}]}}}
```
- id は **kk** で始める（kk＋年2桁＋教科1字＋番号：kk26k・kk26m・kk26e・kk26s・kk26r）。ほかのアプリと共有するので重複させない
- k：mem＝覚える（用語・漢字・語句）、think＝考え方（計算・読解・資料）
- fig：図・資料・本文が問題冊子にある（アプリは「問題冊子の○○を見よう」と出す）。類似問題は図なしで解けるものにする
- 配点の合計は full（50）に合わせる（build.py が点検）
- 教科キー：kokugo・sugaku・eigo・shakai・rika。年度の枠（R4〜R8）は build.py の YEARS

## marks/k2026-sugaku.json
```json
{"paper":"k2026-sugaku","date":"12/27","sec":2950,"comment":"ひとこと（HTML可）",
 "items":{"kk26m-1":{"read":"本人の答え","got":2}}}
```
- got < sc の問題が✕（部分点もそのまま入れる）。書いていない問題は read を空、got 0

## ビルドと置き場所
- `python3 tools/build.py` → `kakomon.html`（_style.css と data.js を中に入れた1ファイル。版はJSTの時刻）
- Drive：今の `過去問アプリ.html` を `旧_過去問アプリ_MMDD_HHMM.html` に改名 → 同じ名前で新しく作成（text/html、変換しない）
- テスト：見本データを /tmp にコピーして Playwright（/tmp/tk.py の形）。APIキーの先頭4文字の grep は 0

## 共有（入試対策アプリ・いつものドリル）
- このアプリは起動時と記録のたびに `nyushi-shared-v1`.kakomon = {updated, ver, items[✕の問題：id・subj・src・tan・k・q・a・m・rule・hint・exp・v・fig・read・status(✕/直した/定着)], units{教科:[単元ごとの得点]}, scores[]} を書く
- 入試対策アプリ（nyushi）は kakoItems()/kakoSync() で読み、✕を弱点（まだ✕・もう一度・総復習）に入れる。nyushi で〇にした問題は res.kako が付き、過去問アプリから「入試対策アプリで〇」と見える
- いつものドリル（sou3）はまだつないでいない。✍（mem）の問題を書き取りに入れるときに sou3 側で読む

## 紙（12/25 ユーザー）
- 問題：問題集をバラした問題用紙を本人がそのまま使う（印刷しない）。「解く」画面には「問題集のバラした R8 数学の問題用紙」など、どの紙かを書く
- 解答用紙：1回目は問題集の解答用紙。**2回目以降は印刷**が必要 → 写真から印刷用PDF（解答用紙_R8_数学.pdf など）を作って「過去問アプリ」フォルダに置き、画面と予定にリンクを書き、前の日に印刷のコマを入れる
