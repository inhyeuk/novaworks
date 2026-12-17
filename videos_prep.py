# © NovaWorks Studio — 앱 카드 '영상으로 보기' 준비(12-17 사장님 '앱별 대표 홍보 영상 2~3개를 페이지에')
"""원본 홍보 영상 → video/<이름>.mp4(이 사이트에서 직접 재생하는 것만, 가볍게 다시 압축) + img/v/<이름>.jpg(세로 9:16 표지).
유튜브에 공개된 영상은 파일을 올리지 않고 표지만 만든다(재생은 유튜브 embed — 조회수가 유튜브에 남음).
    python videos_prep.py          # 없는 것만 만들기
    python videos_prep.py --force  # 다시 만들기
새 영상: 아래 SPEC 에 한 줄 + apps.json 그 앱 "videos" 에 한 칸 → python build.py
"""
import subprocess, sys
from pathlib import Path

sys.path.insert(0, r"E:/common_std")
from cstd import media  # noqa: E402

ROOT = Path(__file__).resolve().parent
FF = media.ffmpeg_exe()
MK = Path(r"E:/Projects/Marketing/campaigns")
RV = Path(r"E:/Projects/ReadyPort_videos")
WK = Path(r"E:/Projects/walkie")
RI = Path(r"E:/Projects/RealtyInsight/video/out")
RC = MK / "2026-12-17_realty"
# 이름, 원본, 표지 시각(초) 또는 표지로 쓸 그림 파일, 직접 재생(True) / 유튜브(False), 가로 영상이면 표지로 자를 왼쪽 위치(화면 너비 비율, 세로 영상은 None)
SPEC = [
    ("readyport-parents", MK / "2026-12-11_readyport_reel/parents.mp4", 1.2, True, None),       # 인스타 릴스 게시본(C261209-01)
    ("readyport-entrycard", RV / "b2/입국카드_미리채우기_TW_1080x1920.mp4", 1.5, False, None),  # 유튜브 -GMedeNqQDA
    ("readyport-itinerary", MK / "2026-12-08_readyport_short9/short9_result_first.mp4", 1.0, False, None),  # 유튜브 x9vkykltQWo(C261208-03)
    ("walkie-promo", WK / "dist/promo/shorts/walkie-promo-29s.mp4", 1.5, False, None),           # 유튜브 vwUEd9eyMOo
    ("walkie-promo-en", WK / "dist/promo/shorts/walkie-promo-29s-en.mp4", 1.5, False, None),     # 유튜브 vkl35iB1zDQ
    ("walkie-mind", WK / "dist/promo/shorts/short-mind.mp4", 1.0, True, None),
    ("walkie-intro", WK / "tools/dist/site/video/walkie-intro-ko.mp4", 75, True, 0.08),
    ("walkie-intro-en", WK / "tools/dist/site/video/walkie-intro-en.mp4", 75, True, 0.08),
    ("mirago-story", MK / "2026-12-16_mirago_reel/draft_v1.mp4", 1.0, True, None),             # 인스타 릴스 예약본(C261215-03)
    ("wordpeek-story", MK / "2026-12-10_wordpeek/draft_v6.mp4", 1.0, True, None),               # 인스타 릴스 예약본(C261216-01)
    ("mirago-story2", MK / "2026-12-17_mirago_reel2/draft_v1.mp4", 1.0, True, None),            # 인스타 릴스 예약본(C261217-08, 12-24)
    ("wordpeek-story2", MK / "2026-12-17_wordpeek_reel2/draft_v1.mp4", 1.0, True, None),        # 인스타 릴스 예약본(C261217-09, 12-29)
    ("realty-reel", RC / "reel_ep01.mp4", 1.0, True, None),                                     # 릴스·쇼츠 예약본(C261217-02·03)
    ("realty-news01", RI / "realty_news01.mp4", RC / "ep01_card1.jpg", False, None),            # 유튜브 9cUonvN79bE(뉴스 확인 1편)
    ("realty-news02", RI / "realty_news02.mp4", RC / "ep02_card1.jpg", False, None),            # 유튜브 JHoNn4eDjg4(뉴스 확인 2편)
]


def run(args):
    r = subprocess.run([FF, "-v", "error", "-y", *args], capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode:
        raise SystemExit(r.stderr[-800:])


def main(force=False):
    (ROOT / "video").mkdir(exist_ok=True)
    (ROOT / "img" / "v").mkdir(parents=True, exist_ok=True)
    for name, src, t, host, wide in SPEC:
        assert src.exists(), src
        jpg = ROOT / "img" / "v" / f"{name}.jpg"
        if force or not jpg.exists():
            if isinstance(t, Path):   # 그림 표지(예: 같은 편 카드뉴스 1장): 너비 360 에 맞추고 위아래는 그림 끝 색으로 채움
                from PIL import Image
                im = Image.open(t).convert("RGB")
                im = im.resize((360, round(im.height * 360 / im.width)), Image.LANCZOS)
                cv = Image.new("RGB", (360, 640), im.getpixel((2, 2)))
                y = (640 - im.height) // 2
                cv.paste(Image.new("RGB", (360, 640 - y), im.getpixel((2, im.height - 3))), (0, y))
                cv.paste(im, (0, y))
                cv.save(jpg, quality=86)
                vf = None
            elif wide is not None:   # 가로 영상: 인물·장면이 있는 쪽을 세로로 잘라 표지로
                vf = f"crop=ih*9/16:ih:iw*{wide}:0,scale=360:640"
            else:
                vf = "scale=360:640:force_original_aspect_ratio=increase,crop=360:640"
            if vf:
                run(["-ss", str(t), "-i", str(src), "-frames:v", "1", "-vf", vf, "-q:v", "4", str(jpg)])
        if host:
            mp4 = ROOT / "video" / f"{name}.mp4"
            if force or not mp4.exists():
                scale = "scale=1280:-2" if wide is not None else "scale=720:-2"
                run(["-i", str(src), "-vf", scale, "-c:v", "libx264", "-preset", "slow", "-crf", "27", "-pix_fmt", "yuv420p",
                     "-c:a", "aac", "-b:a", "96k", "-movflags", "+faststart", str(mp4)])
            print(f"{name}: {mp4.stat().st_size / 1e6:.1f}MB")
        else:
            print(f"{name}: 표지만(유튜브)")


if __name__ == "__main__":
    main("--force" in sys.argv)
