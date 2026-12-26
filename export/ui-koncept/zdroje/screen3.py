import subprocess
D='/tmp/claude-0/-home-user-Narcis/ba15234f-a731-5aeb-99e4-8712868c2906/scratchpad'
ICON='/home/user/Narcis/brand/logo/png/profilovka-instagram.png'
F='<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Schibsted+Grotesk:wght@600;800&display=swap" rel="stylesheet"><style>body{margin:0}*{box-sizing:border-box}</style>'
INK='#1f1c1a'
sig='<svg width="34" height="22" viewBox="0 0 34 22">'+''.join(f'<rect x="{i*9}" y="{16-i*5}" width="6" height="{6+i*5}" rx="1.5" fill="{INK}"/>' for i in range(4))+'</svg>'
wifi=f'<svg width="30" height="22" viewBox="0 0 30 22"><path d="M15 20l4-4.5a6 6 0 00-8 0z" fill="{INK}"/><path d="M6 11a13 13 0 0118 0l-2.6 2.9a9 9 0 00-12.8 0z" fill="{INK}"/><path d="M1 5.6a20 20 0 0128 0L26.4 8.5a16 16 0 00-22.8 0z" fill="{INK}"/></svg>'
bat=f'<div style="display:flex;align-items:center;gap:3px"><div style="width:46px;height:22px;border:2px solid {INK}88;border-radius:7px;padding:2px"><div style="width:78%;height:100%;background:{INK};border-radius:4px"></div></div><div style="width:3px;height:8px;background:{INK}88;border-radius:0 2px 2px 0"></div></div>'
def nt(title,body,t,extra=''):
    return f'''<div style="background:rgba(251,248,243,.72);backdrop-filter:blur(30px);-webkit-backdrop-filter:blur(30px);border-radius:46px;padding:28px 30px;display:flex;gap:24px;{extra}">
<img src="{ICON}" style="width:84px;height:84px;border-radius:20px;flex:none">
<div style="flex:1;min-width:0"><div style="display:flex;justify-content:space-between;font-size:30px;font-weight:600;color:{INK}"><span>{title}</span><span style="font-weight:400;color:{INK}88;font-size:27px">{t}</span></div>
<div style="font-size:30px;line-height:1.3;color:{INK};margin-top:4px">{body}</div></div></div>'''
X,W=140,800
html=f'''<div style="width:760px;height:1713px;position:relative;overflow:hidden;font-family:Inter">
<div style="width:760px;height:1713px">
<div style="position:relative;width:100%;height:100%;border-radius:0;overflow:hidden;background:radial-gradient(110% 60% at 50% 0%,#f1e2cb 0%,#e6d0b1 55%,#dcc29f 100%)">
 <div style="position:absolute;top:9px;left:372px;transform:translateX(-50%);width:279px;height:84px;border-radius:40px;background:#000"></div>
 <div style="position:absolute;top:50px;right:62px;display:flex;gap:12px;align-items:center">{sig}{wifi}{bat}</div>
 <svg style="position:absolute;top:118px;left:50%;transform:translateX(-50%)" width="26" height="34" viewBox="0 0 26 34"><path d="M6 15V10a7 7 0 0114 0v5" stroke="{INK}" stroke-width="3.5" fill="none"/><rect x="1" y="14" width="24" height="19" rx="5" fill="{INK}"/></svg>
 <div style="position:absolute;top:166px;left:0;right:0;text-align:center;font-size:38px;font-weight:600;color:{INK}cc">pátek 18. prosince</div>
 <div style="position:absolute;top:200px;left:0;right:0;text-align:center;font-size:250px;font-weight:600;letter-spacing:-.03em;line-height:1;color:#1f1c1a">9:41</div>
 <div style="position:absolute;top:490px;left:60px;right:60px;padding:16px 30px;border-radius:34px;background:rgba(251,248,243,.45);backdrop-filter:blur(20px);color:{INK};display:flex;align-items:center;gap:28px">
   <svg width="40" height="36" viewBox="0 0 58 52"><path d="M25.5 4a4 4 0 017 0l23 40a4 4 0 01-3.5 6h-46A4 4 0 012.5 44z" fill="#a51c29"/><rect x="26.5" y="16" width="5" height="18" rx="2.5" fill="#fbf8f3"/><circle cx="29" cy="41" r="3.2" fill="#fbf8f3"/></svg><div style="font-size:34px"><span style="font-weight:600;opacity:.7">Štědrý den</span>&nbsp;&nbsp;<b style="font-weight:700">za 6 dní</b></div></div>
 <div style="position:absolute;bottom:250px;left:28px;right:28px">
   {nt('barber.by.kate','<b style="font-weight:600">Čerstvě na Vánoce</b><br>Ještě mám pár volných míst před Štědrým dnem. Napiš mi do DM.','teď','position:relative;z-index:1;box-shadow:0 10px 30px #1f1c1a1a')}
   {nt('barber.by.kate','<b style="font-weight:600">Věrnostní karta</b><br>Každý 6. střih u mě máš zdarma.','před 2 h','margin-top:-36px;padding-top:58px;transform:scale(.96);transform-origin:top center;position:relative;z-index:0;background:rgba(246,240,232,.66)')}
 </div>
<div style="position:absolute;bottom:90px;left:90px;width:104px;height:104px;border-radius:50%;background:rgba(251,248,243,.45);backdrop-filter:blur(20px);display:flex;align-items:center;justify-content:center"><svg width="34" height="46" viewBox="0 0 34 46"><path d="M5 3h24v8l-6 8v24H11V19l-6-8z" fill="none" stroke="#1f1c1a" stroke-width="3.5" stroke-linejoin="round"/></svg></div><div style="position:absolute;bottom:90px;right:90px;width:104px;height:104px;border-radius:50%;background:rgba(251,248,243,.45);backdrop-filter:blur(20px);display:flex;align-items:center;justify-content:center"><svg width="46" height="38" viewBox="0 0 46 38"><path d="M4 10h9l4-6h12l4 6h9v25H4z" fill="none" stroke="#1f1c1a" stroke-width="3.5" stroke-linejoin="round"/><circle cx="23" cy="21" r="8" fill="none" stroke="#1f1c1a" stroke-width="3.5"/></svg></div><div style="position:absolute;bottom:22px;left:50%;transform:translateX(-50%);width:270px;height:10px;border-radius:5px;background:#1f1c1a"></div></div></div></div>'''
open('foto/screen3.html','w').write(f'<!doctype html><meta charset="utf-8">{F}{html}')
subprocess.run(['node',f'{D}/feed/shot1.js',f'{D}/ui/foto/screen3.html',f'{D}/ui/foto/screen3.png','760','1713'],check=True)
