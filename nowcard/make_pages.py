# © 2026 NovaWorks Studio. All rights reserved. Copying, redistribution and unauthorized commercial use are prohibited.
"""Now Card 공개 쪽 만들기(12-13, 구글 플레이 등록용): 개인정보 처리방침·계정 삭제 안내.

글 원본 = NovaKit content/legal/apps/mycard/privacy.ko.md(앱 안 글과 글자 하나까지 같음). 손으로 고치지 말고
NovaKit 글을 바꾼 뒤 `python nowcard/make_pages.py` 로 다시 만든다.
"""
import html
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
NOVAKIT = Path(r'E:/Projects/NovaKit')
STYLE = '''body{font:15px/1.75 "Segoe UI","Malgun Gothic",system-ui,sans-serif;max-width:760px;margin:24px auto;padding:0 16px;color:#2b1f24}
h1{font-size:24px;color:#7a2e44}h2{font-size:18px;margin-top:26px;color:#3a2a30}a{color:#7a2e44}
.note{background:#fbf1f4;border:1px solid #ecd3db;border-radius:10px;padding:10px 14px}footer{margin-top:36px;font-size:13px;color:#6e5a62}'''


def page(title: str, body: str) -> str:
    return (f'<!doctype html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<title>{html.escape(title)}</title><style>{STYLE}</style></head><body>\n{body}\n'
            f'<footer>© 2026 NovaWorks Studio · <a href="../terms.html">이용 약관</a> · <a href="privacy.html">Now Card 개인정보 처리방침</a> · '
            f'<a href="delete.html">계정·데이터 삭제</a></footer>\n</body></html>\n')


def inline(s: str, email: str) -> str:
    s = html.escape(s)
    e = html.escape(email)
    return s.replace(e, f'<a href="mailto:{e}">{e}</a>')


def privacy(email: str) -> str:
    src = (NOVAKIT / 'content/legal/apps/mycard/privacy.ko.md').read_text(encoding='utf-8').replace('{{operator_email}}', email)
    lines = src.split('\n')
    out = [f'<h1>{html.escape(lines[0])}</h1>']
    ul = False
    for ln in lines[1:]:
        if ln.startswith('- '):
            if not ul:
                out.append('<ul>')
                ul = True
            out.append(f'<li>{inline(ln[2:], email)}</li>')
            continue
        if ul:
            out.append('</ul>')
            ul = False
        if not ln.strip():
            continue
        if re.match(r'^\d+\. ', ln):
            out.append(f'<h2>{html.escape(ln)}</h2>')
        else:
            out.append(f'<p>{inline(ln, email)}</p>')
    if ul:
        out.append('</ul>')
    return page('Now Card 개인정보 처리방침', '\n'.join(out))


def delete(email: str) -> str:
    e = html.escape(email)
    body = f'''<h1>Now Card 계정·데이터 삭제 안내</h1>
<p>앱: <b>Now Card</b>(카드 혜택 비교·가계부) · 만든 곳: <b>NovaWorks Studio</b></p>
<h2>1. 앱 안에서 바로 지우기</h2>
<ul><li>앱 → <b>정보·설정</b> → <b>탈퇴하기</b> → 확인.</li>
<li>바로 지워지는 것: Google 로그인 연결(로그인 계정과 이메일), 서버의 가입 기록(동의 일시·이용 날짜·앱 판), 이용자별 기록, 게시판 글·댓글(다른 사람의 댓글이 달린 글은 내용과 닉네임을 비운 채 남습니다).</li>
<li>이 폰에만 있는 기록(등록한 카드·조건·결제 기록)은 <b>정보·설정 → 이 폰의 내 정보 모두 지우기</b> 또는 앱을 지우면 함께 지워집니다. 이 기록은 처음부터 서버로 보내지 않습니다.</li></ul>
<h2>2. 앱을 쓸 수 없을 때(폰 분실 등) — 메일로 요청</h2>
<ul><li><a href="mailto:{e}?subject=Now%20Card%20%EA%B3%84%EC%A0%95%20%EC%82%AD%EC%A0%9C%20%EC%9A%94%EC%B2%AD">{e}</a> 로 제목 'Now Card 계정 삭제 요청', 본문에 로그인했던 Google 이메일을 적어 보내 주세요.</li>
<li>본인 확인(보낸 메일 주소와 로그인 이메일이 같은지) 뒤 지체 없이(늦어도 7일 안에) 위 1과 같은 항목을 지우고 메일로 알려 드립니다.</li>
<li>일부만 지우기(예: 게시판 글만)도 같은 메일로 요청할 수 있습니다.</li></ul>
<h2>3. 남는 것</h2>
<ul><li>날짜별 이용 합계(그날 앱을 연 횟수 등)와 분석 결과는 사람을 알아볼 수 없는 숫자라 서비스 운영 기간 동안 보관합니다.</li></ul>
<p class="note">자세한 내용: <a href="privacy.html">Now Card 개인정보 처리방침</a></p>'''
    return page('Now Card 계정·데이터 삭제 안내', body)


if __name__ == '__main__':
    email = json.loads((NOVAKIT / 'profiles/mycard.json').read_text(encoding='utf-8'))['operator_email']
    (HERE / 'privacy.html').write_bytes(privacy(email).encode('utf-8'))
    (HERE / 'delete.html').write_bytes(delete(email).encode('utf-8'))
    print('만듦: nowcard/privacy.html · nowcard/delete.html')
