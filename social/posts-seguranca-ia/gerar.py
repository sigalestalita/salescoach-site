"""Gera os posts únicos da série segurança + IA a partir de um modelo só.
python3 gerar.py  ->  01-rosto.html, 02-controle.html, 03-protege.html
Mesma estética do post "Sem IA. Invadido mesmo assim." (../post-seguranca-ia)."""
from pathlib import Path

POSTS = [
  dict(arq='01-rosto', titulo='O risco tem rosto.',
       l1='O risco tem', l1px=172, l1top=246,
       l2='Rosto.', l2px=372, l2top=420, l2left=58,
       img='rosto-fade.png', imgcss='left: 540px; top: 400px; width: 520px;',
       dadotop=985, frasetop=1162,
       num='62%', txt='das violações envolvem<br>uma pessoa: senha, clique,<br>ligação.', fonte='Verizon · DBIR 2026',
       frase='Por isso todo sistema da NEXA nasce com <b>acesso mínimo,<br>dupla verificação e registro de cada acesso.</b>'),
  dict(arq='02-controle', titulo='IA sem controle é o risco.',
       l1='IA sem', l1px=200, l1top=246,
       l2='Controle', l2px=262, l2top=440, l2left=56,
       img='chave-fade.png', imgcss='left: 640px; top: 236px; width: 300px;',
       dadotop=985, frasetop=1162,
       num='97%', txt='das empresas com incidente<br>envolvendo IA não tinham<br>controle de acesso à IA.', fonte='IBM · Cost of a Data Breach 2025',
       frase='O problema nunca foi usar IA. Na NEXA, a IA trabalha<br><b>com permissão, limite e registro.</b>'),
  dict(arq='03-protege', titulo='A IA também protege.',
       l1='A IA também', l1px=172, l1top=246,
       l2='Protege.', l2px=300, l2top=430, l2left=56,
       img='analista-fade.png', imgcss='left: 590px; top: 400px; width: 430px;',
       dadotop=985, frasetop=1162,
       num='US$ 1,9 mi', txt='a menos por vazamento<br>para quem usa IA na<br>segurança.', fonte='IBM · Cost of a Data Breach 2026',
       frase='Na NEXA, a IA monitora e acelera a resposta.<br><b>E gente de verdade cuida do resto.</b>'),
]

modelo = Path(__file__).with_name('modelo.html').read_text(encoding='utf-8')
for p in POSTS:
    html = modelo
    for k, v in p.items():
        html = html.replace('{{' + k + '}}', str(v))
    Path(__file__).with_name(p['arq'] + '.html').write_text(html, encoding='utf-8')
    print('ok', p['arq'])
