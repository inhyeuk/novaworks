"""언어별 포스터 만들기(1140x600 JPG): python covers/make_lang_covers.py
글자는 아래 TEXT, 화면 사진은 covers/<앱>-<언어>-shot.png(실제 앱 화면). 결과 img/<앱>-cover-<언어>.jpg"""
import base64, os, subprocess, sys, tempfile
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
TEXT = {
 ("walkie", "en"): {"h": "Talk and draw<br>together on one board", "s": "Group calls · Chat · Shared whiteboard",
                    "p": ["Free beta", "Free until the end of 2026"], "fs": 46, "shot": "walkie-en-shot.png"},
 ("walkie", "fr"): {"h": "Parlez et dessinez<br>ensemble sur un tableau", "s": "Appels de groupe · Chat · Tableau partagé",
                    "p": ["Bêta gratuite", "Gratuit jusqu'à fin 2026"], "fs": 44, "shot": "walkie-en-shot.png"},
}
HTML = """<!doctype html><html><head><meta charset="utf-8"><style>
*{margin:0;box-sizing:border-box}html,body{width:1140px;height:600px;overflow:hidden}
body{font-family:"Segoe UI","Pretendard",sans-serif;color:#fff;background:linear-gradient(120deg,#1e3a9e 0%,#4338ca 48%,#7c4dd8 100%);position:relative}
.ic{position:absolute;left:60px;top:57px;width:84px;height:84px;border-radius:22px;box-shadow:0 10px 30px #0005}
.txt{position:absolute;left:60px;top:168px;width:545px}
h1{font-size:{fs}px;line-height:1.2;font-weight:800;letter-spacing:-.5px}
.s{margin:18px 0 0 2px;font-size:22px;opacity:.95}
.pills{margin-top:20px;display:flex;gap:10px;flex-wrap:wrap}
.pills span{font-size:18px;font-weight:700;padding:8px 20px;border-radius:999px;border:2px solid #ffffff66;background:#ffffff1f}
.shot{position:absolute;left:640px;top:178px;width:438px;height:248px;border-radius:16px;border:5px solid #c7bdf5;background:#fff;overflow:hidden;box-shadow:0 20px 50px #0006}
.shot img{width:100%;height:100%;object-fit:cover;object-position:center;display:block}
</style></head><body><img class="ic" src="{icon}"><div class="txt"><h1>{h}</h1><div class="s">{s}</div>
<div class="pills">{p}</div></div><div class="shot"><img src="{shot}"></div></body></html>"""


def uri(p):
    p = Path(p); mt = "image/png" if p.suffix == ".png" else "image/jpeg"
    return f"data:{mt};base64," + base64.b64encode(p.read_bytes()).decode()


def make(app, lang, t):
    html = (HTML.replace("{icon}", uri(ROOT / "img" / f"{app}-icon.png")).replace("{fs}", str(t.get("fs", 50))).replace("{h}", t["h"]).replace("{s}", t["s"])
            .replace("{p}", "".join(f"<span>{x}</span>" for x in t["p"])).replace("{shot}", uri(ROOT / "covers" / t["shot"])))
    tmp = Path(tempfile.mkdtemp())
    (tmp / "c.html").write_text(html, encoding="utf-8")
    png = tmp / "c.png"
    subprocess.run([EDGE, "--headless=new", "--disable-gpu", "--hide-scrollbars", f"--user-data-dir={tmp / 'p'}",
                    "--window-size=1140,600", f"--screenshot={png}", (tmp / "c.html").as_uri()],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=60)
    out = ROOT / "img" / f"{app}-cover-{lang}.jpg"
    Image.open(png).convert("RGB").crop((0, 0, 1140, 600)).save(out, quality=86, optimize=True)
    print(out, out.stat().st_size)


if __name__ == "__main__":
    for (app, lang), t in TEXT.items():
        if len(sys.argv) < 2 or app in sys.argv[1:]:
            make(app, lang, t)
