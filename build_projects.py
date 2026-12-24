import base64, html, json, pathlib, re, textwrap

START, END = "<!--PROJECTS:START-->", "<!--PROJECTS:END-->"

def card(p):
    esc = html.escape
    lines = textwrap.wrap(p["description"], 48)
    if len(lines) > 3:
        lines = lines[:3]
        lines[2] = lines[2][:45] + "..."
    desc = "".join(f'<text x="28" y="{92 + i * 22}" font-size="14" fill="#93b8a9">{esc(t)}</text>' for i, t in enumerate(lines))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="420" height="210" viewBox="0 0 420 210">
<style>text{{font-family:'Hind Siliguri','Noto Sans Bengali',Vrinda,'Segoe UI',sans-serif}}.r{{stroke-dasharray:18 82;animation:r 6s linear infinite}}@keyframes r{{to{{stroke-dashoffset:-100}}}}@media (prefers-reduced-motion:reduce){{.r{{animation:none}}}}</style>
<rect x="2" y="2" width="416" height="206" rx="16" fill="#08231a" stroke="#14503a"/>
<rect class="r" x="2" y="2" width="416" height="206" rx="16" pathLength="100" fill="none" stroke="#34d399" stroke-width="2"/>
<text x="28" y="52" font-size="21" font-weight="600" fill="#d1fae5">{esc(p["name"][:32])}</text>
{desc}
<text x="28" y="180" font-size="13" fill="#34d399">{esc(p["tech"][:50])}</text>
</svg>
'''

projects = json.loads(pathlib.Path("projects.json").read_text(encoding="utf-8"))
out = pathlib.Path("projects")
out.mkdir(exist_ok=True)
for old in out.glob("project-*.svg"):
    old.unlink()

items = []
for i, p in enumerate(projects, 1):
    (out / f"project-{i}.svg").write_text(card(p), encoding="utf-8")
    items.append(f'<a href="{html.escape(p["link"])}"><img width="49%" src="./projects/project-{i}.svg" alt="{html.escape(p["name"])}" /></a>')

block = START + '\n<p align="center">\n' + "\n".join(items) + "\n</p>\n" + END
readme = pathlib.Path("README.md")
text = readme.read_text(encoding="utf-8")
if START not in text or END not in text:
    raise SystemExit("README.md is missing the PROJECTS markers")
readme.write_text(re.sub(re.escape(START) + ".*?" + re.escape(END), lambda m: block, text, flags=re.S), encoding="utf-8")


def hero():
    inner = '<circle cx="170" cy="190" r="108" fill="#08231a"/><text x="170" y="202" text-anchor="middle" font-size="34" fill="#34d399">ছবি</text>'
    for f in sorted(pathlib.Path(".").iterdir()):
        if f.stem.lower() == "photo" and f.suffix.lower() in (".jpg", ".jpeg", ".png", ".webp"):
            kind = "jpeg" if f.suffix.lower() in (".jpg", ".jpeg") else f.suffix.lower()[1:]
            data = base64.b64encode(f.read_bytes()).decode()
            inner = f'<image href="data:image/{kind};base64,{data}" x="62" y="82" width="216" height="216" preserveAspectRatio="xMidYMid slice" clip-path="url(#c)"/>'
            break
    roles = ["সাবেক অভিনয়শিল্পী ও পরিচালক", "অনলাইন অ্যাক্টিভিস্ট", "মোটিভেশনাল স্পিকার", "ওয়েবসাইট ও অ্যাপ ডেভেলপার"]
    rows = "".join(f'<g class="in" style="animation-delay:{.5 + i * .25}s"><path d="M346 {206 + i * 36}l6 6-6 6-6-6z" fill="#34d399"/><text x="366" y="{218 + i * 36}" font-size="19" fill="#f0fdf7">{t}</text></g>' for i, t in enumerate(roles))
    pathlib.Path("hero.svg").write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" width="850" height="380" viewBox="0 0 850 380" role="img" aria-label="শাকিল আহমেদ তাজিম">
<style>text{{font-family:'Hind Siliguri','Noto Sans Bengali',Vrinda,'Segoe UI',sans-serif}}.s{{transform-origin:170px 190px;animation:s 12s linear infinite}}.r{{animation-duration:26s;animation-direction:reverse}}@keyframes s{{to{{transform:rotate(360deg)}}}}.in{{animation:in 1s ease-out both}}@keyframes in{{from{{opacity:0;transform:translateY(14px)}}}}.g{{animation:g 4s ease-in-out infinite alternate}}@keyframes g{{from{{opacity:.35}}}}@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>
<defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#03140f"/><stop offset=".55" stop-color="#072f22"/><stop offset="1" stop-color="#03140f"/></linearGradient><radialGradient id="w"><stop offset="0" stop-color="#34d399" stop-opacity=".35"/><stop offset="1" stop-color="#34d399" stop-opacity="0"/></radialGradient><clipPath id="c"><circle cx="170" cy="190" r="108"/></clipPath></defs>
<rect x="1" y="1" width="848" height="378" rx="22" fill="url(#bg)" stroke="#14704f"/>
<circle class="g" cx="170" cy="190" r="168" fill="url(#w)"/>
{inner}
<circle cx="170" cy="190" r="109" fill="none" stroke="#d1fae5" stroke-width="2"/>
<circle class="s" cx="170" cy="190" r="121" fill="none" stroke="#34d399" stroke-width="5" stroke-linecap="round" stroke-dasharray="170 83"/>
<circle class="s r" cx="170" cy="190" r="134" fill="none" stroke="#0f9f6e" stroke-width="2" stroke-dasharray="3 12"/>
<g class="in"><text x="340" y="88" font-size="16" fill="#93b8a9">আসসালামু আলাইকুম, আমি</text></g>
<g class="in" style="animation-delay:.25s"><text x="338" y="146" font-size="40" font-weight="700" fill="#6ee7b7">শাকিল আহমেদ তাজিম</text><rect x="340" y="168" width="90" height="4" rx="2" fill="#34d399"/></g>
{rows}
</svg>
''', encoding="utf-8")

hero()
