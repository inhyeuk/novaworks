"""NovaWorks 내려받기 사이트 만들기: apps.json → index.html.
새 앱 추가: apps.json 에 한 칸 + img/<id>-cover.jpg(1140x600) + img/<id>-icon.png(128) → python build.py
"""
import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
E = html.escape

# 단순화한 플랫폼 아이콘(흰색 한 색)
ICON = {
    "windows": '<svg viewBox="0 0 24 24"><path d="M3 5.5 10.5 4.4v7.1H3zM11.5 4.3 21 3v8.5h-9.5zM3 12.5h7.5v7.1L3 18.5zM11.5 12.5H21V21l-9.5-1.3z"/></svg>',
    "android": '<svg viewBox="0 0 24 24"><path d="M6 9h12v8a1 1 0 0 1-1 1h-1v3a1.3 1.3 0 0 1-2.6 0v-3h-2.8v3a1.3 1.3 0 0 1-2.6 0v-3H7a1 1 0 0 1-1-1zM3.7 9.2a1.3 1.3 0 0 1 2.6 0v5.6a1.3 1.3 0 0 1-2.6 0zm14 0a1.3 1.3 0 0 1 2.6 0v5.6a1.3 1.3 0 0 1-2.6 0zM6.2 8a6 6 0 0 1 3-4.6L8.2 1.8l.6-.4 1.1 1.7a6.2 6.2 0 0 1 4.2 0l1.1-1.7.6.4-1 1.6A6 6 0 0 1 17.8 8zM9.5 5.4a.7.7 0 1 0 0 1.4.7.7 0 0 0 0-1.4zm5 0a.7.7 0 1 0 0 1.4.7.7 0 0 0 0-1.4z"/></svg>',
    "play": '<svg viewBox="0 0 24 24"><path d="M4 2.6 13.6 12 4 21.4a1.4 1.4 0 0 1-.6-1.2V3.8c0-.5.2-.9.6-1.2zm10.6 8.4 2.6-2.6 3.2 1.8c1 .6 1 1.9 0 2.4l-3.2 1.9-2.6-2.6zM5.3 2l10.4 6-2.1 2.1zm8.3 11.9 2.1 2.1L5.3 22z"/></svg>',
    "chrome": '<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="3.6"/><path d="M12 2a10 10 0 0 1 8.7 5H12a5 5 0 0 0-4.8 3.6L4.3 5.6A10 10 0 0 1 12 2zM3.5 7.1l4.4 7.4a5 5 0 0 0 5.2 2.4l-2.9 5A10 10 0 0 1 3.5 7.1zM21.4 8.6A10 10 0 0 1 12.3 22l4.4-7.5A5 5 0 0 0 16.4 8.6z"/></svg>',
    "edge": '<svg viewBox="0 0 24 24"><path d="M21.5 13.5c0-5.4-4.1-9.6-9.6-9.6C6.4 3.9 2.6 8 2.5 12.3c1.3-3 4.4-4.7 7.7-4.7 4 0 6.9 2.5 6.9 5.6 0 1.3-.9 2-2.1 2-1.6 0-1.4-.9-1.4-1.7 0-1.9-1.8-3.6-4.3-3.6-3 0-5.6 2.4-5.6 5.6C3.7 20 7.6 22 11.2 22c-1.9-.9-3.3-2.7-3.3-4.8 0-1.6 1.1-3 2.7-3.1-.2.3-.3.8-.3 1.2 0 2.9 3.2 4.8 6.4 4.8 2.5 0 4.8-2.6 4.8-6.6z"/></svg>',
    "web": '<svg viewBox="0 0 24 24"><path d="M12 2a10 10 0 1 0 0 20 10 10 0 0 0 0-20zm6.9 6h-3a15 15 0 0 0-1.3-4 8 8 0 0 1 4.3 4zM12 4c.8 1.2 1.5 2.6 1.9 4h-3.8c.4-1.4 1.1-2.8 1.9-4zM4.3 14a8 8 0 0 1 0-4h3.4a16 16 0 0 0 0 4zm.8 2h3a15 15 0 0 0 1.3 4 8 8 0 0 1-4.3-4zm3-8h-3a8 8 0 0 1 4.3-4 15 15 0 0 0-1.3 4zM12 20c-.8-1.2-1.5-2.6-1.9-4h3.8c-.4 1.4-1.1 2.8-1.9 4zm2.3-6H9.7a14 14 0 0 1 0-4h4.6a14 14 0 0 1 0 4zm.3 6a15 15 0 0 0 1.3-4h3a8 8 0 0 1-4.3 4zm1.7-6a16 16 0 0 0 0-4h3.4a8 8 0 0 1 0 4z"/></svg>',
    "zip": '<svg viewBox="0 0 24 24"><path d="M12 3a1 1 0 0 1 1 1v9.6l3.3-3.3 1.4 1.4L12 17.4l-5.7-5.7 1.4-1.4L11 13.6V4a1 1 0 0 1 1-1zM4 19h16v2H4z"/></svg>',
    "appstore": '<svg viewBox="0 0 24 24"><path d="M16.4 12.6c0-2.6 2.1-3.8 2.2-3.9a4.7 4.7 0 0 0-3.7-2c-1.6-.2-3.1.9-3.9.9s-2-.9-3.4-.9a5 5 0 0 0-4.2 2.6c-1.8 3.1-.5 7.7 1.3 10.2.9 1.2 1.9 2.6 3.2 2.6s1.8-.8 3.3-.8 2 .8 3.3.8 2.2-1.3 3-2.5a10 10 0 0 0 1.4-2.8 4.3 4.3 0 0 1-2.5-4.2zM14 5.1A4.3 4.3 0 0 0 15 2a4.4 4.4 0 0 0-2.9 1.5 4 4 0 0 0-1 3 3.6 3.6 0 0 0 2.9-1.4z"/></svg>',
}
ICON["mac"] = ICON["appstore"]
ICON["msstore"] = '<svg viewBox="0 0 24 24"><path d="M8 6V5a4 4 0 0 1 8 0v1h4a1 1 0 0 1 1 1v13a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V7a1 1 0 0 1 1-1zm2 0h4V5a2 2 0 0 0-4 0zM7.5 10v3.5H11V10zm4.5 0v3.5h3.5V10zm-4.5 4.5V18H11v-3.5zm4.5 0V18h3.5v-3.5z" fill-rule="evenodd"/></svg>'
DEVICE = {"msstore": "pc", "windows": "pc", "zip": "pc", "chrome": "pc", "edge": "pc", "mac": "pc",
          "android": "android", "play": "android", "appstore": "ios", "web": "any"}
FILTERS = [("all", "전체"), ("pc", "PC"), ("mobile", "휴대폰"), ("browser", "브라우저 확장")]
# 페이지 글자(언어별). 앱 글자는 apps.json 각 앱 "i18n": {"en": {...}} — 없으면 한국어 그대로.
PAGE = {
 "ko": {"title": "NovaWorks — 프로그램 내려받기", "h1a": "생활을 조금 더 편하게,", "h1b": "우리가 만든 앱을 한곳에서",
        "lead": "PC용·휴대폰용 모두 여기서 무료로 받으세요. 새 앱이 나오면 이 페이지에 가장 먼저 올라와요.",
        "f_all": "전체", "f_pc": "PC", "f_mobile": "휴대폰", "f_browser": "브라우저 확장",
        "mine": "지금 쓰시는 기기({dev})에 맞는 버튼에 노란 테두리를 표시했어요.", "d_pc": "PC", "d_android": "안드로이드 휴대폰", "d_ios": "아이폰",
        "minetag": "내 기기", "play": "지금 받기 →", "uselang": "🌐 사용 언어", "shot": "화면", "get": "받기",
        "empty": "이 언어로 쓸 수 있는 앱은 아직 없어요. 다른 언어를 골라 보세요.",
        "next_b": "다음 앱을 만들고 있어요", "next_t": "새 앱이 나오면 여기에 바로 추가돼요.<br>이 페이지를 즐겨찾기 해 두세요.",
        "howto_s": "휴대폰에 APK 설치가 처음이세요?",
        "howto_1": "① 'Android APK' 버튼을 눌러 내려받기 → ② 알림창에서 파일 열기 → ③ '이 출처 허용'을 한 번 켜고 설치. Google Play 앱(레디포트)은 Play 스토어에서 바로 설치돼요.",
        "howto_2": "PC용(Windows)은 내려받은 설치 파일을 두 번 누르면 돼요. 'Windows의 PC 보호' 창이 뜨면 '추가 정보 → 실행'을 누르세요.",
        "vids": "▶ 영상으로 보기", "vl_ko": "", "vl_en": "영어", "vyt": "YouTube에서 보기 ↗", "vclose": "닫기",
        "vnote": "NovaWorks 가 직접 만든 홍보 영상이에요. 해설 목소리와 일부 장면에는 AI 도구를 썼어요.",
        "footer": "© 2026 NovaWorks Studio. 모든 권리 보유. 무단 복제·재배포·상업적 이용 금지. · <a href=\"terms.html?lang=ko\">이용 약관</a> · 문의는 각 앱 안의 '의견 보내기'를 이용해 주세요."},
 "en": {"title": "NovaWorks — Downloads", "h1a": "Everyday life, a little easier.", "h1b": "All our apps in one place",
        "lead": "Get our apps for PC and phone here, free. New apps show up on this page first.",
        "f_all": "All", "f_pc": "PC", "f_mobile": "Phone", "f_browser": "Browser extension",
        "mine": "Buttons for your device ({dev}) have a yellow outline.", "d_pc": "PC", "d_android": "Android phone", "d_ios": "iPhone",
        "minetag": "My device", "play": "Get it now →", "uselang": "🌐 Languages", "shot": "screen", "get": "Get",
        "empty": "No apps in this language yet. Try another language.",
        "next_b": "More apps are on the way", "next_t": "New apps will appear here right away.<br>Bookmark this page.",
        "howto_s": "First time installing an APK on your phone?",
        "howto_1": "① Tap 'Android APK' to download → ② open the file from the notification → ③ turn on 'Allow from this source' once, then install.",
        "howto_2": "For PC (Windows), double-click the downloaded installer. If 'Windows protected your PC' appears, click 'More info → Run anyway'.",
        "vids": "▶ Watch videos", "vl_ko": "Korean", "vl_en": "", "vyt": "Watch on YouTube ↗", "vclose": "Close",
        "vnote": "Promo videos made by NovaWorks. AI tools were used for the narration and some scenes.",
        "footer": "© 2026 NovaWorks Studio. All rights reserved. Copying, redistribution and unauthorized commercial use are prohibited. · <a href=\"terms.html?lang=en\">Terms of Use</a> · For questions, use 'Send feedback' inside each app."},
 "fr": {"title": "NovaWorks — Téléchargements", "h1a": "Un quotidien un peu plus simple,", "h1b": "toutes nos applis au même endroit",
        "lead": "Téléchargez gratuitement nos applis pour PC et mobile. Les nouvelles applis arrivent ici en premier.",
        "f_all": "Toutes", "f_pc": "PC", "f_mobile": "Mobile", "f_browser": "Extension de navigateur",
        "mine": "Les boutons adaptés à votre appareil ({dev}) sont entourés en jaune.", "d_pc": "PC", "d_android": "téléphone Android", "d_ios": "iPhone",
        "minetag": "Mon appareil", "play": "Télécharger →", "uselang": "🌐 Langues", "shot": "écran", "get": "Télécharger",
        "empty": "Aucune appli dans cette langue pour le moment. Choisissez une autre langue.",
        "next_b": "D'autres applis arrivent", "next_t": "Les nouvelles applis apparaîtront ici.<br>Ajoutez cette page à vos favoris.",
        "howto_s": "Première installation d'un APK sur votre téléphone ?",
        "howto_1": "① Touchez 'Android APK' pour télécharger → ② ouvrez le fichier depuis la notification → ③ activez une fois 'Autoriser cette source', puis installez.",
        "howto_2": "Sur PC (Windows), double-cliquez sur le programme d'installation. Si « Windows a protégé votre ordinateur » s'affiche, cliquez sur « Informations complémentaires → Exécuter quand même ».",
        "vids": "▶ Vidéos", "vl_ko": "Coréen", "vl_en": "Anglais", "vyt": "Voir sur YouTube ↗", "vclose": "Fermer",
        "vnote": "Vidéos promotionnelles réalisées par NovaWorks. Des outils d'IA ont servi pour la voix et certaines scènes.",
        "footer": "© 2026 NovaWorks Studio. Tous droits réservés. Copie, redistribution et usage commercial non autorisé interdits. · <a href=\"terms.html?lang=fr\">Conditions d'utilisation</a> · Pour toute question, utilisez « Envoyer un avis » dans chaque appli."},
}
# 언어 이름은 그 나라 말로(고르는 사람이 알아보게). 새 언어는 여기 한 줄 + apps.json langs 에 코드.
LANG_NAME = {"ko": "한국어", "en": "English", "ja": "日本語", "zh": "中文", "vi": "Tiếng Việt", "th": "ไทย",
             "es": "Español", "fr": "Français", "de": "Deutsch", "id": "Bahasa Indonesia"}


def button(b, key=""):
    kind = b["kind"]
    attrs = f' data-dev="{DEVICE.get(kind, "any")}"'
    if b.get("id"):
        attrs += f' id="{E(b["id"])}"'
    inner = (f'<span class="bi">{ICON.get(kind, ICON["zip"])}</span>'
             f'<span class="bt"><small data-k="{key}.top">{E(b.get("top", ""))}</small><b data-k="{key}.label">{E(b["label"])}</b></span>')
    if b.get("soon") or not b.get("url"):
        return f'<span class="dl soon k-{kind}"{attrs}>{inner}</span>'
    url = b["url"]
    ext = ' target="_blank" rel="noopener"' if url.startswith("http") and not url.endswith((".exe", ".apk", ".zip")) else ""
    return f'<a class="dl k-{kind}" href="{E(url)}"{ext}{attrs}>{inner}</a>'


def shown_in(a):
    """그 언어 목록에 보일 언어: 앱 화면 언어(langs) + 사이트 소개가 있는 언어(i18n)."""
    codes = a.get("langs", ["ko"])
    return codes + [k for k in (a.get("i18n") or {}) if k not in codes]


def vid_data(v, tr=None):
    """영상 한 칸(언어별로 바뀌는 값만). tr = i18n 의 그 언어 덮어쓰기."""
    o = {**v, **(tr or {})}
    return {"t": o["title"], "yt": o.get("yt", ""), "src": o.get("src", ""), "p": o["poster"], "d": o.get("dur", ""),
            "r": o.get("ratio", "v"), "l": o.get("lang", "ko")}


def videos(a):
    """카드 '영상으로 보기' 칸 — 누르면 페이지 위 창에서 재생(유튜브는 유튜브 embed, 나머지는 이 사이트의 mp4)."""
    vs = a.get("videos") or []
    if not vs:
        return '<div class="vids none"></div>'   # 빈 칸도 둠 — 같은 행 카드의 칸 줄맞춤(subgrid 8줄)
    tiles = []
    for n, v in enumerate(vs):
        d = vid_data(v)
        tiles.append(f'<button class="vt" type="button" data-k="{a["id"]}.v{n}" data-yt="{E(d["yt"])}" data-src="{E(d["src"])}" data-r="{d["r"]}" data-l="{d["l"]}">'
                     f'<span class="vimg"><img src="{E(d["p"])}" alt="" loading="lazy"><i class="vp"></i>'
                     f'<em class="vd"{"" if d["d"] else " hidden"}>{E(d["d"])}</em><em class="vl" hidden></em></span>'
                     f'<span class="vtt">{E(d["t"])}</span></button>')
    return f'<div class="vids"><b data-t="vids">▶ 영상으로 보기</b><div class="vg">{"".join(tiles)}</div></div>'


def card(a):
    i = a["id"]
    main = next((b for b in a["buttons"] if b.get("url") and not b.get("soon")), None)
    cover = f'<img src="img/{i}-cover.jpg" alt="{E(a["name"])}" data-k="{i}.cover" loading="lazy">'
    cover = (f'<a class="cover" href="{E(main["url"])}" aria-label="{E(a["name"])}">{cover}'
             f'<span class="play" data-t="play">지금 받기 →</span></a>') if main else f'<div class="cover">{cover}</div>'
    badges = "".join(f'<span class="tag">{E(t)}</span>' for t in a.get("badges", []))
    links = " · ".join(f'<a href="{E(l["url"])}" data-k="{i}.l{n}">{E(l["label"])}</a>' for n, l in enumerate(a.get("links", [])))
    codes = a.get("langs", ["ko"])
    langs = "".join(f'<span>{E(LANG_NAME.get(k, k))}</span>' for k in codes)
    note = f'<small data-k="{i}.lang_note"{"" if a.get("lang_note") else " hidden"}>{E(a.get("lang_note", ""))}</small>'
    btns = "".join(button(b, f"{i}.b{n}") for n, b in enumerate(a["buttons"]))
    return f'''<article class="app" id="{i}" data-plat="{" ".join(a["platforms"])}" data-lang="{" ".join(shown_in(a))}" style="--c:{a.get("color", "#334155")}">
 {cover}
 <div class="body">
  <div class="head"><img class="ic" src="img/{i}-icon.png" alt=""><div><h2 data-k="{i}.name">{E(a["name"])}</h2><div class="tags" data-k="{i}.badges">{badges}</div></div></div>
  <p class="tl" data-k="{i}.tagline">{E(a["tagline"])}</p>
  <p class="desc" data-k="{i}.desc">{E(a["desc"])}</p>
  {videos(a)}
  <p class="langs"><b data-t="uselang">🌐 사용 언어</b>{langs}{note}</p>
  <div class="btns">{btns}</div>
  <p class="links">{links}</p>
 </div>
</article>'''


def app_texts(a, lang):
    """앱 글자 사전(평평한 key→글). 번역이 없으면 한국어."""
    tr = (a.get("i18n") or {}).get(lang, {}) if lang != "ko" else {}
    i, out = a["id"], {}
    for f in ("name", "tagline", "desc", "lang_note"):
        if a.get(f) or tr.get(f):
            out[f"{i}.{f}"] = tr.get(f, a.get(f, ""))
    out.setdefault(f"{i}.lang_note", "")
    out[f"{i}.badges"] = tr.get("badges", a.get("badges", []))
    out[f"{i}.cover"] = tr.get("cover", f"img/{i}-cover.jpg")   # 언어별 포스터(covers/make_lang_covers.py)
    tb = tr.get("buttons", [])
    for n, b in enumerate(a["buttons"]):
        t = tb[n] if n < len(tb) else {}
        out[f"{i}.b{n}.top"] = t.get("top", b.get("top", ""))
        out[f"{i}.b{n}.label"] = t.get("label", b["label"])
    tv = tr.get("videos", [])
    for n, v in enumerate(a.get("videos") or []):
        o = (v.get("i18n") or {}).get(lang, {}) if lang != "ko" else {}
        out[f"{i}.v{n}"] = vid_data(v, {**o, **(tv[n] if n < len(tv) else {})})
    tl = tr.get("links", [])
    for n, l in enumerate(a.get("links", [])):
        out[f"{i}.l{n}"] = tl[n] if n < len(tl) else l["label"]
    return out


# NovaWorks 전용 바탕 무늬 — 원본 E:\Projects\Design\specs\novaworks\pattern.svg ([디자인] 브랜드 자산, 12-20). 바꿀 땐 원본을 고치고 여기 다시 붙임.
PATTERN = ('<svg xmlns="http://www.w3.org/2000/svg" width="160" height="160" viewBox="0 0 160 160"><g fill="none" stroke-width="1.5"><rect x="18" y="20" width="22" height="22" rx="7" stroke="#a78bfa" stroke-opacity=".12"/><rect x="104" y="98" width="16" height="16" rx="5" stroke="#38bdf8" stroke-opacity=".11" transform="rotate(12 112 106)"/></g><g fill="#c4b5fd" fill-opacity=".10"><path d="M118 22q2 12 12 14q-10 2-12 14q-2-12-12-14q10-2 12-14z"/></g><g fill="#7dd3fc" fill-opacity=".09"><path d="M42 104q1.4 8 8 9.4q-6.6 1.4-8 9.4q-1.4-8-8-9.4q6.6-1.4 8-9.4z"/></g><g fill="#e8ecf6" fill-opacity=".08"><circle cx="78" cy="58" r="1.6"/><circle cx="146" cy="142" r="1.2"/><circle cx="8" cy="148" r="1.2"/><circle cx="76" cy="136" r="1"/></g></svg>')
PATTERN_URI = "data:image/svg+xml," + __import__("urllib.parse").parse.quote(PATTERN, safe=" =:/,.-")

CSS = """
*{box-sizing:border-box}
body{word-break:keep-all;overflow-wrap:anywhere;margin:0;font:16px/1.6 "Pretendard","Malgun Gothic",system-ui,sans-serif;background:#1f2944 url("@PATTERN@") repeat 0 0/160px;color:#e8ecf6}
a{color:inherit}
.hero{position:relative;overflow:hidden;padding:64px 20px 56px;text-align:center;
 background:radial-gradient(1200px 500px at 15% -10%,#6d28d9 0,transparent 60%),radial-gradient(900px 500px at 100% 0,#0ea5e9 0,transparent 55%),transparent}
.hero .logo{display:inline-flex;align-items:center;gap:10px;font-weight:800;font-size:20px;letter-spacing:.5px;opacity:.95}
.hero .logo i{width:34px;height:34px;border-radius:10px;background:linear-gradient(135deg,#a78bfa,#38bdf8);display:inline-block;box-shadow:0 6px 20px #38bdf866}
.hero h1{margin:18px 0 8px;font-size:clamp(28px,5vw,46px);line-height:1.25;font-weight:800}
.hero h1 em{font-style:normal;background:linear-gradient(90deg,#cdbfff,#9ae0fd);-webkit-background-clip:text;background-clip:text;color:transparent}
.hero p{margin:0 auto;max-width:620px;color:#c3cbe0}
.chips{margin-top:22px;display:flex;gap:8px;justify-content:center;flex-wrap:wrap}
.chips button{font:inherit;font-size:14px;border:1px solid #ffffff33;background:#ffffff12;color:#fff;padding:7px 16px;border-radius:999px;cursor:pointer}
.chips button.on{background:#fff;color:#0b1020;font-weight:700}
.mine{margin-top:16px;font-size:13px;color:#b9c5de}
main{max-width:1180px;margin:0 auto;padding:32px 16px 48px;display:grid;grid-template-columns:repeat(auto-fill,minmax(min(340px,100%),1fr));gap:32px}
.app{min-width:0;background:#121a2f;border:1px solid #ffffff1f;box-shadow:0 12px 32px -16px #000c;border-radius:20px;overflow:hidden;display:flex;flex-direction:column;transition:transform .2s,box-shadow .2s}
.app:hover{transform:translateY(-4px);box-shadow:0 18px 40px -12px var(--c)}
.app.hide{display:none}
.cover{position:relative;display:block;aspect-ratio:1140/600;overflow:hidden;background:var(--c)}
.cover img{width:100%;height:100%;object-fit:cover;display:block;transition:transform .5s}
.app:hover .cover img{transform:scale(1.05)}
.cover .play{position:absolute;right:14px;bottom:14px;background:#000a;backdrop-filter:blur(6px);color:#fff;font-weight:700;font-size:14px;padding:7px 14px;border-radius:999px;opacity:0;transform:translateY(6px);transition:.25s;text-decoration:none}
.app:hover .cover .play,.cover:focus .play{opacity:1;transform:none}
.body{padding:24px 24px 24px;display:flex;flex-direction:column;flex:1}
.head{display:flex;gap:12px;align-items:center}
.ic{width:52px;height:52px;border-radius:14px;flex:none;box-shadow:0 4px 14px #0006;background:#fff}
.head h2{margin:0;font-size:20px;line-height:1.3}
.tags{display:flex;gap:5px;flex-wrap:wrap;margin-top:3px}
.tag{font-size:11.5px;padding:1px 8px;border-radius:6px;background:#ffffff14;color:#cbd5e1}
.tl{margin:24px 0 0;font-weight:700;font-size:17px;color:#fff}
.desc{margin:16px 0 0;color:#a9b4cc;font-size:14.5px;flex:1}
.btns{display:flex;flex-wrap:wrap;gap:8px;margin-top:24px}
.dl{display:inline-flex;align-items:center;gap:9px;padding:8px 14px 8px 11px;border-radius:12px;text-decoration:none;color:#fff;
 background:#000;border:1px solid #ffffff40;min-width:150px;transition:transform .15s,background .15s,box-shadow .15s}
.dl:hover{transform:translateY(-2px);box-shadow:0 8px 18px -6px var(--c);border-color:#fff}
.dl .bi svg{width:24px;height:24px;fill:#fff;display:block}
.dl .bt{display:flex;flex-direction:column;line-height:1.15}
.dl small{font-size:11px;opacity:.8}.dl b{font-size:15.5px;white-space:nowrap}
.k-windows{background:linear-gradient(135deg,#0067c0,#0a84ff)}
.k-msstore{background:linear-gradient(135deg,#1b1b1b,#3a3a3a)}
.k-android{background:linear-gradient(135deg,#167c3a,#3ddc84)}.k-android .bt,.k-android svg{color:#fff}
.k-play{background:#000}.k-play svg{fill:url(#g)}
.k-web{background:#ffffff10}
.k-zip{background:#ffffff10}
.dl.soon{opacity:.55;cursor:default;border-style:dashed}.dl.soon:hover{transform:none;box-shadow:none}
.dl.pick{outline:3px solid #facc15;outline-offset:2px}
.dl.pick::after{content:var(--mine,"내 기기");font-size:10.5px;font-weight:700;background:#facc15;color:#111;border-radius:5px;padding:0 5px;margin-left:4px;white-space:nowrap}
.links{margin:24px 0 0;font-size:13px;color:#9aa7c4}
.langs{margin:24px 0 0;display:flex;flex-wrap:wrap;gap:8px 6px;align-items:center;font-size:13px;color:#8d9abb}
.langs b{color:#cbd5e1;font-weight:700;margin-right:4px}
.langs span{padding:1px 9px;border-radius:999px;background:color-mix(in srgb,var(--c) 45%,#0000);border:1px solid #ffffff1f;color:#f1f5f9;font-weight:600}
.langs small{flex-basis:100%;font-size:12.5px}
.langbar{margin-top:14px;display:flex;gap:8px;justify-content:center;align-items:center;flex-wrap:wrap}
.langbar label{font-size:14px;color:#c3cbe0;font-weight:700}
.langbar select{font:inherit;font-size:14px;padding:7px 34px 7px 14px;border-radius:999px;border:1px solid #ffffff40;background:#ffffff14 url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'%3E%3Cpath fill='white' d='M7 10l5 5 5-5z'/%3E%3C/svg%3E") no-repeat right 10px center/18px;color:#fff;appearance:none;cursor:pointer}
.langbar select option{color:#111}
.empty{grid-column:1/-1;text-align:center;color:#c3cbe0;padding:40px 10px;display:none}
.empty.show{display:block}
.next{border:2px dashed #ffffff40;background:#1a2340cc;align-items:center;justify-content:center;text-align:center;padding:30px;min-height:260px;color:#b9c5de}
.next b{display:block;font-size:19px;color:#e2e8f0;margin:8px 0 4px}.next .plus{font-size:42px;line-height:1;color:#a78bfa}
.howto{max-width:1180px;margin:0 auto 16px;padding:0 16px;color:#8d9abb;font-size:13.5px}
.howto details{background:#121a2f;border:1px solid #ffffff14;border-radius:14px;padding:12px 16px}
.howto summary{cursor:pointer;color:#cbd5e1;font-weight:700}
footer{text-align:center;color:#b9c5de;font-size:13px;padding:24px 16px 40px}
.vids{margin:24px 0 0}
.vids>b{display:block;font-size:13px;color:#cbd5e1;margin:0 0 8px}
.vg{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:9px}
.vt{all:unset;box-sizing:border-box;cursor:pointer;display:flex;flex-direction:column;gap:5px;min-width:0}
.vimg{position:relative;display:block;aspect-ratio:9/16;border-radius:12px;overflow:hidden;background:#0008;border:1px solid #ffffff1f}
.vimg img{width:100%;height:100%;object-fit:cover;display:block;transition:transform .4s}
.vt:hover .vimg img{transform:scale(1.06)}
.vt:hover .vimg{border-color:#fff8;box-shadow:0 8px 20px -8px var(--c)}
.vt:focus-visible .vimg{outline:3px solid #facc15;outline-offset:2px}
.vp{position:absolute;left:6px;bottom:6px;width:32px;height:32px;border-radius:50%;background:#000a;border:1.5px solid #ffffffb0;backdrop-filter:blur(4px);transition:transform .2s}
.vp::after{content:"";position:absolute;left:11.5px;top:8.5px;border-left:11px solid #fff;border-top:6.5px solid transparent;border-bottom:6.5px solid transparent}
.vt:hover .vp{transform:scale(1.12)}
.vd,.vl{position:absolute;font-style:normal;font-weight:700;font-size:11px;line-height:1.55;padding:0 6px;border-radius:6px}
.vd{right:6px;bottom:11px;background:#000c;color:#fff}
.vl{left:6px;top:6px;background:#facc15;color:#111}
.vtt{font-size:12.5px;line-height:1.35;min-height:2.7em;color:#cbd5e1;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
#vbox{border:0;padding:0;background:transparent;max-width:none;max-height:none;overflow:visible;color:#fff}
#vbox::backdrop{background:#000d;backdrop-filter:blur(5px)}
.vwrap{background:#000;border-radius:16px;overflow:hidden;box-shadow:0 24px 70px #000;margin:0 auto}
#vbox.v .vwrap{height:min(80vh,860px);aspect-ratio:9/16;max-width:94vw}
#vbox.h .vwrap{width:min(94vw,1100px);aspect-ratio:16/9;max-height:80vh}
.vwrap iframe,.vwrap video{width:100%;height:100%;border:0;display:block;background:#000}
.vcap{margin:12px auto 0;max-width:min(94vw,640px);text-align:center;font-size:15px;font-weight:700}
.vcap small{display:block;margin-top:3px;font-weight:400;font-size:12.5px;color:#94a3b8}
.vcap a{color:#93c5fd;font-weight:600;font-size:13px}
.vx{position:fixed;top:14px;right:16px;width:46px;height:46px;border-radius:50%;border:1px solid #ffffff70;background:#000a;color:#fff;font-size:26px;line-height:1;cursor:pointer;z-index:2}
.vx:hover{background:#fff;color:#000}
@media(max-width:420px){main{grid-template-columns:minmax(0,1fr)}.dl{min-width:0;flex:1 1 140px}}
/* 카드 칸 줄맞춤(디자인 12-20): 같은 행 카드끼리 표지·이름·소개·설명·영상·사용 언어·버튼·약관이 같은 높이에서 시작 */
.vids.none,.links:empty{margin:0}
/* 칸 간격(디자인 12-20 2차): 8px 리듬 — 칸과 칸 사이 24, 짝(소개→설명) 16, 칸 제목→내용 8, 카드 사이 32 */
.btns{align-content:flex-start;row-gap:16px}.langs{align-content:flex-start}
.dl{position:relative;flex:1 1 auto}
.dl.pick::after{position:absolute;top:-9px;right:8px;margin:0;line-height:1.5;box-shadow:0 2px 6px #0008}
@supports (grid-template-rows:subgrid){
 main{row-gap:0}
 .app{display:grid;grid-row:span 8;grid-template-rows:subgrid;row-gap:0;margin-bottom:32px}
 .app.hide{display:none}
 .app{min-width:0}
 .app.next{display:flex;grid-row:span 8}
 .body{display:contents}
 .body>*{align-self:start;margin-left:24px;margin-right:24px}
 .body>.head{margin-top:24px}
 .body>.links{margin-bottom:24px}
 .body>.links:empty{margin-bottom:24px}
 .desc{flex:none}
}
"""

JS = """
const ua=navigator.userAgent;const dev=/Android/i.test(ua)?'android':/iPhone|iPad/i.test(ua)?'ios':'pc';
document.querySelectorAll('.dl[data-dev="'+dev+'"]:not(.soon)').forEach(e=>e.classList.add('pick'));
const D=JSON.parse(document.getElementById('i18n').textContent);
let plat='all';const sel=document.getElementById('lang');
const esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
function apply(){const L=sel.value,P=D.page[L],A=D.apps[L];let n=0;
 document.documentElement.lang=L;document.title=P.title;
 document.querySelectorAll('[data-t]').forEach(e=>{const v=P[e.dataset.t];if(v!=null)e.innerHTML=v;});
 document.getElementById('mine').textContent=P.mine.replace('{dev}',P['d_'+dev]);
 document.body.style.setProperty('--mine',JSON.stringify(P.minetag));
 document.querySelectorAll('[data-k]').forEach(e=>{const v=A[e.dataset.k];if(v==null)return;
  if(e.classList.contains('vt')){setVid(e,v,L,P);return;}
  if(e.tagName==='IMG'){if(e.getAttribute('src')!==v)e.src=v;}else if(Array.isArray(v))e.innerHTML=v.map(t=>'<span class="tag">'+esc(t)+'</span>').join('');else{e.textContent=v;if(e.tagName==='SMALL')e.hidden=!v;}});
 document.querySelectorAll('.app[data-plat]').forEach(a=>{const ok=(plat==='all'||a.dataset.plat.split(' ').includes(plat))&&a.dataset.lang.split(' ').includes(L);
  a.classList.toggle('hide',!ok);if(ok)n++;const h=a.querySelector('h2').textContent;const cv=a.querySelector('.cover');
  if(cv){cv.setAttribute('aria-label',h);cv.querySelector('img').alt=h+' '+P.shot;}});
 document.getElementById('empty').classList.toggle('show',n===0);
 try{localStorage.setItem('nw-lang',L)}catch(e){}}
function setVid(e,v,L,P){e.dataset.yt=v.yt;e.dataset.src=v.src;e.dataset.r=v.r;e.dataset.l=v.l;
 const im=e.querySelector('img');if(im.getAttribute('src')!==v.p)im.src=v.p;e.querySelector('.vtt').textContent=v.t;
 const d=e.querySelector('.vd');d.textContent=v.d;d.hidden=!v.d;const g=e.querySelector('.vl'),lt=v.l!==L?(P['vl_'+v.l]||''):'';g.textContent=lt;g.hidden=!lt;
 e.setAttribute('aria-label','▶ '+v.t+(v.d?' ('+v.d+')':''));}
const vb=document.getElementById('vbox'),vw=vb.querySelector('.vwrap'),vc=vb.querySelector('.vcap');
function closeVid(){vw.innerHTML='';if(vb.open)vb.close();}
document.querySelectorAll('.vt').forEach(t=>t.onclick=()=>{const P=D.page[sel.value]||D.page.ko,yt=t.dataset.yt,src=t.dataset.src;
 vb.className=t.dataset.r==='h'?'h':'v';
 vw.innerHTML=yt?'<iframe src="https://www.youtube-nocookie.com/embed/'+encodeURIComponent(yt)+'?autoplay=1&rel=0&playsinline=1" title="'+esc(t.querySelector('.vtt').textContent)+'" allow="autoplay; encrypted-media; picture-in-picture; fullscreen" allowfullscreen></iframe>'
  :'<video src="'+esc(src)+'" poster="'+esc(t.querySelector('img').getAttribute('src'))+'" controls autoplay playsinline preload="metadata"></video>';
 vc.innerHTML=esc(t.querySelector('.vtt').textContent)+(yt?' · <a href="https://youtu.be/'+encodeURIComponent(yt)+'" target="_blank" rel="noopener">'+esc(P.vyt)+'</a>':'')+'<small>'+esc(P.vnote)+'</small>';
 vb.querySelector('.vx').setAttribute('aria-label',P.vclose);
 if(vb.showModal)vb.showModal();else vb.setAttribute('open','');});
vb.querySelector('.vx').onclick=closeVid;vb.addEventListener('click',e=>{if(e.target===vb)closeVid();});vb.addEventListener('close',()=>{vw.innerHTML='';});
document.querySelectorAll('.chips button').forEach(b=>b.onclick=()=>{
 document.querySelectorAll('.chips button').forEach(x=>x.classList.toggle('on',x===b));plat=b.dataset.f;apply();});
sel.onchange=apply;
let pick=null;try{pick=localStorage.getItem('nw-lang')}catch(e){}
if(!pick||!D.page[pick]){const b=(navigator.languages||[navigator.language||'ko']).map(x=>x.slice(0,2).toLowerCase()).find(x=>D.page[x]);pick=b||'ko';}
sel.value=pick;apply();
"""


def build():
    apps = json.loads((ROOT / "apps.json").read_text(encoding="utf-8"))["apps"]
    chips = "".join(f'<button data-f="{k}" data-t="f_{k}"{" class=on" if k == "all" else ""}>{v}</button>' for k, v in FILTERS)
    cards = "\n".join(card(a) for a in apps)
    used = []
    for a in apps:
        for k in shown_in(a):
            if k not in used:
                used.append(k)
    cnt = {k: sum(1 for a in apps if k in shown_in(a)) for k in used}
    used = [k for k in used if k in PAGE]   # 페이지 글자가 준비된 언어만 고를 수 있음
    opts = "".join(f'<option value="{k}">{E(LANG_NAME.get(k, k))} ({cnt[k]})</option>' for k in used)
    data = {"page": {k: PAGE[k] for k in used},
            "apps": {k: {kk: vv for a in apps for kk, vv in app_texts(a, k).items()} for k in used}}
    i18n = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    page = f'''<!doctype html>
<html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<!-- NovaWorks — © 2026 NovaWorks Studio. All rights reserved. Copying, redistribution and unauthorized commercial use are prohibited. -->
<title>NovaWorks — 프로그램 내려받기</title>
<meta name="description" content="NovaWorks 가 만든 앱을 PC·휴대폰용 모두 한곳에서 무료로 내려받으세요.">
<meta property="og:title" content="NovaWorks — 프로그램 내려받기">
<meta property="og:description" content="레디포트·Mirago·워키·WordPeek·서울 부동산 인사이트 — PC·휴대폰용 앱을 한곳에서.">
<meta property="og:image" content="https://inhyeuk.github.io/novaworks/img/og-cover.jpg">
<style>{CSS.replace("@PATTERN@", PATTERN_URI)}</style></head><body>
<svg width="0" height="0" style="position:absolute"><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#00d7fe"/><stop offset=".5" stop-color="#ffce00"/><stop offset="1" stop-color="#ff3a44"/></linearGradient></svg>
<header class="hero">
 <div class="logo"><i></i>NovaWorks</div>
 <h1><span data-t="h1a">생활을 조금 더 편하게,</span><br><em data-t="h1b">우리가 만든 앱을 한곳에서</em></h1>
 <p data-t="lead">PC용·휴대폰용 모두 여기서 무료로 받으세요. 새 앱이 나오면 이 페이지에 가장 먼저 올라와요.</p>
 <div class="langbar"><label for="lang">🌐 Language</label><select id="lang">{opts}</select></div>
 <div class="chips">{chips}</div>
 <div class="mine" id="mine"></div>
</header>
<main>
{cards}
<p class="empty" id="empty" data-t="empty">이 언어로 쓸 수 있는 앱은 아직 없어요. 다른 언어를 골라 보세요.</p>
<article class="app next"><div><div class="plus">+</div><b data-t="next_b">다음 앱을 만들고 있어요</b><span data-t="next_t">새 앱이 나오면 여기에 바로 추가돼요.<br>이 페이지를 즐겨찾기 해 두세요.</span></div></article>
</main>
<section class="howto"><details><summary data-t="howto_s">휴대폰에 APK 설치가 처음이세요?</summary>
<p data-t="howto_1">① 'Android APK' 버튼을 눌러 내려받기 → ② 알림창에서 파일 열기 → ③ '이 출처 허용'을 한 번 켜고 설치. Google Play 앱(레디포트)은 Play 스토어에서 바로 설치돼요.</p>
<p data-t="howto_2">PC용(Windows)은 내려받은 설치 파일을 두 번 누르면 돼요. 'Windows의 PC 보호' 창이 뜨면 '추가 정보 → 실행'을 누르세요.</p></details></section>
<footer data-t="footer">© 2026 NovaWorks Studio. 모든 권리 보유. 무단 복제·재배포·상업적 이용 금지. · <a href="terms.html?lang=ko">이용 약관</a> · 문의는 각 앱 안의 '의견 보내기'를 이용해 주세요.</footer>
<dialog id="vbox" class="v"><button class="vx" type="button" aria-label="닫기">×</button><div class="vwrap"></div><p class="vcap"></p></dialog>
<script type="application/json" id="i18n">{i18n}</script>
<script>{JS}</script>
</body></html>
'''
    page = page.replace(' loading="lazy">', '>', 1) if ' data-k="' in page.split(' loading="lazy">',1)[0][-80:] else page
    (ROOT / "index.html").write_text(page, encoding="utf-8")
    print("index.html", len(page), "bytes,", len(apps), "apps")


if __name__ == "__main__":
    build()
