# NovaWorks 다운로드 사이트 (#O1209-005·#O1209-006, 2026-12-09)
- 주소(예정): https://inhyeuk.github.io/novaworks/  — GitHub Pages(공개 저장소 inhyeuk/novaworks, 무료)
- 목적(사장님 12-09): 레디포트·미라고·워키·WordPeek 와 앞으로 만들 **모든 앱**(PC·휴대폰)을 내려받는 한곳. 링크는 이미지형(대표 포스터 + 플랫폼 아이콘 버튼)으로 누르고 싶게.
- 새 앱 추가: `apps.json` 에 한 칸 + `img/<id>-cover.jpg`(1140x600 포스터) + `img/<id>-icon.png`(128) → `python build.py` → index.html 다시 생성. index.html 을 손으로 고치지 말 것.
- 내려받기 주소는 GitHub Releases `latest/download/…` 고정 주소 — 새 버전을 올려도 사이트는 안 고쳐도 됨.
- WordPeek 스토어 주소가 나오면 apps.json 의 wp-chrome·wp-edge 버튼에 url 넣고 soon 지우기.
- 공개(첫 게시·저장소 만들기)는 사장님 승인권 T2612096088af — 실행은 [공통표준].
- 언어(12-10 사장님): apps.json 각 앱 `langs`(화면 언어 코드)·`lang_note` → 맨 위 '언어 Language' 고르기로 그 언어로 쓸 수 있는 앱만 보임(PC·휴대폰 고르기와 함께 적용, 고른 언어는 브라우저에 기억). 새 언어 이름은 build.py LANG_NAME.
- 번역(12-10 사장님 '언어를 고르면 그 언어로 설명'): 페이지 글자 build.py PAGE(ko·en·fr), 앱 글자 apps.json `i18n`. 처음 언어 = 전에 고른 것 → 브라우저 언어 → 한국어. 포스터 그림(img/*-cover.jpg) 속 글자는 한국어 그대로.
- 언어별 포스터(12-10): `python covers/make_lang_covers.py` → img/<앱>-cover-<언어>.jpg(글자는 그 파일 TEXT, 화면 사진 covers/<앱>-<언어>-shot.png = 실제 앱 화면). apps.json i18n.<언어>.cover 에 경로. 워키 en·fr 완료(화면 = 그 언어로 띄운 실제 앱 화면, 같은 장면·같은 자르기, 보드 내용은 walkie tools/promo/gen_promo_board.py 를 프랑스어로 바꿔 만든 것).
