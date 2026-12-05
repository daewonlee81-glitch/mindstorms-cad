# 부품 팔레트 그림(thumbs.json)을 미리 만듭니다 — perf.js 가 먼저 읽어 열 때마다 그리지 않게.
#   python3 tools/build_thumbs.py http://127.0.0.1:8124/mindstorms-cad/index.html [세트1,세트2,…]
# 부품 목록 · 색 · 그리는 방법이 바뀌면 다시 실행 (그리는 방법이 바뀌면 perf.js 의 VER 도 올림).
import json, sys, os
from playwright.sync_api import sync_playwright
URL = sys.argv[1]
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
with sync_playwright() as p:
    br = p.chromium.launch(args=['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    pg = br.new_page(viewport={'width': 1280, 'height': 800})
    pg.route('**/thumbs.json*', lambda r: r.fulfill(status=404, body=''))   # 예전 것을 쓰지 않고 새로 그림
    pg.goto(URL + ('&' if '?' in URL else '?') + 'lite=0', timeout=300000)
    pg.evaluate("indexedDB.deleteDatabase('rm-cad-thumbs')")
    pg.reload(timeout=300000)
    pg.wait_for_function("document.querySelector('#loading') && document.querySelector('#loading').hidden", timeout=300000)
    # 「모든 세트」는 부품이 500개가 넘어 미리 만들지 않음 (그 세트는 처음 볼 때 그리고 이 브라우저에 저장)
    first = pg.evaluate("document.querySelector('#setSel').value")
    sets = [v for v in (sys.argv[2].split(',') if len(sys.argv) > 2 else ['45678-1', '45345-1', '45544-1']) if v != first]
    def drain():
        pg.wait_for_function("document.querySelectorAll('div.ph').length === 0", timeout=900000, polling=1000)
    drain()
    for v in sets:
        pg.evaluate("(v) => { const s=document.querySelector('#setSel'); s.value=v; s.dispatchEvent(new Event('change')); }", v)
        pg.wait_for_timeout(500); drain()
    pg.evaluate("(v) => { const s=document.querySelector('#setSel'); s.value=v; s.dispatchEvent(new Event('change')); }", first)
    sets = [first] + sets
    t = pg.evaluate("window.__thumbAll || {}")
    br.close()
# PNG → WebP (크기 약 1/4, 투명 배경 유지)
import base64, io
from PIL import Image
def webp(u):
    im = Image.open(io.BytesIO(base64.b64decode(u.split(',', 1)[1]))).convert('RGBA')
    b = io.BytesIO(); im.save(b, 'WEBP', quality=80, method=6)
    return 'data:image/webp;base64,' + base64.b64encode(b.getvalue()).decode()
t = {k: webp(v) for k, v in t.items()}
out = os.path.join(ROOT, 'thumbs.json')
json.dump({'v': 1, 't': t}, open(out, 'w'), separators=(',', ':'))
print(f'{len(t)}개 · {os.path.getsize(out) / 1e6:.2f} MB · 세트 {len(sets)}개')
