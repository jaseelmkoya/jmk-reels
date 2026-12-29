import sys, json, http.server, threading, functools
from playwright.sync_api import sync_playwright
D = "/home/claude/jmk-reels/work/posts/3d"
class Q(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a,**k): super().__init__(*a,directory=D,**k)
    def log_message(s,*a): pass
H = Q
srv = http.server.ThreadingHTTPServer(('127.0.0.1', 8155), H); threading.Thread(target=srv.serve_forever, daemon=True).start()
JOBS = [  # name, w, h, extra query, out file
 ("engine", 520, 620, "", "engine.png"), ("pipe", 940, 520, "", "pipe.png"), ("stars", 900, 480, "", "stars.png"),
 ("tyre", 760, 560, "", "tyre.png"), ("gas", 450, 340, "&v=517&c=8318944", "gas_cold.png"), ("gas", 450, 340, "&v=534&c=16743094", "gas_hot.png"),
 ("bh", 900, 760, "", "bh.png"), ("lwave", 940, 380, "", "lwave.png"), ("pend", 420, 460, "", "pend.png"), ("spring", 470, 460, "", "spring.png"),
 ("bohr", 640, 460, "", "bohr.png")]
only = sys.argv[1:]
with sync_playwright() as p:
    b = p.chromium.launch(args=['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    for n, w, h, q, f in JOBS:
        if only and f.split('.')[0] not in only and n not in only: continue
        pg = b.new_page(viewport={'width': w, 'height': h}, device_scale_factor=2)
        pg.on('pageerror', lambda e: print('E:', e))
        pg.goto(f'http://127.0.0.1:8155/scene.html?n={n}&w={w}&h={h}{q}')
        pg.wait_for_function('window.ready===1', timeout=90000); pg.wait_for_timeout(300)
        pg.locator('#st').screenshot(path=f"{D}/{f}", omit_background=True)
        print(f, pg.evaluate('JSON.stringify([window.LBL, window.CR||null])'))
        pg.close()
    b.close()
