# © NovaWorks Studio — 서울 부동산 인사이트 카드 포스터(1140x600): python covers/make_realty_cover.py
"""화면 사진 covers/realty-shot.png = 실제 사이트 화면(12-17, 개발 사본에서 일반 지역 강남·서초로 띄운 '최근 추세' — 개인 관심 목록 없음).
결과 img/realty-cover.jpg. 글자·사진을 바꾸면 이 파일을 고쳐 다시 돌린다."""
import subprocess, tempfile
from pathlib import Path
from PIL import Image

from make_lang_covers import EDGE, _wait, uri

ROOT = Path(__file__).resolve().parent.parent
HTML = """<!doctype html><html><head><meta charset="utf-8"><style>
*{margin:0;box-sizing:border-box}html,body{width:1140px;height:600px;overflow:hidden}
body{font-family:"Pretendard","Malgun Gothic","Segoe UI",sans-serif;color:#fff;position:relative;
 background:radial-gradient(700px 420px at 92% 110%,#2f8cf0 0,transparent 60%),linear-gradient(120deg,#0b1f45 0%,#123a78 52%,#1d5fc0 100%)}
.ic{position:absolute;left:60px;top:62px;width:84px;height:84px;border-radius:20px;box-shadow:0 10px 30px #0006}
.tt{position:absolute;left:162px;top:80px;font-size:40px;font-weight:800;letter-spacing:-.5px}
.txt{position:absolute;left:60px;top:190px;width:540px}
h1{font-size:48px;line-height:1.22;font-weight:800;letter-spacing:-.8px}
h1 em{font-style:normal;color:#ffd75e}
.s{margin:18px 0 0 2px;font-size:21px;line-height:1.55;opacity:.95}
.pills{margin-top:22px;display:flex;gap:10px}
.pills span{font-size:19px;font-weight:700;padding:7px 20px;border-radius:999px;border:2px solid #ffffff70;background:#ffffff1a}
.shot{position:absolute;left:618px;top:150px;width:482px;height:290px;border-radius:14px;overflow:hidden;background:#fff;
 border:5px solid #9ec5f7;box-shadow:0 24px 60px #000a}
.shot img{width:100%;height:100%;object-fit:cover;object-position:top center;display:block}
</style></head><body><img class="ic" src="{icon}"><div class="tt">서울 부동산 인사이트</div>
<div class="txt"><h1>서울 집값 뉴스,<br><em>실거래</em>로 확인해요</h1>
<div class="s">실거래·전월세·경매를 한 화면에<br>머신러닝 시세 예측까지</div>
<div class="pills"><span>무료</span><span>웹 · PC·휴대폰</span></div></div>
<div class="shot"><img src="{shot}"></div></body></html>"""


def main():
    html = HTML.replace("{icon}", uri(ROOT / "img" / "realty-icon.png")).replace("{shot}", uri(ROOT / "covers" / "realty-shot.png"))
    tmp = Path(tempfile.mkdtemp())
    (tmp / "c.html").write_text(html, encoding="utf-8")
    png = tmp / "c.png"
    subprocess.run([EDGE, "--headless=new", "--disable-gpu", "--hide-scrollbars", f"--user-data-dir={tmp / 'p'}",
                    "--window-size=1140,600", f"--screenshot={png}", (tmp / "c.html").as_uri()],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=60)
    _wait(png)
    out = ROOT / "img" / "realty-cover.jpg"
    Image.open(png).convert("RGB").crop((0, 0, 1140, 600)).save(out, quality=86, optimize=True)
    print(out, out.stat().st_size)


if __name__ == "__main__":
    main()
