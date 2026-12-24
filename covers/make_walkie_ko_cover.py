"""워키 한국어 포스터(img/walkie-cover.jpg, 1140x600) — 날짜 알약만 바꿔 다시 만든다: python covers/make_walkie_ko_cover.py

원래 그림(covers/walkie-ko-src.jpg = 12-09 첫 게시 포스터)의 모양·크기는 그대로 두고, 두 번째 알약
('2026년 말까지 무료') 자리만 바탕 그라데이션으로 지운 뒤 같은 모양의 알약(맑은 고딕 굵게 19px, 테두리 흰색 45%,
채움 흰색 16%, 높이 46px, 첫 알약과 10px 간격)을 새 글로 다시 쓴다. 모양 값은 첫 알약('무료 베타')을 같은 방법으로
다시 그려 원본과 글자 자리·밝기를 맞춰 정했다(12-24 [디자인]). 그리기는 headless Edge(창 없음).
"""
import base64, subprocess, sys, tempfile, time
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
SRC = ROOT / "covers" / "walkie-ko-src.jpg"
OUT = ROOT / "img" / "walkie-cover.jpg"
PILL = "2027년 3월 말까지 무료"
LEFT, TOP, H = 194, 364, 46            # 원래 두 번째 알약 자리(첫 알약 x 60~185, 간격 10px)
ERASE = (188, 360, 480, 415)           # 지울 칸: 옛 알약 + 새 글이 길어진 만큼


def erase(im, box):
    """칸 위·아래 줄 색을 세로로 이어 바탕 그라데이션을 되살린다."""
    x0, y0, x1, y1 = box
    px = im.load()
    for x in range(x0, x1):
        a, b = im.getpixel((x, y0 - 1)), im.getpixel((x, y1))
        for y in range(y0, y1):
            f = (y - y0 + 1) / (y1 - y0 + 1)
            px[x, y] = tuple(int(a[k] * (1 - f) + b[k] * f) for k in range(3))
    return im


def main():
    bg = erase(Image.open(SRC).convert("RGB"), ERASE)
    tmp = Path(tempfile.mkdtemp())
    bgp = tmp / "bg.png"
    bg.save(bgp)
    u = "data:image/png;base64," + base64.b64encode(bgp.read_bytes()).decode()
    html = f"""<!doctype html><html><head><meta charset="utf-8"><style>
*{{margin:0;box-sizing:border-box}}html,body{{width:1140px;height:600px;overflow:hidden}}
body{{background:url({u}) no-repeat 0 0/1140px 600px;position:relative}}
.p{{position:absolute;left:{LEFT}px;top:{TOP}px;height:{H}px;padding:0 20px;display:flex;align-items:center;white-space:nowrap;color:#fff;
font:700 19px 'Malgun Gothic',sans-serif;border:2px solid rgba(255,255,255,.45);background:rgba(255,255,255,.16);border-radius:999px}}
</style></head><body><span class="p">{PILL}</span></body></html>"""
    (tmp / "c.html").write_text(html, encoding="utf-8")
    png = tmp / "c.png"
    subprocess.run([EDGE, "--headless=new", "--disable-gpu", "--hide-scrollbars", f"--user-data-dir={tmp / 'p'}",
                    "--window-size=1140,600", f"--screenshot={png}", (tmp / "c.html").as_uri()],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=60)
    for _ in range(80):                 # Edge 가 종료 뒤 조금 늦게 그림을 쓰는 때가 있다
        if png.exists() and png.stat().st_size > 0:
            time.sleep(0.3)
            break
        time.sleep(0.25)
    Image.open(png).convert("RGB").crop((0, 0, 1140, 600)).save(OUT, quality=86, optimize=True)
    print(OUT, OUT.stat().st_size)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
