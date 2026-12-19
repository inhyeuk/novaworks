"""WordPeek 포스터(1140x600 JPG, 한·영·불) — 12-20 '4개 언어 단어 뜻 + 문장 번역' 판: python covers/make_wordpeek_cover.py
오른쪽 그림 = 실제 확장 화면(WordPeek 시험 화면 사진): 중국어 단어 카드 + 일본어 문장 번역. 결과 img/wordpeek-cover(-en|-fr).jpg
(옛 영어 전용 판은 make_lang_covers.py 가 만들었음 — 그쪽 wordpeek 항목은 뺐다.)"""
import base64, subprocess, tempfile, time
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
TEXT = {
 "ko": {"h": "외국어 웹페이지,<br>단어도 문장도 한글로", "fs": 50, "s": "영어·일본어·중국어·프랑스어 단어 뜻 + 문장 번역",
        "p": ["무료", "크롬·엣지", "가입 없음"], "la": "중국어 단어 → 한글 뜻", "lb": "일본어 문장 → 한국어 번역"},
 "en": {"h": "Foreign web pages,<br>words and sentences<br>in Korean", "fs": 44,
        "s": "English · Japanese · Chinese · French words + sentence translation",
        "p": ["Free", "Chrome · Edge", "No sign-up"], "la": "Chinese word → Korean meaning", "lb": "Japanese sentence → Korean"},
 "fr": {"h": "Pages étrangères :<br>mots et phrases<br>en coréen", "fs": 44,
        "s": "Mots anglais, japonais, chinois, français + traduction de phrases",
        "p": ["Gratuit", "Chrome · Edge", "Sans inscription"], "la": "Mot chinois → sens en coréen", "lb": "Phrase japonaise → coréen"},
}
HTML = """<!doctype html><html><head><meta charset="utf-8"><style>
*{margin:0;box-sizing:border-box}html,body{width:1140px;height:600px;overflow:hidden}
body{font-family:"Pretendard","Malgun Gothic","Segoe UI",sans-serif;color:#fff;background:linear-gradient(110deg,#0b5a50 0%,#0f766e 45%,#15a08b 100%);position:relative}
.ic{position:absolute;left:60px;top:57px;width:84px;height:84px;border-radius:20px}
.txt{position:absolute;left:60px;top:172px;width:500px}
h1{font-size:{fs}px;line-height:1.22;font-weight:800;letter-spacing:-.5px}
.s{margin:18px 0 0 2px;font-size:21px;line-height:1.45;opacity:.95}
.pills{margin-top:22px;display:flex;gap:10px;flex-wrap:wrap}
.pills span{font-size:19px;font-weight:700;padding:6px 18px;border-radius:999px;border:2.5px solid #fff}
.lab{position:absolute;font-size:15px;font-weight:700;padding:4px 12px;border-radius:999px;background:#0b3f39cc;white-space:nowrap}
.shot{position:absolute;border-radius:14px;overflow:hidden;background:#fff;box-shadow:0 18px 44px #0006}
.shot img{width:100%;height:100%;object-fit:cover;display:block}
</style></head><body><img class="ic" src="{icon}">
<div class="txt"><h1>{h}</h1><div class="s">{s}</div><div class="pills">{p}</div></div>
<div class="lab" style="left:720px;top:40px">{la}</div>
<div class="shot" style="left:720px;top:76px;width:250px;height:220px"><img src="{a}"></div>
<div class="lab" style="left:560px;top:320px">{lb}</div>
<div class="shot" style="left:560px;top:356px;width:540px;height:218px"><img src="{b}"></div>
</body></html>"""


def uri(p):
    p = Path(p); mt = "image/png" if p.suffix == ".png" else "image/jpeg"
    return f"data:{mt};base64," + base64.b64encode(p.read_bytes()).decode()


def crop(src, box, tmp, name):
    out = tmp / name
    Image.open(ROOT / "covers" / src).convert("RGB").crop(box).save(out)
    return uri(out)


def make(lang, t):
    tmp = Path(tempfile.mkdtemp())
    a = crop("wordpeek-zh-word-shot.png", (121, 291, 403, 541), tmp, "a.png")       # 중국어 단어 카드
    b = crop("wordpeek-ja-translate-shot.png", (66, 180, 846, 495), tmp, "b.png")    # 일본어 문장 + 번역 카드
    html = (HTML.replace("{icon}", uri(ROOT / "img" / "wordpeek-icon.png")).replace("{fs}", str(t["fs"]))
            .replace("{h}", t["h"]).replace("{s}", t["s"]).replace("{p}", "".join(f"<span>{x}</span>" for x in t["p"]))
            .replace("{la}", t["la"]).replace("{lb}", t["lb"]).replace("{a}", a).replace("{b}", b))
    (tmp / "c.html").write_text(html, encoding="utf-8")
    png = tmp / "c.png"
    subprocess.run([EDGE, "--headless=new", "--disable-gpu", "--hide-scrollbars", f"--user-data-dir={tmp / 'p'}",
                    "--window-size=1140,600", f"--screenshot={png}", (tmp / "c.html").as_uri()],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=60)
    for _ in range(80):
        if png.exists() and png.stat().st_size > 0:
            time.sleep(0.3); break
        time.sleep(0.25)
    out = ROOT / "img" / ("wordpeek-cover.jpg" if lang == "ko" else f"wordpeek-cover-{lang}.jpg")
    Image.open(png).convert("RGB").crop((0, 0, 1140, 600)).save(out, quality=86, optimize=True)
    print(out, out.stat().st_size)


if __name__ == "__main__":
    for lang, t in TEXT.items():
        make(lang, t)
