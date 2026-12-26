import subprocess,os
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__));OUT=os.path.dirname(H)
F='<link href="https://fonts.googleapis.com/css2?family=Schibsted+Grotesk:wght@400;500;600;700;800&family=Instrument+Serif:ital@1&display=swap" rel="stylesheet"><style>body{margin:0}*{box-sizing:border-box}</style>'
INK='#1f1c1a';CR='#f3ece2';RED='#a51c29'
ICON='/home/user/Narcis/brand/logo/png/profilovka-instagram.png'
def on(t,s=84): return f'<div style="align-self:flex-start;max-width:800px;background:#fffcf7;border-radius:56px 56px 56px 14px;padding:40px 52px;font-size:{s}px;font-weight:600;line-height:1.14;letter-spacing:-.02em;box-shadow:0 10px 34px #1f1c1a14">{t}</div>'
def ona(t,s=84): return f'<div style="align-self:flex-end;max-width:800px;background:{RED};color:{CR};border-radius:56px 56px 14px 56px;padding:40px 52px;font-size:{s}px;font-weight:600;line-height:1.14;letter-spacing:-.02em">{t}</div>'
dots=f'<div style="align-self:flex-end;background:{RED};border-radius:56px 56px 14px 56px;padding:46px 52px;display:flex;gap:18px">'+''.join(f'<i style="width:26px;height:26px;border-radius:50%;background:{CR};opacity:{o}"></i>' for o in (1,.65,.35))+'</div>'
bar=f'<div style="position:absolute;top:0;left:0;right:0;height:170px;background:#fbf6ee;border-bottom:2px solid #1f1c1a12;display:flex;align-items:center;gap:26px;padding:0 90px"><img src="{ICON}" style="width:92px;height:92px;border-radius:50%"><div><div style="font-size:36px;font-weight:800;line-height:1.2">barber.by.kate</div><div style="font-size:27px;font-weight:500;opacity:.55">V křesle</div></div></div>'
def slide(inner,just='center'): return f'{bar}<div style="position:absolute;top:170px;left:90px;right:90px;bottom:0;padding:70px 0 100px;display:flex;flex-direction:column;justify-content:{just};gap:34px">{inner}</div>'
S=[
slide(f'<div style="font-family:\'Instrument Serif\';font-style:italic;font-size:150px;line-height:.98;margin-bottom:60px">Věty, které zná každý barber</div>'+on('Jen trochu<br>zkrátit.')+dots),
slide(on('Jen trochu<br>zkrátit.')+ona('Centimetr,<br>nebo pět?')),
slide(on('Jako minule.')+ona('Minule jsi<br>byl jinde.')),
slide(on('Na stranách<br>nakrátko.')+ona('Nakrátko jako<br>trojka, nebo až<br>na kůži?')),
slide(on('Udělej to,<br>jak myslíš.')+dots+ona('Tak si o tom<br>nejdřív<br>popovídáme.')),
slide(on('A jak ti to<br>mám teda říct?')+ona('Ukaž mi fotku.<br>Zbytek doladíme<br>spolu.')),
]
ims=[]
for i,b in enumerate(S,1):
    p=f'{H}/s.html';open(p,'w').write(f'<!doctype html><meta charset="utf-8">{F}<div style="width:1080px;height:1350px;position:relative;overflow:hidden;background:#e6d0b1;color:{INK};font-family:\'Schibsted Grotesk\'">{b}</div>')
    o=f'{OUT}/vety-v-kresle-{i}.png';subprocess.run(['node',f'{H}/shot.js',p,o,'1080','1350'],check=True);ims.append(Image.open(o).convert('RGB').resize((540,675)))
os.remove(p)
c=Image.new('RGB',(1660,1370),'#fff')
for k,im in enumerate(ims): c.paste(im,((k%3)*560,(k//3)*695))
c.save(f'{OUT}/vety-v-kresle-prehled.jpg',quality=92)
