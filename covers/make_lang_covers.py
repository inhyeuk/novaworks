"""언어별 포스터 만들기(1140x600 JPG): python covers/make_lang_covers.py
글자는 아래 TEXT, 화면 사진은 covers/<앱>-<언어>-shot.png(실제 앱 화면). 결과 img/<앱>-cover-<언어>.jpg"""
import base64, os, subprocess, sys, tempfile
from pathlib import Path
from PIL import Image, ImageFilter, ImageEnhance

ROOT = Path(__file__).resolve().parent.parent
EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
TEXT = {
 ("walkie", "en"): {"h": "Talk and draw<br>together on one board", "s": "Group calls · Chat · Shared whiteboard",
                    "p": ["Free beta", "Free until the end of 2026"], "fs": 46, "shot": "walkie-en-shot.png"},
 ("walkie", "fr"): {"h": "Parlez et dessinez<br>ensemble sur un tableau", "s": "Appels de groupe · Chat · Tableau partagé",
                    "p": ["Bêta gratuite", "Gratuit jusqu'à fin 2026"], "fs": 44, "shot": "walkie-fr-shot.png"},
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


def _wait(png, secs=20):
    """Edge headless 가 종료 뒤 조금 늦게 그림을 쓰는 때가 있어 파일이 생길 때까지 잠깐 기다린다(12-11)."""
    import time
    for _ in range(secs * 4):
        if png.exists() and png.stat().st_size > 0:
            time.sleep(0.3)
            return
        time.sleep(0.25)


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
    _wait(png)
    out = ROOT / "img" / f"{app}-cover-{lang}.jpg"
    Image.open(png).convert("RGB").crop((0, 0, 1140, 600)).save(out, quality=86, optimize=True)
    print(out, out.stat().st_size)


# 원래 한국어 포스터의 오른쪽 그림은 그대로 두고, 왼쪽 글자 칸만 지워 그 언어 글로 다시 쓴다.
# split: 지울 왼쪽 폭, labels: 그림 위 글자(예: 나라 이름)를 흐리게 지우고 새로 쓸 자리 [(x, y, w, h, 글)]
RP_TILES = [(666, 62), (822, 62), (978, 62), (666, 226), (822, 226), (978, 226), (666, 389), (822, 389), (978, 389)]
RP_NAMES = ["Thailand", "Japan", "Singapore", "Malaysia", "Indonesia", "Taiwan", "China", "Philippines", "Vietnam"]
REMAKE = {
 ("readyport", "en"): {"split": 600, "h": "The app fills in your<br>arrival card. You just<br>tap submit.", "fs": 40, "title": "ReadyPort",
                       "s": ["Passport details stay on this phone · Opens offline", "Not affiliated with any government agency"], "p": [],
                       "labels": [(x + 6, y + 108, 132, 38, n) for (x, y), n in zip(RP_TILES, RP_NAMES)]},
 ("mirago", "en"): {"split": 760, "h": "AI-made dramas,<br>sorted by genre", "fs": 54, "s": ["New episodes are added automatically"],
                    "p": ["Free", "PC · Android"]},
 ("wordpeek", "en"): {"split": 520, "h": "Hover a word,<br>see it in Korean", "fs": 50, "s": ["English web pages made easy for Korean speakers"],
                      "p": ["Free", "Chrome · Edge"],
                      "shot": "wordpeek-en-shot.png", "shot_crop": (100, 284, 880, 728), "frame": (571, 152, 518, 296)},
}
RP_NAMES_FR = ["Thaïlande", "Japon", "Singapour", "Malaisie", "Indonésie", "Taïwan", "Chine", "Philippines", "Viêt Nam"]
REMAKE.update({
 ("readyport", "fr"): {"split": 600, "h": "L'appli remplit votre<br>carte d'arrivée. Il ne<br>reste qu'à l'envoyer.", "fs": 40, "title": "ReadyPort",
                       "s": ["Passeport gardé sur ce téléphone · Hors ligne", "Sans lien avec un organisme public"], "p": [],
                       "labels": [(x + 6, y + 108, 132, 38, n) for (x, y), n in zip(RP_TILES, RP_NAMES_FR)]},
 ("mirago", "fr"): {"split": 760, "h": "Des séries créées par<br>l'IA, classées par genre", "fs": 48,
                    "s": ["Nouveaux épisodes ajoutés automatiquement"], "p": ["Gratuit", "PC · Android"]},
 ("wordpeek", "fr"): {"split": 520, "h": "Survolez un mot,<br>lisez-le en coréen", "fs": 46,
                      "s": ["L'anglais sur le web, plus facile pour les coréanophones"], "p": ["Gratuit", "Chrome · Edge"],
                      "shot": "wordpeek-fr-shot.png", "shot_crop": (100, 284, 880, 728), "frame": (571, 152, 518, 296)},
})
# 미라고 영어·프랑스어: 실제 영어·프랑스어 화면(PC 웹, 12-10 1.0.13). 원래 휴대폰 그림 대신 가로 화면 칸.
MIRAGO_FRAME = {"split": 1140, "w": 500, "shot_crop": (270, 335, 1190, 854), "frame": (585, 150, 500, 282),
                "frame_style": "box-shadow:0 24px 60px #0009;border:3px solid #ffffff40"}
REMAKE.update({
 ("mirago", "en"): {**MIRAGO_FRAME, "h": "AI-made dramas,<br>sorted by genre", "fs": 50, "s": ["New episodes are added automatically"],
                    "p": ["Free", "PC · Android"], "shot": "mirago-en-shot.png"},
 ("mirago", "fr"): {**MIRAGO_FRAME, "h": "Des séries<br>créées par l'IA,<br>classées par genre", "fs": 46,
                    "s": ["Nouveaux épisodes ajoutés automatiquement"], "p": ["Gratuit", "PC · Android"], "shot": "mirago-fr-shot.png"},
})
# 레디포트 영어·프랑스어: 나라 사진 칸 앞에 실제 영어·프랑스어 앱 화면(0.18.0, 12-10)을 휴대폰 모양으로 세운다.
RP_PHONE = {"shot_crop": (0, 40, 720, 1520), "frame": (800, 40, 250, 514),
            "frame_style": "border-radius:30px;border:7px solid #0b1020;box-shadow:0 24px 60px #000b"}
for _lang in ("en", "fr"):
    _t = REMAKE[("readyport", _lang)]
    # 휴대폰에 가리는 가운데·오른쪽 칸은 나라 이름을 쓰지 않는다(조각 글자 방지), 원래 한국어 이름은 흐리게 지운 채로 둔다
    _t["labels"] = [(x, y, w, h, n if i % 3 == 0 else "") for i, (x, y, w, h, n) in enumerate(_t["labels"])]
    _t.update({**RP_PHONE, "shot": f"readyport-{_lang}-shot.png"})
RHTML = """<!doctype html><html><head><meta charset="utf-8"><style>
*{margin:0;box-sizing:border-box}html,body{width:1140px;height:600px;overflow:hidden}
body{font-family:"Segoe UI",sans-serif;color:#fff;background:url({bg}) no-repeat 0 0/1140px 600px;position:relative}
.ic{position:absolute;left:60px;top:70px;width:84px;height:84px;border-radius:20px}
.tt{position:absolute;left:162px;top:84px;font-size:44px;font-weight:700}
.txt{position:absolute;left:60px;top:{top}px;width:{w}px}
h1{font-size:{fs}px;line-height:1.2;font-weight:800;letter-spacing:-.3px}
.s{margin-top:16px;font-size:21px;opacity:.95;line-height:1.5}
.pills{margin-top:22px;display:flex;gap:10px}.pills span{font-size:20px;font-weight:700;padding:6px 20px;border-radius:999px;border:2.5px solid #fff}
.lb{position:absolute;font-size:16px;font-weight:700;text-shadow:0 1px 4px #000c;display:flex;align-items:center;padding-left:8px}
.shot{position:absolute;border-radius:16px;overflow:hidden;background:#fff}.shot img{width:100%;height:100%;object-fit:cover;display:block}
</style></head><body><img class="ic" src="{icon}">{title}<div class="txt"><h1>{h}</h1>{s}<div class="pills">{p}</div></div>{labels}{shot}</body></html>"""


def remake(app, lang, t):
    src = Image.open(ROOT / "img" / f"{app}-cover.jpg").convert("RGB")
    W, H = src.size
    bg = src.copy()
    sx = t["split"]
    bot = [src.getpixel((x, H - 3)) for x in range(W)]   # 맨 아래·맨 위 줄 색 = 바탕 그라데이션
    top = [src.getpixel((x, 2)) for x in range(W)]
    px = bg.load()

    def grad(x, y):
        f = y / (H - 1)
        return tuple(int(top[x][k] * (1 - f) + bot[x][k] * f) for k in range(3))

    for x in range(min(W, sx + 40)):
        a = 0 if x < sx else (x - sx) / 40   # 경계 40px 부드럽게
        for y in range(H):
            g = grad(x, y)
            o = src.getpixel((x, y))
            px[x, y] = tuple(int(g[k] * (1 - a) + o[k] * a) for k in range(3))
    for (x, y, w, h, _) in t.get("labels", []):
        box = (x, y, x + w, y + h)
        reg = bg.crop(box).filter(ImageFilter.GaussianBlur(9))
        bg.paste(ImageEnhance.Brightness(reg).enhance(0.7), box)
    tmp = Path(tempfile.mkdtemp())
    bgp = tmp / "bg.png"
    bg.save(bgp)
    title = f'<div class="tt">{t["title"]}</div>' if t.get("title") else ""
    shot = ""
    if t.get("shot"):   # 원래 그림의 화면 칸(frame) 위에 실제 앱 화면(shot_crop 부분)을 덮어 붙인다
        sp = tmp / "shot.png"
        Image.open(ROOT / "covers" / t["shot"]).convert("RGB").crop(t["shot_crop"]).save(sp)
        fx, fy, fw, fh = t["frame"]
        shot = (f'<div class="shot" style="left:{fx}px;top:{fy}px;width:{fw}px;height:{fh}px;{t.get("frame_style", "")}">'
                f'<img src="{uri(sp)}"></div>')
    n_lines = t["h"].count("<br>") + 1
    topy = 200 if t.get("title") else max(170, 300 - n_lines * t["fs"] // 2 - 40)
    html = (RHTML.replace("{bg}", uri(bgp)).replace("{icon}", uri(ROOT / "img" / f"{app}-icon.png")).replace("{title}", title)
            .replace("{top}", str(topy)).replace("{w}", str(t.get("w", sx - 80))).replace("{fs}", str(t["fs"])).replace("{h}", t["h"])
            .replace("{s}", "".join(f'<div class="s">{x}</div>' for x in t["s"]))
            .replace("{p}", "".join(f"<span>{x}</span>" for x in t["p"]))
            .replace("{shot}", shot).replace("{labels}", "".join(f'<div class="lb" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px">{n}</div>'
                                         for (x, y, w, h, n) in t.get("labels", []))))
    (tmp / "c.html").write_text(html, encoding="utf-8")
    png = tmp / "c.png"
    subprocess.run([EDGE, "--headless=new", "--disable-gpu", "--hide-scrollbars", f"--user-data-dir={tmp / 'p'}",
                    "--window-size=1140,600", f"--screenshot={png}", (tmp / "c.html").as_uri()],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=60)
    _wait(png)
    out = ROOT / "img" / f"{app}-cover-{lang}.jpg"
    Image.open(png).convert("RGB").crop((0, 0, 1140, 600)).save(out, quality=86, optimize=True)
    print(out, out.stat().st_size)


if __name__ == "__main__":
    for (app, lang), t in TEXT.items():
        if len(sys.argv) < 2 or app in sys.argv[1:]:
            make(app, lang, t)
    for (app, lang), t in REMAKE.items():
        if len(sys.argv) < 2 or app in sys.argv[1:]:
            remake(app, lang, t)
