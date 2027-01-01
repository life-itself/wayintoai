"""Draw the "Machines taking over" timeline for ref/moc-history-of-ai-doom.md.

Run from an empty folder: python3 <repo>/scripts/timeline/timeline.py
Writes wide2.html (left to right, 2000x1125, for the site on laptops) and
tall2.html (top-down, 1080x1350, for phones and social). Screenshot each with
headless Chrome at that window size (tall at --force-device-scale-factor=2).
Give a changed image a new filename in assets/: old ones stay cached.
"""
import re
from pathlib import Path
doc=open(Path(__file__).resolve().parents[2]/'docs/numbers-and-charts.md').read()
mark=re.search(r'<g id="wayintoai".*?</g>',doc,re.S).group(0)
E=[(1863,'Samuel Butler','“We are ourselves creating our own successors.”'),
(1872,'Samuel Butler, <i>Erewhon</i>','A country destroys its newer machines, for fear they will develop minds.'),
(1920,'Karel Čapek, <i>R.U.R.</i>','The play that gave us the word “robot”. The robots wipe out humanity.'),
(1951,'Alan Turing','“We should have to expect the machines to take control.”'),
(1960,'Norbert Wiener','“We had better be quite sure that the purpose put into the machine is the purpose which we really desire.”'),
(1965,'I. J. Good','The “intelligence explosion”: machines that design better machines.'),
(1993,'Vernor Vinge','“Shortly after, the human era will be ended.”'),
(2008,'Steve Omohundro','Almost any goal gives an AI reasons to protect itself.'),
(2014,'Nick Bostrom','<i>Superintelligence</i> takes the argument to a wide audience.'),
(2023,'Hinton, Bengio and AI company leaders','“Mitigating the risk of extinction from AI should be a global priority…”')]
css='''@import url("https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500&family=Newsreader:ital,opsz,wght@0,6..72,400;0,6..72,500;1,6..72,400&display=block");
*{margin:0;box-sizing:border-box}body{background:#fbfbf9;color:#1b1b1d;font-family:Newsreader,serif;position:relative;overflow:hidden}
.a{position:absolute}h1{font-weight:400;letter-spacing:-.022em;line-height:1.02}.m{font-family:"IBM Plex Mono",monospace;color:#5f5f66}
.y{font-family:"IBM Plex Mono",monospace;color:#2140c4;font-weight:500}.q{line-height:1.2;text-wrap:balance}.n{font-family:"IBM Plex Mono",monospace;color:#5f5f66;line-height:1.35}
.dot{border-radius:50%;background:#2140c4}.tm{fill:#5f5f66}'''
def page(name,w,h,body): open(name,'w').write(f'<!doctype html><meta charset=utf-8><style>{css}body{{width:{w}px;height:{h}px}}</style>{body}')
def logo(x,y,s): return f'<svg class=a style="left:{x}px;top:{y}px" width="{130*s}" height="{20*s}" viewBox="0 0 130 20">{mark.replace("translate(X Y)","translate(0 0)")}</svg>'
# left to right
W,H=2000,1125; cy=630; L=90; s=22; G=190
gaps={1872:48,1920:31,1965:28,1993:15}
ys=[e[0] for e in E]; X={1863:L}
for a,b_ in zip(ys,ys[1:]): X[b_]=X[a]+(G if a in gaps else (b_-a)*s)
ln=lambda x1,x2:f'<div class=a style="left:{x1}px;top:{cy-1.5}px;width:{x2-x1}px;height:3px;background:#1b1b1d"></div>'
b=f'<h1 class=a style="left:82px;top:64px;font-size:112px;white-space:nowrap">Machines taking over</h1><p class="a m" style="left:89px;top:200px;font-size:29px">160 years of the same worry</p>'
for a,c in zip(ys,ys[1:]):
    x1,x2=X[a],X[c]
    if a in gaps:
        m=(x1+x2)/2; h=36
        b+=ln(x1,m-h)+ln(m+h,x2)
        b+=f'<svg class=a style="left:{m-h}px;top:{cy-22}px" width="{2*h}" height="44" viewBox="0 0 {2*h} 44"><polyline points="0,22 9,4 27,40 45,4 63,40 72,22" fill="none" stroke="#1b1b1d" stroke-width="3" stroke-linejoin="miter"/></svg>'
        side='bottom' if False else 'top'
        b+=f'<div class="a m" style="left:{m-90}px;width:180px;text-align:center;{"top:"+str(cy-62)+"px" if a in (1872,1965) else "top:"+str(cy+30)+"px"};font-size:20px;color:#1b1b1d">{gaps[a]} years</div>'
    else:
        b+=ln(x1,x2)
        for y in range(a+1,c): b+=f'<div class=a style="left:{X[a]+(y-a)*s}px;top:{cy-6}px;width:1px;height:12px;background:#1b1b1d"></div>'
w={1863:330,1872:330,1920:330,1951:285,1960:290,1965:340,1993:290,2008:280,2014:320,2023:330}
for i,(y,n,q) in enumerate(E):
    x=X[y]; n=n.replace('Hinton, Bengio and AI','Hinton, Bengio and<br>AI')
    b+=f'<div class="a dot" style="left:{x-12}px;top:{cy-12}px;width:24px;height:24px"></div>'
    pos=f'bottom:{H-cy+76}px' if i%2==0 else f'top:{cy+66}px'
    b+=f'<div class=a style="left:{x-10}px;{pos};width:{w[y]}px"><div class=y style="font-size:31px;line-height:42px">{y}</div><div class=q style="font-size:31px">{q}</div><div class=n style="font-size:20px;margin-top:9px">{n}</div></div>'
    st=(cy-64,52) if i%2==0 else (cy+12,52)
    b+=f'<div class=a style="left:{x-.5}px;top:{st[0]}px;width:1px;height:{st[1]}px;background:#2140c4"></div>'
b+=logo(84,H-78,1.9)
page('wide2.html',W,H,b); print(X)
# top-down
W,H=1080,1350; cx=540; top=208; s=12; G=118; GG={1965:164}; gut=56; M=48
gaps={1872:48,1920:31,1965:28,1993:15}
ys=[e[0] for e in E]; Y={1863:top}
for a,c in zip(ys,ys[1:]): Y[c]=Y[a]+(GG.get(a,G) if a in gaps else (c-a)*s)
ln=lambda y1,y2:f'<div class=a style="left:{cx-1.5}px;top:{y1}px;width:3px;height:{y2-y1}px;background:#1b1b1d"></div>'
b=f'<h1 class=a style="left:{M-4}px;top:38px;font-size:92px;white-space:nowrap">Machines taking over</h1><p class="a m" style="left:{M}px;top:146px;font-size:26px">160 years of the same worry</p>'
for a,c in zip(ys,ys[1:]):
    y1,y2=Y[a],Y[c]
    if a in gaps:
        z=y1+(y2-y1-84)/2+(23 if a==1965 else 0)
        b+=ln(y1,z)+ln(z+84,y2)
        b+=f'<svg class=a style="left:{cx-24}px;top:{z}px" width="48" height="56" viewBox="0 0 48 56"><polyline points="24,0 44,7 4,21 44,35 4,49 24,56" fill="none" stroke="#1b1b1d" stroke-width="3.5"/></svg>'
        b+=f'<div class="a m" style="left:{cx-60}px;width:120px;text-align:center;top:{z+58}px;font-size:18px;line-height:24px;color:#1b1b1d">{gaps[a]} years</div>'
    else:
        b+=ln(y1,y2)
        for y in range(a+1,c): b+=f'<div class=a style="left:{cx-6}px;top:{Y[a]+(y-a)*s}px;width:12px;height:1px;background:#1b1b1d"></div>'
for i,(y,n,q) in enumerate(E):
    r=i%2; x=cx+gut if r else M; w=W/2-gut-M
    b+=f'<div class="a dot" style="left:{cx-12}px;top:{Y[y]-12}px;width:24px;height:24px"></div>'
    b+=f'<div class=a data-e={y} style="left:{x}px;top:{Y[y]-21}px;width:{w}px;text-align:{"left" if r else "right"}"><div class=y style="font-size:32px;line-height:38px">{y}</div><div class=q style="font-size:31px;line-height:1.14">{q}</div><div class=n style="font-size:19px;line-height:25px;margin-top:4px">{n}</div></div>'
b+=logo(M,H-58,1.7)
page('tall2.html',W,H,b); print(Y)
