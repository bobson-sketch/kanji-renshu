# 漢字れんしゅう 3年

小学 3 年生向けの漢字クイズ（読み・書き・送りがな）。GitHub Pages で配信する単一ページの Web アプリ。

- 公開先: https://bobson-sketch.github.io/kanji-renshu/
- 記録は端末のブラウザ（localStorage）に保存する
- フォント（Klee One / Zen Maru Gothic、SIL Open Font License）は、ページで使う文字だけに絞った版を `fonts/` に同梱している。外部ドメインを読み込まないので、スクリーンタイムの「許可された Web サイトのみ」でもこのドメイン 1 つの許可で動く
- iPhone は Safari の「ホーム画面に追加」、Android は Chrome の「インストール」でアプリとして置ける。Android 用に、縁を切り取られても欠けないアイコン（maskable）を別に持つ
- `sw.js` はネットワーク優先のキャッシュ。つながるときは常に最新を取り、つながらないときだけ前回の内容で開く
- 問題や文言を変えたら、フォントの文字が足りなくなる。`python3 build-fonts.py` で `fonts/` を作り直すこと
