import subprocess
D='/tmp/claude-0/-home-user-Narcis/ba15234f-a731-5aeb-99e4-8712868c2906/scratchpad'
F='<link href="https://fonts.googleapis.com/css2?family=Schibsted+Grotesk:wght@400;500;600;700;800;900&family=Instrument+Serif:ital@1&display=swap" rel="stylesheet"><style>body{margin:0}*{box-sizing:border-box}</style>'
ICON='/home/user/Narcis/brand/logo/png/profilovka-instagram.png'
LAB="font-size:22px;font-weight:800;letter-spacing:.24em"
def page(bg,ink,inner): return f'<div style="width:1080px;height:1350px;position:relative;overflow:hidden;background:{bg};color:{ink};font-family:\'Schibsted Grotesk\'">{inner}</div>'
P={}
# A: lock screen notification
notif=lambda op,scale,top,title,body,t: f'''<div style="position:absolute;left:{90+(1-scale)*450}px;width:{900*scale}px;top:{top}px;opacity:{op};background:#fbf8f3;border-radius:44px;padding:34px 38px;box-shadow:0 18px 50px #1f1c1a1f,0 2px 6px #1f1c1a14;display:flex;gap:28px">
<img src="{ICON}" style="width:96px;height:96px;border-radius:24px;flex:none">
<div style="flex:1"><div style="display:flex;justify-content:space-between;font-size:28px;color:#1f1c1a99;font-weight:600"><span>barber.by.kate</span><span>{t}</span></div>
<div style="font-size:38px;font-weight:800;margin-top:6px">{title}</div><div style="font-size:34px;line-height:1.35;margin-top:6px;color:#1f1c1acc">{body}</div></div></div>'''
P['a-notifikace']=page('#f3ece2','#1f1c1a',f'''
<div style="position:absolute;top:190px;left:0;right:0;text-align:center;font-size:34px;font-weight:600;opacity:.6">pátek 18. prosince</div>
<div style="position:absolute;top:240px;left:0;right:0;text-align:center;font-family:'Instrument Serif';font-style:italic;font-size:250px;line-height:1;color:#a51c29">6 dní</div>
<div style="position:absolute;top:510px;left:0;right:0;text-align:center;font-size:34px;font-weight:600;opacity:.6">do Štědrého dne</div>
{notif(1,1,720,'Čerstvě na Vánoce','Ještě mám pár volných míst před Štědrým dnem. Napiš mi do DM.','teď')}
{notif(1,1,1005,'Věrnostní karta','Každý 6. střih u mě máš zdarma.','před 2 h')}
<div style="position:absolute;bottom:70px;left:420px;width:240px;height:10px;border-radius:5px;background:#1f1c1a"></div>''')
# B: search
row=lambda n,t: f'<div style="display:flex;align-items:center;gap:30px;padding:34px 0;border-top:2px solid #1f1c1a14"><div style="width:64px;height:64px;border-radius:50%;background:#a51c29;color:#f3ece2;font-weight:800;font-size:32px;display:flex;align-items:center;justify-content:center;flex:none">{n}</div><div style="flex:1;font-size:38px;font-weight:700">{t}</div><svg width="22" height="38" viewBox="0 0 22 38"><path d="M3 3l16 16L3 35" stroke="#1f1c1a66" stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg></div>'
P['b-hledani']=page('#e6d0b1','#1f1c1a',f'''
<div style="position:absolute;top:96px;left:0;right:0;text-align:center;{LAB};opacity:.55">TIPY OD KÁTI</div>
<div style="position:absolute;top:200px;left:0;right:0;text-align:center;font-family:'Instrument Serif';font-style:italic;font-size:170px;line-height:1;color:#a51c29">Před Vánoci</div>
<div style="position:absolute;top:470px;left:90px;right:90px;background:#fbf8f3;border-radius:48px;box-shadow:0 18px 50px #1f1c1a24;overflow:hidden">
<div style="display:flex;align-items:center;gap:26px;padding:36px 44px;font-size:40px;font-weight:600"><svg width="44" height="44" viewBox="0 0 44 44"><circle cx="19" cy="19" r="14" stroke="#1f1c1a" stroke-width="5" fill="none"/><path d="M30 30l10 10" stroke="#1f1c1a" stroke-width="5" stroke-linecap="round"/></svg>
<span>jak vydrží účes přes svátky</span><span style="width:4px;height:50px;background:#a51c29;margin-left:-18px"></span></div>
<div style="padding:0 44px 10px">{row(1,'Kdy se ostříhat')}{row(2,'Jak vlasy vysušit')}{row(3,'Kolik dát produktu')}</div></div>
<div style="position:absolute;bottom:96px;left:0;right:0;text-align:center;font-size:26px;font-weight:600;opacity:.55">Posuň dál</div>''')
# C: loyalty card
st=lambda i: (f'<div style="width:118px;height:118px;border-radius:50%;background:#e0525c;display:flex;align-items:center;justify-content:center"><svg width="54" height="54" viewBox="0 0 54 54"><path d="M10 28l11 11 23-24" stroke="#1f1c1a" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg></div>' if i==0 else
 f'<div style="width:118px;height:118px;border-radius:50%;border:3px {"solid #e0525c" if i==5 else "dashed #f3ece255"};display:flex;align-items:center;justify-content:center;font-size:{19 if i==5 else 34}px;letter-spacing:{".04em" if i==5 else "0"};font-weight:800;color:{"#e0525c" if i==5 else "#f3ece255"}">{"ZDARMA" if i==5 else i+1}</div>')
P['c-vernost']=page('#1f1c1a','#f3ece2',f'''
<div style="position:absolute;top:96px;left:0;right:0;text-align:center;{LAB};opacity:.55">VĚRNOSTNÍ KARTA</div>
<div style="position:absolute;top:200px;left:0;right:0;text-align:center;font-family:'Instrument Serif';font-style:italic;font-size:170px;line-height:1;color:#e0525c">Šestý zdarma</div>
<div style="position:absolute;top:480px;left:90px;right:90px;background:#2b2724;border-radius:48px;padding:56px 60px;box-shadow:0 24px 60px #0008">
<div style="display:flex;justify-content:space-between;align-items:center"><div style="display:flex;align-items:center;gap:22px"><img src="{ICON}" style="width:72px;height:72px;border-radius:50%"><div><div style="font-size:34px;font-weight:800">barber.by.kate</div><div style="font-size:26px;opacity:.55">Vlassalon, Prostějov</div></div></div><div style="font-size:30px;font-weight:800;color:#e0525c">1 / 6</div></div>
<div style="height:10px;border-radius:5px;background:#f3ece21a;margin:48px 0"><div style="width:16.6%;height:100%;border-radius:5px;background:#e0525c"></div></div>
<div style="display:grid;grid-template-columns:repeat(3,118px);justify-content:space-between;row-gap:40px">{''.join(st(i) for i in range(6))}</div>
<div style="font-size:30px;line-height:1.4;opacity:.7;margin-top:50px">První razítko dostaneš hned při první návštěvě.</div></div>''')
for n,b in P.items():
    open(f'{n}.html','w').write(f'<!doctype html><meta charset="utf-8">{F}{b}')
    subprocess.run(['node',f'{D}/feed/shot1.js',f'{D}/ui/{n}.html',f'{D}/ui/{n}.png'],check=True)
from PIL import Image
ims=[Image.open(f'{D}/ui/{n}.png').resize((540,675)) for n in P]
c=Image.new('RGB',(1640,675),'#ffffff');[c.paste(im,(i*550,0)) for i,im in enumerate(ims)];c.save(f'{D}/ui/prehled.jpg',quality=90)
