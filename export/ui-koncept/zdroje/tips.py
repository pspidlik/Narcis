import subprocess
D='/tmp/claude-0/-home-user-Narcis/ba15234f-a731-5aeb-99e4-8712868c2906/scratchpad'
F='<link href="https://fonts.googleapis.com/css2?family=Schibsted+Grotesk:wght@400;500;600;700;800;900&family=Instrument+Serif:ital@1&display=swap" rel="stylesheet"><style>body{margin:0}*{box-sizing:border-box}</style>'
ICON='/home/user/Narcis/brand/logo/png/profilovka-instagram.png'
LAB="font-size:22px;font-weight:800;letter-spacing:.24em"
INK='#1f1c1a'
def page(bg,ink,inner): return f'<div style="width:1080px;height:1350px;position:relative;overflow:hidden;background:{bg};color:{ink};font-family:\'Schibsted Grotesk\'">{inner}</div>'
mag=f'<svg width="36" height="36" viewBox="0 0 44 44"><circle cx="19" cy="19" r="14" stroke="{INK}" stroke-width="5" fill="none"/><path d="M30 30l10 10" stroke="{INK}" stroke-width="5" stroke-linecap="round"/></svg>'
back=f'<svg width="22" height="36" viewBox="0 0 22 38"><path d="M19 3L3 19l16 16" stroke="{INK}" stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>'
TIPS=[('Kdy se ostříhat','Ostříhej se 2–4&nbsp;dny před Štědrým dnem.','Střih potřebuje pár dní, než si sedne. Ostré kontury se zjemní a vlasy si zvyknou na nový tvar.'),
('Jak vlasy vysušit','Vlasy vysuš fénem, ne ručníkem.','Nahoře foukej proti směru růstu, po stranách dolů. Tvar pak drží i bez velkého množství produktu.'),
('Kolik dát produktu','Produktu stačí kousek velikosti hrášku.','Rozetři ho v dlaních dohladka a začni vzadu, ne nad čelem. Když je ho moc, vlasy se slepí a spadnou.')]
P={}
for i,(short,a,b) in enumerate(TIPS):
    dots=''.join(f'<div style="width:{40 if j==i else 14}px;height:14px;border-radius:7px;background:{"#a51c29" if j==i else INK+"33"}"></div>' for j in range(3))
    P[f'tip-{i+2}']=page('#f3ece2',INK,f'''
<div style="position:absolute;top:96px;left:90px;right:90px;display:flex;align-items:center;gap:26px;background:#fbf8f3;border-radius:40px;padding:26px 36px;box-shadow:0 10px 30px #1f1c1a14;font-size:32px;font-weight:600">{back}<span style="opacity:.55;flex:1">jak vydrží účes přes svátky</span>{mag}</div>
<div style="position:absolute;top:250px;left:90px;right:90px;bottom:120px;background:#fbf8f3;border-radius:48px;box-shadow:0 18px 50px #1f1c1a1f;padding:70px 70px">
 <div style="display:flex;align-items:center;gap:24px"><div style="width:76px;height:76px;border-radius:50%;background:#a51c29;color:#f3ece2;font-weight:800;font-size:38px;display:flex;align-items:center;justify-content:center">{i+1}</div><div style="{LAB};opacity:.55">{short.upper()}</div></div>
 <div style="margin-top:120px;font-size:86px;font-weight:800;line-height:1.08;letter-spacing:-.02em">{a}</div>
 <div style="margin-top:60px;font-size:46px;font-weight:500;line-height:1.45;opacity:.75">{b}</div>
 <div style="position:absolute;bottom:60px;left:70px;right:70px;display:flex;justify-content:space-between;align-items:center"><div style="display:flex;gap:10px">{dots}</div><div style="font-size:26px;font-weight:700;opacity:.5">Tip od Káti</div></div>
</div>''')
send='<svg width="40" height="40" viewBox="0 0 40 40"><path d="M5 20L35 6 27 35l-6-12z" fill="#f3ece2"/></svg>'
P['tip-5']=page(INK,'#f3ece2',f'''
<div style="position:absolute;top:330px;left:0;right:0;text-align:center;font-family:'Instrument Serif';font-style:italic;font-size:140px;line-height:1;color:#e0525c;white-space:nowrap">Ještě mám místo</div>
<div style="position:absolute;top:530px;left:0;right:0;text-align:center;font-size:42px;font-weight:600;line-height:1.4">Pár volných termínů před Štědrým dnem.</div>
<div style="position:absolute;top:740px;left:90px;right:90px;background:#2b2724;border-radius:48px;padding:34px 36px;box-shadow:0 24px 60px #0008">
 <div style="display:flex;align-items:center;gap:22px;padding-bottom:30px;border-bottom:2px solid #f3ece214"><img src="{ICON}" style="width:72px;height:72px;border-radius:50%"><div><div style="font-size:32px;font-weight:800">barber.by.kate</div><div style="font-size:25px;opacity:.55">Zpráva</div></div></div>
 <div style="display:flex;align-items:center;gap:20px;margin-top:30px"><div style="flex:1;border:2px solid #f3ece233;border-radius:40px;padding:24px 32px;font-size:32px;opacity:.6">Napiš mi do DM…</div><div style="width:84px;height:84px;border-radius:50%;background:#a51c29;display:flex;align-items:center;justify-content:center">{send}</div></div>
</div>
<img src="/home/user/Narcis/brand/logo/png/logo-na-vysku-inverzni.png" style="position:absolute;bottom:90px;left:460px;width:160px">''')
for n,b in P.items():
    open(f'{n}.html','w').write(f'<!doctype html><meta charset="utf-8">{F}{b}')
    subprocess.run(['node',f'{D}/feed/shot1.js',f'{D}/ui/{n}.html',f'{D}/ui/{n}.png'],check=True)
from PIL import Image
names=['lock','b-hledani','tip-2','tip-3','tip-4','tip-5']
ims=[Image.open(f'{D}/ui/{n}.png').resize((432,540)) for n in names]
c=Image.new('RGB',(432*3+20,540*2+10),'#fff')
for k,im in enumerate(ims): c.paste(im,((k%3)*442,(k//3)*550))
c.save(f'{D}/ui/prehled2.jpg',quality=90)
