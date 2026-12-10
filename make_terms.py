"""NovaWorks 공통 이용 약관 페이지(terms.html, 한국어·English·Français) 만들기 — P-32(2026-12-10).
문구 원본은 공통 기능 cstd.ipguard.terms(). 바꿀 땐 여기 PREFACE·CONTACT 만 고치고 python make_terms.py.
"""
import html
import re
import sys
from pathlib import Path

sys.path.insert(0, r"E:\common_std")
from cstd import ipguard  # noqa: E402

ROOT = Path(__file__).resolve().parent
E = html.escape
LANGS = ["ko", "en", "fr"]
NAME = {"ko": "NovaWorks 앱", "en": "NovaWorks apps", "fr": "applications NovaWorks"}
WHAT = {"ko": "레디포트·Mirago·워키·WordPeek 등 이 사이트에서 내려받는 앱과 이 사이트",
        "en": "ReadyPort, Mirago, Walkie, WordPeek and other apps downloaded from this site, and this site",
        "fr": "ReadyPort, Mirago, Walkie, WordPeek et les autres applications téléchargées sur ce site, ainsi que ce site"}
CONTACT = {"ko": "각 앱 안의 '의견 보내기' 또는 스토어 등록 페이지의 개발자 연락처",
           "en": "'Send feedback' inside each app, or the developer contact on the store listing",
           "fr": "« Envoyer un avis » dans chaque application, ou le contact du développeur sur la page de la boutique"}
PREFACE = {"ko": "앱 안이나 스토어에 그 앱만의 약관·개인정보 처리방침이 있으면 그것이 먼저 적용되고, 아래 '저작권 및 복제 금지'는 모든 앱에 함께 적용됩니다.",
           "en": "If an app has its own terms or privacy policy in the app or on its store page, those apply first; the 'Copyright and no copying' section below applies to every app.",
           "fr": "Si une application possède ses propres conditions ou sa politique de confidentialité (dans l'application ou sur sa page de boutique), celles-ci s'appliquent en priorité ; la section « Droit d'auteur et interdiction de copie » ci-dessous s'applique à toutes les applications."}
FIX = {"en": [("# NovaWorks apps Terms of Use", "# NovaWorks Terms of Use"),
              ("of this app (NovaWorks apps)", "of these apps (NovaWorks apps)")],
       "fr": [("Conditions d'utilisation de applications NovaWorks", "Conditions d'utilisation des applications NovaWorks"),
              ("En utilisant applications NovaWorks", "En utilisant les applications NovaWorks"),
              (", fourni par NovaWorks Studio", ", fournies par NovaWorks Studio"),
              ("de cette application (applications NovaWorks)", "de ces applications (applications NovaWorks)")]}
NAV = {"ko": "한국어", "en": "English", "fr": "Français"}
BACK = {"ko": "← 내려받기 페이지로", "en": "← Back to downloads", "fr": "← Retour aux téléchargements"}


def md_to_html(md: str, lang: str) -> str:
    out, para = [], []
    lines = md.strip().splitlines()
    first_p_done = False

    def flush():
        nonlocal first_p_done
        if para:
            out.append(f"<p>{E(' '.join(para))}</p>")
            para.clear()
            if not first_p_done:
                out.append(f'<p class="note">{E(PREFACE[lang])}</p>')
                first_p_done = True
    in_ol = False
    for ln in lines:
        s = ln.strip()
        m = re.match(r"^(\d+)\.\s+(.*)$", s)
        if s.startswith("# "):
            flush(); out.append(f"<h1>{E(s[2:])}</h1>")
        elif s.startswith("## "):
            flush()
            if in_ol:
                out.append("</ol>"); in_ol = False
            out.append(f"<h2>{E(s[3:])}</h2>")
        elif m:
            flush()
            if not in_ol:
                out.append("<ol>"); in_ol = True
            out.append(f"<li>{E(m.group(2))}</li>")
        elif not s:
            flush()
            if in_ol:
                out.append("</ol>"); in_ol = False
        else:
            para.append(s)
    flush()
    if in_ol:
        out.append("</ol>")
    return "\n".join(out)


def build():
    secs = []
    for L in LANGS:
        md = ipguard.terms("novaworks", lang=L, name=NAME[L], contact=CONTACT[L], what=WHAT[L])
        for a, b in FIX.get(L, []):   # 공통 틀은 '앱 하나' 기준 문장 → 여러 앱에 맞게 다듬기
            md = md.replace(a, b)
        secs.append(f'<section lang="{L}">\n{md_to_html(md, L)}\n<p class="back"><a href="index.html">{E(BACK[L])}</a></p>\n</section>')
    nav = " · ".join(f'<a href="?lang={L}" data-l="{L}">{NAV[L]}</a>' for L in LANGS)
    head_notice = ipguard.notice("html", "en", app="NovaWorks")
    page = f'''<!doctype html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
{head_notice}
<title>NovaWorks 이용 약관 · Terms of Use · Conditions d'utilisation</title>
<style>body{{font:15px/1.7 "Segoe UI","Malgun Gothic",system-ui,sans-serif;max-width:760px;margin:24px auto;padding:0 16px;color:#1b1b1b}}
nav{{font-size:14px;margin-bottom:8px}}nav a{{color:#4c1d95;text-decoration:none;padding:2px 6px;border-radius:6px}}nav a.on{{background:#4c1d95;color:#fff}}
.note{{background:#f4f1fb;border-left:3px solid #6d28d9;padding:8px 12px}}.back a{{color:#4c1d95}}</style></head><body>
<nav>{nav}</nav>

{chr(10).join(secs)}

<script>
(function(){{var L={LANGS!r};
function pick(){{var q=new URLSearchParams(location.search).get('lang');if(L.indexOf(q)>=0)return q;
 try{{var s=localStorage.getItem('nw-lang');if(L.indexOf(s)>=0)return s;}}catch(e){{}}
 var ns=navigator.languages||[navigator.language];for(var i=0;i<ns.length;i++){{var c=(ns[i]||'').slice(0,2).toLowerCase();if(L.indexOf(c)>=0)return c;}}
 return 'ko';}}
function show(l){{document.querySelectorAll('section[lang]').forEach(function(s){{s.hidden=s.lang!==l;}});
 document.documentElement.lang=l;document.title=document.querySelector('section[lang="'+l+'"] h1').textContent;
 document.querySelectorAll('nav a').forEach(function(a){{a.classList.toggle('on',a.dataset.l===l);}});}}
document.querySelectorAll('nav a').forEach(function(a){{a.onclick=function(e){{e.preventDefault();show(a.dataset.l);history.replaceState(null,'','?lang='+a.dataset.l);}};}});
show(pick());}})();
</script>
</body></html>
'''
    (ROOT / "terms.html").write_text(page, encoding="utf-8")
    print("terms.html", len(page), "bytes")


if __name__ == "__main__":
    build()
