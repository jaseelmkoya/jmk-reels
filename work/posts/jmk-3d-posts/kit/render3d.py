"""Render 3D pictures. render(jobs) -> {job name: [ {png, labels}, ... one per slice ]}. A job is the cfg of scene.html plus "name"."""
import http.server, threading, os, json
HERE = os.path.dirname(os.path.abspath(__file__))
class _Q(http.server.SimpleHTTPRequestHandler):
    def __init__(s, *a, **k): super().__init__(*a, directory=HERE, **k)
    def log_message(s, *a): pass
def render(jobs, outdir):
    from playwright.sync_api import sync_playwright
    os.makedirs(outdir, exist_ok=True); srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), _Q); threading.Thread(target=srv.serve_forever, daemon=True).start(); out = {}
    with sync_playwright() as p:
        b = p.chromium.launch(args=["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"])
        for j in jobs:
            j = {"w": 1080, "h": 1350, "slices": 1, **j}; pg = b.new_page(viewport={"width": j["w"], "height": j["h"]}, device_scale_factor=1); err = []; pg.on("pageerror", lambda e: err.append(str(e))); pg.set_default_timeout(240000)
            pg.goto(f"http://127.0.0.1:{srv.server_port}/scene.html"); pg.wait_for_function("window.ready===1"); pg.evaluate("c=>window.build(c)", j); out[j["name"]] = []
            for i in range(j["slices"]):
                lab = pg.evaluate("i=>window.slice(i)", i); f = os.path.join(outdir, f"{j['name']}_{i+1}.png"); pg.locator("canvas").screenshot(path=f, omit_background=True); out[j["name"]].append({"png": f, **lab})
            if err: raise RuntimeError(f"{j['name']}: {err}")
            pg.close()
        b.close()
    srv.shutdown(); json.dump(out, open(os.path.join(outdir, "render.json"), "w"), ensure_ascii=False, indent=1); return out
