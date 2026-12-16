# Gera parceria-sales-rocket/index.html a partir do deck "Sales Coach · Parceria Sales Rocket"
# (https://claude.ai/artifact/JB5Up4sVJ3Z41VmhKBevbL). Baixe os arquivos do deck (project/deck.json,
# project/slides/*.html e as mídias /_blob) para a pasta SRC e rode: python3 parceria_sales_rocket.py
import json, re, os, shutil, html, glob
SRC = '/tmp/claude-0/-home-user-salescoach-site/75063972-f9b0-5434-a674-b8beb100adbc/scratchpad/artifact-files/8b138e36-3bcd-4826-852b-3bc58568ffe3'
OUT = '/home/user/salescoach-site/site-nexa-v2/parceria-sales-rocket'
os.makedirs(OUT + '/midia', exist_ok=True)
deck = json.load(open(SRC + '/project/deck.json'))
assets = {}
for f in glob.glob(SRC + '/*.*'):
    b = os.path.basename(f); aid, ext = b.split('.', 1)
    if re.fullmatch(r'[0-9a-f]{32}', aid):
        shutil.copy(f, f'{OUT}/midia/{b}'); assets[aid] = f'midia/{b}'

ICON = {  # traços no estilo Lucide (24x24)
 'GraduationCap': '<path d="M22 10 12 5 2 10l10 5 10-5Z"/><path d="M6 12v5c3 3 9 3 12 0v-5"/><path d="M22 10v6"/>',
 'Lightning': '<path d="M13 2 3 14h9l-1 8 10-12h-9l1-8Z"/>',
 'Chart': '<path d="M3 3v18h18"/><path d="M8 16v-5"/><path d="M13 16V8"/><path d="M18 16v-9"/>',
 'Users': '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/>',
 'Link': '<path d="M10 13a5 5 0 0 0 7.54.54l3-3a5 5 0 0 0-7.07-7.07l-1.72 1.71"/><path d="M14 11a5 5 0 0 0-7.54-.54l-3 3a5 5 0 0 0 7.07 7.07l1.71-1.71"/>',
 'Settings': '<circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.65 1.65 0 0 0 .33 1.82l.06.06a2 2 0 1 1-2.83 2.83l-.06-.06a1.65 1.65 0 0 0-1.82-.33 1.65 1.65 0 0 0-1 1.51V21a2 2 0 1 1-4 0v-.09a1.65 1.65 0 0 0-1-1.51 1.65 1.65 0 0 0-1.82.33l-.06.06a2 2 0 1 1-2.83-2.83l.06-.06a1.65 1.65 0 0 0 .33-1.82 1.65 1.65 0 0 0-1.51-1H3a2 2 0 1 1 0-4h.09a1.65 1.65 0 0 0 1.51-1 1.65 1.65 0 0 0-.33-1.82l-.06-.06a2 2 0 1 1 2.83-2.83l.06.06a1.65 1.65 0 0 0 1.82.33h0a1.65 1.65 0 0 0 1-1.51V3a2 2 0 1 1 4 0v.09a1.65 1.65 0 0 0 1 1.51h0a1.65 1.65 0 0 0 1.82-.33l.06-.06a2 2 0 1 1 2.83 2.83l-.06.06a1.65 1.65 0 0 0-.33 1.82v0a1.65 1.65 0 0 0 1.51 1H21a2 2 0 1 1 0 4h-.09a1.65 1.65 0 0 0-1.51 1Z"/>',
}
def icone(m):
    nome, est = m.group(1), m.group(2)
    p = ICON.get(nome, '<circle cx="12" cy="12" r="9"/>')
    return (f'<span class="ic" style="{est};display:grid;place-items:center">'
            f'<svg viewBox="0 0 24 24" width="60%" height="60%" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{p}</svg></span>')

def video(m):
    tag = m.group(0)
    src = re.search(r'src="([^"]+)"', tag).group(1); vid = re.search(r'data-video="([^"]+)"', tag).group(1)
    est = re.search(r'style="([^"]*)"', tag).group(1); alt = re.search(r'alt="([^"]*)"', tag)
    return f'<video src="{vid}" poster="{src}" autoplay muted loop playsinline aria-label="{alt.group(1) if alt else ""}" style="{est}"></video>'

def embed(m):
    est, corpo = m.group(1), m.group(2)
    return f'<iframe class="emb" title="Demonstração animada" loading="lazy" style="{est};border:0;background:transparent" srcdoc="{html.escape(corpo, quote=True)}"></iframe>'

slides = []
for sid in deck['order']:
    s = open(f"{SRC}/project/slides/{sid}.html").read()
    s = re.sub(r'<aside>.*?</aside>', '', s, flags=re.S)  # notas do apresentador ficam de fora
    s = re.sub(r'/_blob/([0-9a-f]{32})', lambda m: assets[m.group(1)], s)
    s = re.sub(r'<img[^>]*data-video="[^"]+"[^>]*>', video, s)
    s = re.sub(r'<x-icon name="([A-Za-z]+)" style="([^"]*)"></x-icon>', icone, s)
    s = re.sub(r'<x-embed[^>]*style="([^"]*)"[^>]*>(.*?)</x-embed>', embed, s, flags=re.S)
    s = re.sub(r' data-(build-in|transition)="[^"]*"', '', s)
    slides.append(f'<div class="quadro"><div class="palco">{s.strip()}</div></div>')

fonts = '&'.join(f"family={v['family'].replace(' ', '+')}:wght@300..700" if 'Mono' not in v['family'] else 'family=JetBrains+Mono:wght@400;500' for v in deck['faces'].values())
pagina = f'''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>{html.escape(deck['title'])}</title>
<link rel="icon" href="/favicon.svg">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?{fonts}&display=swap">
<style>
:root {{ color-scheme: dark; }}
* {{ box-sizing: border-box; }}
html, body {{ margin: 0; background: #0b0c0a; }}
.deck {{ max-width: 1280px; margin: 0 auto; padding: 24px 16px 64px; display: flex; flex-direction: column; gap: 24px; }}
.quadro {{ position: relative; width: 100%; aspect-ratio: 16 / 9; overflow: hidden; border-radius: 14px; box-shadow: 0 20px 60px rgba(0,0,0,.45); }}
.palco {{ position: absolute; left: 0; top: 0; width: 1920px; height: 1080px; transform-origin: 0 0; }}
.palco > section {{ position: relative; width: 1920px; height: 1080px; overflow: hidden; box-sizing: border-box; }}
.palco section * {{ margin: 0; box-sizing: border-box; }}
.palco section div {{ position: relative; }}
.palco section h1, .palco section h2, .palco section h3 {{ font-weight: inherit; }}
.palco section svg {{ display: block; }}
@media (max-width: 640px) {{ .deck {{ padding: 12px 8px 40px; gap: 12px; }} .quadro {{ border-radius: 8px; }} }}
</style>
</head>
<body>
<main class="deck">
{chr(10).join(slides)}
</main>
<script>
(function () {{
  var palcos = document.querySelectorAll('.palco');
  function ajusta() {{ palcos.forEach(function (p) {{ p.style.transform = 'scale(' + (p.parentNode.clientWidth / 1920) + ')'; }}); }}
  ajusta(); window.addEventListener('resize', ajusta);
}})();
</script>
</body>
</html>
'''
open(OUT + '/index.html', 'w').write(pagina)
print(len(slides), 'slides;', len(assets), 'midias')
