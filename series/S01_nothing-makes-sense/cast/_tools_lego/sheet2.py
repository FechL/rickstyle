import sys, os, json
from PIL import Image, ImageDraw, ImageFont
src, dst = sys.argv[1], sys.argv[2]
def font(sz):
    for p in ['/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf','/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf']:
        if os.path.exists(p): return ImageFont.truetype(p,sz)
    return ImageFont.load_default()
LAB={'netral':'NETRAL','marah':'MARAH','menangis':'MENANGIS','senyum':'SENYUM','panik':'PANIK','kedip':'KEDIP'}
def make(key):
    js=json.load(open(f'{src}/{key}.json')); W,H=2900,1420
    bg=Image.new('RGB',(W,H)); d=ImageDraw.Draw(bg)
    for y in range(H):
        c=int(22+18*y/H); d.line([(0,y),(W,y)],fill=(c,c+6,c+16))
    d.text((60,36),js['title'],font=font(60),fill=(240,240,240))
    x=20
    for name,lab in (('depan','DEPAN'),('samping','SAMPING'),('belakang','BELAKANG')):
        im=Image.open(f'{src}/{key}_{name}.png').convert('RGBA'); bg.paste(im,(x,150),im)
        t=d.textlength(lab,font=font(40)); d.text((x+350-t/2,1250),lab,font=font(40),fill=(235,235,235)); x+=640
    for i,k in enumerate(['netral','marah','menangis','senyum','panik','kedip']):
        p=f'{src}/{key}_wajah_{k}.png'
        if not os.path.exists(p): continue
        im=Image.open(p).convert('RGBA').resize((370,370)); bx=1990+(i%2)*430; y=150+(i//2)*420
        d.rectangle([bx-4,y-4,bx+374,y+374],outline=(120,130,150),width=3); bg.paste(im,(bx,y),im)
        t=d.textlength(LAB[k],font=font(30)); d.text((bx+185-t/2,y+382),LAB[k],font=font(30),fill=(235,235,235))
    bg.save(f'{dst}/{key}_sheet.jpg',quality=92)
if __name__=='__main__':
    os.makedirs(dst,exist_ok=True)
    for f in sorted(os.listdir(src)):
        if f.endswith('.json') and os.path.exists(f'{src}/{f[:-5]}_wajah_kedip.png'): make(f[:-5])
