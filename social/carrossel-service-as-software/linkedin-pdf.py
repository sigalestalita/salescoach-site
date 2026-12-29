"""PDF do carrossel para o LinkedIn: capa = estático B, depois os cards 2 a 6.

Cada página tem o tamanho exato da arte (1080 × 1350) e leva o JPG original
sem recompressão, então não sobra faixa branca nem perde qualidade.
python3 linkedin-pdf.py → out/nexa-service-as-software-linkedin.pdf
"""
import os, struct

AQUI = os.path.dirname(os.path.abspath(__file__))
PAGINAS = ['estatico-foto-b', 'carrossel-02', 'carrossel-03', 'carrossel-04', 'carrossel-05', 'carrossel-06']


def tamanho_jpg(dados):
    i = 2
    while i < len(dados):
        marca, comp = dados[i + 1], struct.unpack('>H', dados[i + 2:i + 4])[0]
        if marca in (0xC0, 0xC1, 0xC2):
            h, w = struct.unpack('>HH', dados[i + 5:i + 9])
            return w, h
        i += 2 + comp
    raise ValueError('JPG sem tamanho')


objs = []
def add(b):
    objs.append(b)
    return len(objs)

paginas = []
catalogo = add(b'')  # preenchido no fim
arvore = add(b'')
for nome in PAGINAS:
    dados = open(os.path.join(AQUI, 'out', nome + '.jpg'), 'rb').read()
    w, h = tamanho_jpg(dados)
    img = add(b'<< /Type /XObject /Subtype /Image /Width %d /Height %d /ColorSpace /DeviceRGB /BitsPerComponent 8 /Filter /DCTDecode /Length %d >>\nstream\n' % (w, h, len(dados)) + dados + b'\nendstream')
    pw, ph = (w // 2, h // 2) if w > 1500 else (w, h)  # arte em 2x numa página de 1080 de largura
    conteudo = b'q %d 0 0 %d 0 0 cm /Im Do Q' % (pw, ph)
    c = add(b'<< /Length %d >>\nstream\n' % len(conteudo) + conteudo + b'\nendstream')
    paginas.append(add(b'<< /Type /Page /Parent %d 0 R /MediaBox [0 0 %d %d] /Resources << /XObject << /Im %d 0 R >> >> /Contents %d 0 R >>' % (arvore, pw, ph, img, c)))
objs[catalogo - 1] = b'<< /Type /Catalog /Pages %d 0 R >>' % arvore
objs[arvore - 1] = b'<< /Type /Pages /Kids [%s] /Count %d >>' % (b' '.join(b'%d 0 R' % p for p in paginas), len(paginas))

saida = bytearray(b'%PDF-1.4\n%\xe2\xe3\xcf\xd3\n')
pos = []
for n, o in enumerate(objs, 1):
    pos.append(len(saida))
    saida += b'%d 0 obj\n' % n + o + b'\nendobj\n'
xref = len(saida)
saida += b'xref\n0 %d\n0000000000 65535 f \n' % (len(objs) + 1)
for p in pos:
    saida += b'%010d 00000 n \n' % p
saida += b'trailer\n<< /Size %d /Root %d 0 R >>\nstartxref\n%d\n%%%%EOF\n' % (len(objs) + 1, catalogo, xref)
open(os.path.join(AQUI, 'out', 'nexa-service-as-software-linkedin.pdf'), 'wb').write(saida)
print(len(paginas), 'páginas')
