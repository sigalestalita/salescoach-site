import sys,os; from PIL import Image,ImageDraw
D=os.environ.get('D','/tmp/claude-0/desata'); esc=sys.argv[1]; fs=[int(x) for x in sys.argv[3].split(',')]; import filme
W,H=270,480; c=int(sys.argv[4]) if len(sys.argv)>4 else 8; S=Image.new('RGB',(W*c,H*((len(fs)+c-1)//c)))
for i,f in enumerate(fs):
    a=f'{D}/q{esc}/{filme.chave(f):04d}.png'
    if os.path.exists(a):
        im=Image.open(a).convert('RGB').resize((W,H)); d=ImageDraw.Draw(im); d.rectangle([0,71,W-1,409],outline=(255,0,90)); d.text((4,4),str(f),fill=(255,0,90)); S.paste(im,(i%c*W,i//c*H))
S.save(sys.argv[2])
