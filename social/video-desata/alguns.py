import sys,os,filme as F; esc,am=int(sys.argv[1]),int(sys.argv[2]); fs=[F.chave(int(x)) for x in sys.argv[3].split(',')]; os.makedirs(f'{F.D}/q{esc}',exist_ok=True)
for f in fs[int(sys.argv[4])::4]: F.desenha(f,esc,am,f'{F.D}/q{esc}/{f:04d}.png')
