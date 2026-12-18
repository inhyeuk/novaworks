"""사이트 검증(QA 상시 점검용, 읽기 위주): build.py 결과가 index.html 과 같은지 + 내부 링크·그림 파일 존재."""
import re, subprocess, sys, pathlib
R = pathlib.Path(__file__).parent
before = (R / "index.html").read_bytes()
subprocess.run([sys.executable, str(R / "build.py")], cwd=R, check=True, capture_output=True,
               creationflags=0x08000000 if sys.platform == "win32" else 0)
after = (R / "index.html").read_bytes()
if before != after:
    (R / "index.html").write_bytes(before)
    print("FAIL: index.html 이 apps.json/build.py 와 다름(손으로 고쳤거나 build 안 함)"); sys.exit(1)
html = after.decode("utf-8")
bad = []
for m in re.finditer(r'(?:src|href|poster)="([^"#?]+)"', html):
    u = m.group(1)
    if "+" in u or "(" in u or re.match(r"^(https?:|mailto:|data:|//|javascript:)", u): continue
    if not (R / u).exists(): bad.append(u)
if bad:
    print("FAIL: 없는 파일", sorted(set(bad))[:10]); sys.exit(1)
if "terms.html" not in html or "novaworks" not in html.lower():
    print("FAIL: 약관 링크/기본 문구 없음"); sys.exit(1)
print("OK site consistent")
