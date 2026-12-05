"""Nathan Traders Instagram post renderer.
Usage: python3 render.py posts.json OUT_DIR
posts.json: list of {"file": "2026-12-08.png", "kick": "...", "series": "optional red tag", "body": "<h1>..</h1><div class=orn>❦</div>...", "src": "optional source line"}
Body building blocks: h1 (2 short lines, <br>), <div class=orn>❦</div>, <div class=card><ul><li><b>..</b> ..</li></ul></div>,
<div class=grid><div class=cell><h3>..</h3><p><b>..</b> ..</p></div>x4</div>, <div class=note>.. <b>..</b></div>, <div class=lead>..</div>.
Tamil text: wrap in <span class=tm>..</span> or <div class=tamil>..</div> (FreeSerif + ss07 = modern letter forms for லை னை னா ணா றா ளை ணை).
Keep 3-5 bullets of max ~12 words. Render, then LOOK at every PNG to check nothing overlaps the footer.
"""
import subprocess, pathlib, shutil, sys, json
HERE = pathlib.Path(__file__).resolve().parent
G1, G2, G3 = "#1B5234", "#123A24", "#0A2716"
GOLD, GOLDL = "#D4AF5A", "#E7CB7E"
RED = "#D7191F"; CREAM = "#F7F0E1"; INK = "#22301F"

CSS = f"""
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;background:radial-gradient(ellipse at 50% 30%,{G1} 0%,{G2} 55%,{G3} 100%);font-family:'Poppins',sans-serif;color:#EFE6D2;position:relative;overflow:hidden}}
.tex{{position:absolute;inset:0;opacity:.07;background-image:repeating-linear-gradient(35deg,#fff 0 1px,transparent 1px 7px)}}
.frame{{position:absolute;inset:32px;border:2px solid {GOLD}}}
.frame:after{{content:'';position:absolute;inset:10px;border:1px solid {GOLD};opacity:.55}}
.logo{{position:absolute;top:70px;left:50%;margin-left:-72px;width:144px;height:144px;border-radius:50%;background:#fff;box-shadow:0 0 0 4px {GOLD}}}
.series{{position:absolute;top:96px;right:78px;background:{RED};color:#fff;font-weight:600;font-size:20px;letter-spacing:2px;padding:8px 18px;border-radius:4px}}
.wrap{{position:absolute;top:236px;bottom:200px;left:90px;right:90px;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center}}
.kick{{font-weight:600;font-size:24px;letter-spacing:6px;color:{GOLD};text-transform:uppercase}}
h1{{font-family:'Gelasio',serif;font-weight:700;font-size:72px;line-height:1.08;color:{GOLDL};margin-top:16px}}
.orn{{margin:24px 0 26px;color:{GOLD};font-size:26px}}
.orn:before,.orn:after{{content:'';display:inline-block;width:140px;height:2px;background:{GOLD};vertical-align:middle;margin:0 16px}}
.card{{background:{CREAM};color:{INK};border-radius:18px;padding:34px 44px;width:100%;text-align:left;box-shadow:0 6px 0 {GOLD}}}
.card b{{color:{RED}}}
.big{{font-family:'Anton';font-size:150px;line-height:1;color:{RED};text-align:center}}
.big small{{font-size:80px}}
.lead{{font-size:33px;line-height:1.4;font-weight:500}}
ul{{list-style:none}}
li{{font-size:33px;line-height:1.38;padding:12px 0 12px 56px;position:relative;font-weight:500}}
li:before{{content:'';position:absolute;left:0;top:21px;width:32px;height:32px;border-radius:50%;background:{GOLD};box-shadow:inset 0 0 0 8px {G2}}}
table{{border-collapse:collapse;width:100%;font-size:33px}}
th{{font-size:20px;letter-spacing:2px;color:#8A7A55;font-weight:600;padding-bottom:10px;text-transform:uppercase}}
td{{padding:15px 4px;border-top:1px solid #E2D6BC;font-weight:500}}
th:first-child,td:first-child{{text-align:left}} th:not(:first-child),td:not(:first-child){{text-align:right}}
td.up{{color:{RED};font-weight:700}}
.grid{{display:grid;grid-template-columns:1fr 1fr;gap:18px;width:100%}}
.cell{{background:{CREAM};color:{INK};border-radius:16px;padding:24px 26px;text-align:left;box-shadow:0 5px 0 {GOLD}}}
.cell h3{{font-family:'Gelasio';font-size:38px;color:{G2};margin-bottom:6px}}
.cell p{{font-size:29px;line-height:1.35}}
.cell p b{{color:{RED}}}
.note{{margin-top:22px;font-size:27px;color:#E9DFC6}}
.note b{{color:{GOLDL}}}
.foot{{position:absolute;left:0;right:0;bottom:60px;text-align:center}}
.ta{{font-family:'FreeSerif';font-feature-settings:"ss07" 1;font-size:29px;color:{GOLDL};margin-bottom:12px}}
.tm{{font-family:'FreeSerif';font-feature-settings:"ss07" 1}}
.tamil{{font-family:'FreeSerif';font-feature-settings:"ss07" 1;font-size:40px;line-height:1.35;color:{GOLDL};margin-top:14px}}
.bar{{font-size:21px;letter-spacing:1.5px;color:#CDBF98}}
.bar span{{color:{GOLD};margin:0 12px}}
.src{{font-size:15px;color:#A99B76;margin-top:10px}}
"""

def page(p):
    series = f"<div class=series>{p['series']}</div>" if p.get('series') else ""
    return f"""<!doctype html><html><head><meta charset=utf-8><style>{CSS}</style></head><body>
<div class=tex></div><div class=frame></div><img class=logo src="logo.png">{series}
<div class=wrap><div class=kick>{p['kick']}</div>{p['body']}</div>
<div class=foot><div class=ta>நல்ல அரிசி. நல்ல சாப்பாடு.</div>
<div class=bar>{p.get('bar','RICE EXPERTS SINCE 1972<span>|</span>300+ VARIETIES<span>|</span>www.nathantraders.in')}</div>
<div class=src>{p.get('src','')}</div></div></body></html>"""


def main():
    posts = json.load(open(sys.argv[1])); out = pathlib.Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
    tmp = pathlib.Path("/tmp/nathan_render"); tmp.mkdir(exist_ok=True); shutil.copy(HERE/"logo.png", tmp/"logo.png")
    chrome = shutil.which("google-chrome") or shutil.which("chromium") or "google-chrome"
    for p in posts:
        h = tmp/(p["file"]+".html"); h.write_text(page(p))
        subprocess.run([chrome,"--headless=new","--no-sandbox","--disable-gpu","--hide-scrollbars",
            f"--screenshot={out/p['file']}","--window-size=1080,1350",f"file://{h}"],capture_output=True,timeout=90)
        print("rendered", out/p["file"])
if __name__ == "__main__": main()
