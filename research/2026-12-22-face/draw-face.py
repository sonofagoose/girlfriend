"""Draws the face of 2026-12-22 to scale: the whole face, both hands on it in three states, and a real-size print.
A sketch for talking, not a drawing rendered from the spec. Sizes are Claude's own geometry. Needs cairosvg and Inter."""
import math,base64,os
import cairosvg
HERE=os.path.dirname(os.path.abspath(__file__))
SCR=base64.b64encode(open(f'{HERE}/screen-picture.png','rb').read()).decode()
W,D=266,154
BASS,CH,LEAD='#ffd23f','#7bd88f','#4cc9f0'
KN=[19.6,44.7,69.8,94.9,171.1,196.2,221.3,246.4]; KY=127
POS=5+1.4/4
SL=[(4,'#ff8c42',0),(8,BASS,0),(16,CH,0),(8,'#e9d8a6',0),None,(2,'#ff7ac6',1),None,None]
def P(cx,cy,r,a):
    a=math.radians(a); return cx+r*math.sin(a), cy-r*math.cos(a)
def band(cx,cy,r0,r1,a0,a1,ex):
    if a1-a0>359.9: a1=a0+359.9
    l=1 if a1-a0>180 else 0
    x0,y0=P(cx,cy,r1,a0);x1,y1=P(cx,cy,r1,a1);x2,y2=P(cx,cy,r0,a1);x3,y3=P(cx,cy,r0,a0)
    return f'<path d="M{x0:.3f} {y0:.3f}A{r1} {r1} 0 {l} 1 {x1:.3f} {y1:.3f}L{x2:.3f} {y2:.3f}A{r0} {r0} 0 {l} 0 {x3:.3f} {y3:.3f}Z" {ex}/>'
def R(x,y,w,h,ex): return f'<rect x="{x:.2f}" y="{D-y-h:.2f}" width="{w:.2f}" height="{h:.2f}" {ex}/>'
def T(x,y,s,size,col='#ece9e2',wt=600): return f'<text x="{x:.2f}" y="{D-y+size*.36:.2f}" font-family="Inter" font-weight="{wt}" font-size="{size}" fill="{col}" text-anchor="middle">{s}</text>'
def keys(x0,y0,n,row):
    o='';tones={0,4,7};inkey={0,2,4,6,7,9,11};pcs=[0,2,4,5,7,9,11];w=21
    def line(x,y1,y2,pc,i,press):
        z=CH if row=='n' else (BASS if i<7 else LEAD)
        land=(pc==0) if row=='n' else pc in tones
        if press: c,op,wd='#fff',1,2.6
        elif land: c,op,wd=z,.95,2.1
        elif pc in inkey: c,op,wd=z,.42,1.5
        else: return ''
        return f'<line x1="{x}" x2="{x}" y1="{D-y1}" y2="{D-y2}" stroke="{c}" stroke-width="{wd}" stroke-linecap="round" opacity="{op}"/>'
    for i in range(n):
        o+=R(x0+i*w+.35,y0,w-.7,50,'rx="1.6" fill="#24242b" stroke="#0b0b0d" stroke-width=".35"')
        o+=line(x0+(i+.5)*w,y0+4.5,y0+21.5,pcs[i%7],i,(row=='n' and i==0) or (row=='f' and i==9))
    for oc in range(2):
        for c,pc in [(w-1.47,1),(2*w+1.47,3),(4*w-2.31,6),(5*w,8),(6*w+2.31,10)]:
            x=oc*7*w+c
            if x/w>=n: continue
            o+=R(x0+x-4.25,y0+25,8.5,25,'rx="1.6" fill="#0c0c0f" stroke="#4a4a55" stroke-width=".4"')+line(x0+x,y0+29.5,y0+44.5,pc,oc*7,False)
    return o
def knobs():
    o=''
    for x,s in zip(KN,SL):
        cy=D-KY; r0,r1=9.3,12.0
        if s is None: o+=band(x,cy,10.5,10.8,0,360,'fill="#44444f"')
        else:
            n,c,m=s; g=min(9,3.0+18/n) if n>2 else 8
            p=(POS%n)
            for i in range(n):
                a0=i*360/n+g/2;a1=(i+1)*360/n-g/2
                if m:
                    o+=band(x,cy,r0+.2,r1-.2,a0,a1,f'fill="none" stroke="{c}" stroke-width=".4" opacity=".6"'); continue
                o+=band(x,cy,r0,r1,a0,a1,f'fill="{c}" opacity=".2"')
                f=max(0,min(1,p-i))
                if f>0: o+=band(x,cy,r0,r1,a0,a0+(a1-a0)*f,f'fill="{c}"')
        o+=f'<circle cx="{x}" cy="{cy}" r="8" fill="#22222a" stroke="#8c8c96" stroke-width=".45"/><circle cx="{x}" cy="{cy}" r="5.9" fill="none" stroke="#3a3a44" stroke-width=".35"/>'
    return o
BX,BY,BW,BH,GAP=157,6.0,12.1,16.1,1.2
REST=[['6','7','M7','9'],['Maj','Min','Sus','Dim']]
HELD=[['A','B','C','D'],['Sound','Key','Tempo','Volume']]
def zone(held):
    o=R(155.2,4,103.8,48.9,'rx="3" fill="#101014" stroke="#3a3a44" stroke-width=".4"')
    o+=R(BX,BY-.4,4*BW+3*GAP,11,f'rx="2.4" fill="{"#ece9e2" if held else "#1c1c23"}" stroke="{"#ece9e2" if held else "#5a5a66"}" stroke-width=".45"')
    o+=T(BX+26,BY+5.1,'Shift',3.3,'#15151a' if held else '#9a988f')
    for r in range(2):
        for c in range(4):
            x=BX+c*(BW+GAP); y=BY-.4+11+1.4+(1-r)*(BH+1.4)
            lab=(HELD if held else REST)[r][c]
            st='#4a4a55';fl='#1c1c23';tc='#ece9e2'
            if held:
                if r==1 and c==0: fl,st,tc='#ece9e2','#ece9e2','#15151a'
                if r==0 and c==0: st,tc='#ff9f68','#ff9f68'
                if r==0 and c==1: st,tc='#ff9f68','#ff9f68'
                if r==0 and c>1: st,tc='#33333d','#5a5a66'
            o+=R(x,y,BW,BH,f'rx="1.8" fill="{fl}" stroke="{st}" stroke-width=".45"')+T(x+BW/2,y+BH/2,lab,(2.75 if len(lab)>3 else 4.2),tc)
    cx,cy,r=234.4,D-28.4,23
    o+=f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#17171d" stroke="#8c8c96" stroke-width=".5"/><circle cx="{cx}" cy="{cy}" r="16.4" fill="#101014" stroke="#3a3a44" stroke-width=".4"/>'
    for i in range(24):
        x,y=P(cx,cy,19.7,i*15); on=(i<9) if not held else i%3==0
        o+=f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{1.1 if on else .7}" fill="{("#ece9e2" if held else "#ff7ac6") if on else "#33333d"}"/>'
    x,y=P(cx,cy,11.5,45); o+=f'<circle cx="{x}" cy="{y}" r="2.1" fill="#0c0c0f" stroke="#3a3a44" stroke-width=".35"/>'
    return o
def face(held=False):
    o=f'<rect x=".3" y=".3" width="{W-.6}" height="{D-.6}" rx="6" fill="#15151a" stroke="#3a3a44" stroke-width=".6"/>'
    o+=R(4,104.6,258,47.6,'rx="3.5" fill="#1c1c23" stroke="#3a3a44" stroke-width=".4"')
    o+=keys(7,4,7,'n')+keys(7,54,12,'f')+zone(held)
    for i in range(64):
        x=8.5+(i//4+.5)*(249/16)+(i%4-1.5)*3.1; now=i==21
        o+=f'<circle cx="{x:.2f}" cy="{D-148.6:.2f}" r="{.95 if now else .62}" fill="{"#fff" if now else "#5a5a64"}"/>'
    o+=knobs()+f'<image x="{133-24.5}" y="{D-145.4}" width="49" height="36.7" href="data:image/png;base64,{SCR}"/>'
    return o
def finger(x,y,l,r=6.4): return f'<circle cx="{x}" cy="{D-y}" r="{r}" fill="#4cc9f0" fill-opacity=".26" stroke="#4cc9f0" stroke-width=".6"/>'+(T(x,y,l,2.7,'#dff6ff') if l else '')
def save(svg,w,h,name,px):
    s=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}"><rect width="{w}" height="{h}" fill="#0b0b0d"/>{svg}</svg>'
    cairosvg.svg2png(bytestring=s.encode(),write_to=f'{HERE}/{name}.png',output_width=px)
save(f'<g transform="translate(6 6)">{face()}</g>',W+12,D+12,'face-shift-bar',2600)

LH,RH='#b79cff','#ff6b81'
def dot(x,y,c,l='',r=6.6):
    return f'<circle cx="{x}" cy="{D-y}" r="{r}" fill="{c}" fill-opacity=".38" stroke="{c}" stroke-width="1"/>'
L=''.join(dot(17.5+21*i,y,LH) for i,y in enumerate([14,20,22,20,11]))
bx=lambda c:BX+BW/2+c*(BW+GAP)
R1=''.join(dot(bx(c),26,RH,r=5.2) for c in range(4))+dot(163,9,RH)
R2=dot(201,10,RH)+dot(219,36,RH,r=5.8)+dot(231,43,RH,r=5.8)+dot(243.5,40,RH,r=5.8)
R3=dot(187.5,122,RH,r=5.8)+dot(197,136.5,RH,r=5.8)+dot(205,131,RH,r=5.8)
def st(oy,title,sub,held,f):
    return f'<text x="8" y="{oy+11}" font-family="Inter" font-weight="700" font-size="11" fill="#ece9e2">{title}</text><text x="8" y="{oy+22}" font-family="Inter" font-weight="500" font-size="8.2" fill="#a9a7a0">{sub}</text><g transform="translate(6 {oy+28})">{face(held)}{L}{f}</g>'
o=st(4,'Play',"Right hand: chord buttons, thumb resting on Shift.",False,R1)
o+=st(194,'Hold Shift',"Buttons relabel. The wheel picks what's lit.",True,R2)
o+=st(384,'Loop',"Click to catch, turn for level, push and turn for takes.",False,R3)
o+=f'<circle cx="190" cy="9.6" r="3.6" fill="{LH}"/><text x="196" y="12.6" font-family="Inter" font-weight="600" font-size="8.2" fill="#ece9e2">Left</text><circle cx="226" cy="9.6" r="3.6" fill="{RH}"/><text x="232" y="12.6" font-family="Inter" font-weight="600" font-size="8.2" fill="#ece9e2">Right</text>'
save(o,W+12,574,'two-hands',1800)
# real-size paper print, US Letter landscape, light
f=face()
for a,b in [('#0b0b0d','#777'),('#24242b','#fff'),('#15151a','#fff'),('#1c1c23','#fff'),('#101014','#fff'),('#17171d','#fff'),('#22222a','#fff'),('#0c0c0f','#ddd'),('#ece9e2','#111'),('#9a988f','#111'),('#3a3a44','#999'),('#4a4a55','#888'),('#5a5a66','#888'),('#8c8c96','#555'),('#33333d','#bbb'),('#5a5a64','#bbb'),('stroke="#fff"','stroke="#111"')]: f=f.replace(a,b)
pw,ph=279.4,215.9
pr=f'<svg xmlns="http://www.w3.org/2000/svg" width="{pw}mm" height="{ph}mm" viewBox="0 0 {pw} {ph}"><rect width="{pw}" height="{ph}" fill="#fff"/><g transform="translate(6.7 22)">{f}</g><text x="12" y="188" font-family="Inter" font-size="4.6" fill="#111">Real size. Print on US Letter, landscape, at 100% (not "fit to page").</text><path d="M12 198H112M12 195V201M112 195V201" stroke="#111" stroke-width=".4" fill="none"/><text x="116" y="199.6" font-family="Inter" font-size="4.6" fill="#111">This line should measure 100 mm.</text></svg>'
cairosvg.svg2pdf(bytestring=pr.encode(),write_to=f'{HERE}/real-size-print.pdf')
