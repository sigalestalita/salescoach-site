"""Abre os arquivos do grupo guardados no Supabase (bucket privado wpp-arquivos).

1) python3 ler.py preparar <caminho> [...]   cria chaves de uso único e mostra o SQL (só com os hashes) para rodar no banco
2) python3 ler.py abrir                       baixa, transcreve áudio e vídeo, extrai texto e mostra o que olhar
Os arquivos ficam numa pasta temporária fora do repositório; apagar com: python3 ler.py limpar
"""
import hashlib, json, os, pathlib, re, secrets, shutil, subprocess as sp, sys, urllib.request
D = pathlib.Path(os.environ.get('NEXA_TMP', '/tmp')) / 'nexa-wpp-arquivos'; F = D / 'chaves.json'
URL = 'https://atzwinvlemkyttkrdumn.supabase.co/functions/v1/wpp-grupos'
AUDIO = {'ogg', 'oga', 'opus', 'mp3', 'm4a', 'aac', 'amr', 'wav', 'mpeg'}; VIDEO = {'mp4', 'mov', '3gp', '3gpp', 'webm', 'quicktime'}
IMAGEM = {'jpg', 'jpeg', 'png', 'gif', 'heic'}; OFFICE = {'docx', 'doc', 'odt', 'xlsx', 'xls', 'ods', 'pptx', 'ppt', 'odp', 'rtf'}

def roda(*c, t=100): return sp.run(c, capture_output=True, text=True, timeout=t)

def transcreve(p):
    v = pathlib.Path('/tmp/nexa-ouvir'); py = v / 'bin/python'
    if not py.exists(): roda(sys.executable, '-m', 'venv', str(v))
    if roda(str(py), '-c', 'import faster_whisper').returncode: roda(str(py), '-m', 'pip', 'install', '-q', 'faster-whisper', t=300)
    cod = ("import sys;from faster_whisper import WhisperModel as W;m=W('medium',device='cpu',compute_type='int8');"
           "s,i=m.transcribe(sys.argv[1],language='pt',vad_filter=True);print(' '.join(x.text.strip() for x in s) or '[sem fala]')")
    r = roda(str(py), '-c', cod, str(p), t=900); return r.stdout.strip() if r.returncode == 0 else 'ERRO na transcrição: ' + r.stderr[-300:]

def texto(p):
    ext = p.suffix[1:].lower()
    if ext in AUDIO: return 'TRANSCRIÇÃO: ' + transcreve(p)
    if ext in VIDEO:
        q = p.with_suffix(''); roda('ffmpeg', '-v', 'error', '-y', '-i', str(p), '-vf', 'fps=1/3,scale=640:-2', '-frames:v', '8', f'{q}-quadro-%02d.jpg')
        som = roda('ffprobe', '-v', 'error', '-select_streams', 'a', '-show_entries', 'stream=index', '-of', 'csv=p=0', str(p)).stdout.strip()
        return 'VÍDEO, olhar os quadros: ' + ' '.join(map(str, sorted(q.parent.glob(q.name + '-quadro-*.jpg')))) + '\nTRANSCRIÇÃO: ' + (transcreve(p) if som else '[sem som]')
    if ext == 'webp': roda('ffmpeg', '-v', 'error', '-y', '-i', str(p), str(p.with_suffix('.png'))); return f'IMAGEM, abrir: {p.with_suffix(".png")}'
    if ext in IMAGEM: return f'IMAGEM, abrir: {p}'
    if ext in OFFICE: roda('soffice', '--headless', '--convert-to', 'pdf', '--outdir', str(p.parent), str(p)); p = p.with_suffix('.pdf'); ext = 'pdf'
    if ext == 'pdf' and p.exists():
        t = roda('pdftotext', '-layout', str(p), '-').stdout.strip(); return f'PDF, abrir para ver o visual: {p}\nTEXTO:\n' + (t[:20000] or '[sem texto: é imagem, abrir o arquivo]')
    if ext in {'txt', 'csv', 'md', 'json', 'plain', 'vcf'}: return 'TEXTO:\n' + p.read_text(errors='replace')[:20000]
    return f'Formato .{ext} não aberto automaticamente: {p}'

def main():
    a = sys.argv[1:]
    if a[:1] == ['preparar'] and a[1:]:
        assert all(re.fullmatch(r'[0-9-]+/[\w-]+\.[a-z0-9]{1,8}', c) for c in a[1:]), 'caminho inválido'
        D.mkdir(mode=0o700, parents=True, exist_ok=True); k = {c: secrets.token_hex(32) for c in a[1:]}
        F.touch(mode=0o600); F.write_text(json.dumps(k))
        print('insert into public.wpp_leituras(token_hash, arquivo) values ' + ', '.join(f"('{hashlib.sha256(t.encode()).hexdigest()}', '{c}')" for c, t in k.items()) + ';')
    elif a == ['abrir']:
        for c, t in json.loads(F.read_text()).items():
            p = D / c.replace('/', '_'); print(f'\n=== {c}')
            try: p.write_bytes(urllib.request.urlopen(urllib.request.Request(URL, headers={'x-nexa-leitura': t}), timeout=60).read()); print(texto(p), flush=True)
            except Exception as e: print('ERRO:', e)
        F.unlink()
    elif a == ['limpar']: shutil.rmtree(D, ignore_errors=True)
    else: sys.exit(__doc__)
main()
