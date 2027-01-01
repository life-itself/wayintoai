"""Draw a claim tree, left to right, with a phone version. Edit TREE and OUT, then run.
Marks: v = holds, q = open, x = fails."""
import base64,re,html
from pathlib import Path
S=Path(__file__).resolve().parent; R=S.parents[1]
def face(css):
    out=''
    for m in re.finditer(r"@font-face \{.*?\}",css,re.S):
        b=m[0]; u=re.search(r'url\((.*?)\)',b)[1]
        import urllib.request
        d=urllib.request.urlopen(u).read()
        out+=b.replace(u,'data:font/ttf;base64,'+base64.b64encode(d).decode())+'\n'
    return out
FONT=face((S/'newsreader.css').read_text())+face((S/'plex-mono.css').read_text())
MARK=re.search(r'<g id="wayintoai".*?</g>',(R/'assets/ai-catastrophic-risk-argument-map-five-branches-2026-12.svg').read_text(),re.S)[0]
OUT='stochastic-parrot-claim-tree-2027-01'
TREE=dict(title="The stochastic parrot claim about AI",
 claim=(["AI is just a","stochastic parrot,","so it's no great","danger."],'x'),
 parts=[dict(k="1 · ABOUT AI",t=["It only repeats","patterns. It isn't","really intelligent."],v='x',r=[
   ("It learned patterns from our writing.",'v',"Mostly true. It also learns by trial and error."),
   ("So it only gives back what we put in.",'x',"It helped prove the Riemann Hypothesis. Nobody had put that in."),
   ("So it doesn't understand what it says.",'q',"Open. It depends what you mean by “understand”.")]),
  dict(k="2 · ABOUT THE RISK",t=["A parrot can't be","much of a danger."],v='x',r=[
   ("So it can't go beyond us.",'x',"A chess engine understands nothing, and it still beats us."),
   ("It wants nothing, so it's no threat.",'x',"It doesn't have to want anything. AI agents already act as if they have goals.")])])
e=html.escape
def wrap(s,n):
    o=[''];
    for w in s.split():
        if len(o[-1])+len(w)+1>n: o.append(w)
        else: o[-1]=(o[-1]+' '+w).strip()
    return o
def badge(x,y,v):
    c={'x':'#c62f21','v':'#eef4ee','q':'#fff'}[v]; st={'x':'#c62f21','v':'#8fb596','q':'#a5a5a0'}[v]
    p={'x':'<path d="M-4.5,-4.5L4.5,4.5M4.5,-4.5L-4.5,4.5" stroke="#fff" stroke-width="2.4"/>',
       'v':'<path d="M-5,0L-1.5,4L5,-4" stroke="#5f9469" stroke-width="2" fill="none"/>',
       'q':'<text class="b" x="0" y="5" text-anchor="middle">?</text>'}[v]
    return f'<g transform="translate({x} {y})" stroke-linecap="round"><circle r="11" fill="{c}" stroke="{st}" stroke-width="1.3"/>{p}</g>'
def curve(a,b,v,vert=False):
    (x1,y1),(x2,y2)=a,b
    if vert: d=f'M{x1},{y1} C{x1},{y2} {x1},{y2} {x2},{y2}'
    else:
        c=x1+(x2-x1)*.55; d=f'M{x1},{y1} C{c},{y1} {c},{y2} {x2},{y2}'
    if vert: v='v'; d=f'M{x1},{y1} V{y2-12} Q{x1},{y2} {x1+12},{y2} H{x2}'
    dash='' if v!='x' else ' stroke-dasharray="5 4"'
    return f'<path d="{d}" fill="none" stroke="#8a8a86" stroke-width="1.5"{dash}/>'
def box(x,y,w,h,kind='leaf'):
    f,s,sw={'claim':('#2140c4','#2140c4',1),'part':('#fff','#2140c4',1.5),'leaf':('#fff','#c4c4bf',1)}[kind]
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{f}" stroke="{s}" stroke-width="{sw}"/>'
def text(x,y,ls,cls,lh): return ''.join(f'<text class="{cls}" x="{x}" y="{y+i*lh}">{e(l)}</text>' for i,l in enumerate(ls))
def leaf(x,y,w,r,n):
    a=wrap(r[0],n-2); b=wrap(r[2],n); h=14+19*len(a)+18*len(b)+12
    return h,box(x,y,w,h)+text(x+14,y+25,a,'s',19)+text(x+14,y+25+19*len(a)+2,b,'r',18)
def page(W,H,body):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="t"><title id="t">{TREE["title"]}</title>
<style>{FONT} text{{font-family:Newsreader,Georgia,serif;fill:#1b1b1d}}.T{{font-size:22px}}text.c{{font-size:17px;font-weight:600;fill:#fbfbf9}}text.p{{font-size:16px;font-weight:600;fill:#2140c4}}.s{{font-size:15.5px;font-weight:600}}.r{{font-size:15px;fill:#4a4a50}}.k{{font-family:"IBM Plex Mono",monospace;font-size:11px;fill:#5f5f66;letter-spacing:.05em}}.b{{font-size:15px;font-weight:600}}.tm{{fill:#5f5f66}}.g{{font-size:13.5px;fill:#5f5f66}}</style>
<rect width="{W}" height="{H}" fill="#fbfbf9"/>{body}</svg>'''
def legend(x,y,step):
    o=''
    for i,(v,t) in enumerate([('v','Holds'),('q','Open'),('x','Fails')]):
        o+=f'<g transform="translate({x+i*step} {y}) scale(.72)">{badge(0,0,v)}</g><text class="g" x="{x+13+i*step}" y="{y+4.5}">{t}</text>'
    return o
def wide():
    W=720; x0,w0=12,160; x1,w1=216,160; x2,w2=420,280
    front='';lines='';y=62;mids=[]
    for p in TREE['parts']:
        ys=[]
        for r in p['r']:
            h,s=leaf(x2,y,w2,r,41); front+=s+badge(x2+w2,y+4,r[1]); ys.append((y+h/2,r[1])); y+=h+13
        y+=17
        m=(ys[0][0]+ys[-1][0])/2; h=24+20*len(p['t']); t=m-h/2
        front+=box(x1,t,w1,h,'part')+text(x1+14,t+27,p['t'],'p',20)+text(x1,t-9,[p['k']],'k',12)+badge(x1+w1,t+4,p['v'])
        for yy,v in ys: lines+=curve((x1+w1,m),(x2,yy),v)
        mids.append((m,p['v']))
    m=(mids[0][0]+mids[-1][0])/2; c=TREE['claim'][0]; h=26+22*len(c); t=m-h/2
    front+=box(x0,t,w0,h,'claim')+text(x0+14,t+29,c,'c',22)+badge(x0+w0,t+4,'x')+text(x0,t-9,['THE CLAIM'],'k',12)
    for yy,v in mids: lines+=curve((x0+w0,m),(x1,yy),v)
    H=y+22
    return page(W,H,text(x0,32,[TREE['title']],'T',0)+lines+front+legend(x2+96,H-20,72)+MARK.replace('translate(24 518)',f'translate({x0} {H-29})'))
def tall():
    W=360; lines=front=''; y=62; c=wrap(' '.join(TREE['claim'][0]),36); h=26+22*len(c)
    front+=box(10,y,330,h,'claim')+text(24,y+29,c,'c',22)+badge(340,y+4,'x'); rb=y+h; y=rb+34
    for p in TREE['parts']:
        t=wrap(' '.join(p['t']),38); h=24+20*len(t)
        front+=text(34,y-9,[p['k']],'k',12)+box(34,y,306,h,'part')+text(48,y+27,t,'p',20)+badge(340,y+4,p['v'])
        lines+=curve((20,rb),(34,y+h/2),p['v'],True); mb=y+h; y=mb+13
        for r in p['r']:
            h,s=leaf(58,y,282,r,40); front+=s+badge(340,y+4,r[1]); lines+=curve((44,mb),(58,y+h/2),r[1],True); y+=h+13
        y+=25
    H=y+12
    return page(W,H,text(10,32,[TREE['title']],'T',0).replace('class="T"','class="T" style="font-size:20px"')+lines+front+legend(168,H-20,64)+MARK.replace('translate(24 518)',f'translate(10 {H-29})'))
(R/f'assets/{OUT}.svg').write_text(wide()); (R/f'assets/{OUT}-phone.svg').write_text(tall())
