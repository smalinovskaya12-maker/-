import json,re,random,sys,math
sys.path.insert(0,'hw'); import importlib,os; DOC=importlib.import_module(os.environ.get('HWDOC','text')).DOC; OUT=os.environ.get('HWOUT','hw/out')
FO=json.load(open('font/font.json')); F5=json.load(open('font5/font2.json')); F2=json.load(open('font2/font2.json'))
SWAP=set('dnptbg')
FD6={'v6':('font6','font6.json'),'v7':('font7','font7.json')}.get(os.environ.get('HAND'))
F6=json.load(open(FD6[0]+'/'+FD6[1])) if FD6 else None
F8=json.load(open('font8/font8.json')); F2B=json.load(open('font2b/font2.json'))
SRC={'f6':(FD6[0],F6) if FD6 else None,'f8':('font8',F8),'f2b':('font2b',F2B)}
LASTV={}
WIDE=set('шщюмжтф')
def SX(gn):
    g=FO[gn]
    if not gn.startswith(('ua_','en_')): return 1.0
    cw=(g['cr']-g['cl'])*g['u']; mx=1.7 if gn[3:] in WIDE else 1.3
    return max(0.6,min(1.0,mx/cw))
P={'.':'p_dot',',':'p_comma',':':'p_colon','(':'p_lpar',')':'p_rpar','/':'p_slash','—':'p_emdash','-':'p_hyphen',"'":'p_apos','!':'p_excl','?':'p_quest','+':'p_plus'}
INK='#1D2B8F'
_inner={}
def inner(path):
    if path not in _inner:
        s=open(path).read(); _inner[path]=re.sub(r'^<svg[^>]*>','',s).replace('</svg>','').replace('#1E2A8C',INK)
    return _inner[path]
def glyph(ch,xh):
    """returns (svgpath, W,H, scale_x, scale_y, bt_px, cl_px, cr_px)"""
    if F6:
        if 'a'<=ch<='z': pool=[('f6',ch+'1'),('f6',ch+'2'),('f2b',ch)]
        elif 'A'<=ch<='Z': pool=[('f6',ch),('f8',ch.lower())]
        elif ch in F8: pool=[('f8',ch)]
        else: pool=None
        if pool:
            pool=[p for p in pool if p[1] in SRC[p[0]][1]]
            last=LASTV.get(ch); cand=[p for p in pool if p!=last] or pool
            src,key=random.choice(cand); LASTV[ch]=(src,key)
            d,F=SRC[src]; g=F[key]
            s=xh*g['u']*(1.45 if src=='f8' and ch not in ';' else 1.0)
            return (d+'/'+g['file'],g['W'],g['H'],s,s,g['bt'],g['cl'],g['cr'])
    if ch in SWAP:
        g=F2[ch]; s=xh*g['u']
        return ('font2/'+g['file'],g['W'],g['H'],s,s,g['bt'],g['cl'],g['cr'])
    if 'a'<=ch<='z': n='en_'+ch
    elif ch.isdigit(): n='num_'+ch
    elif ch in P: n=P[ch]
    else: n=None
    if n:
        g=FO[n]; s=xh*g['u']; sx=SX(n)
        return ('font/'+g['file'],g['W'],g['H'],s*sx,s,g['bt'],g['cl'],g['cr'])
    k=ch.lower() if ch.isupper() else ch
    g=F5[k]; unit=xh*1.0 if ch==';' else xh*1.45
    s=unit*g['u']
    return ('font5/'+g['file'],g['W'],g['H'],s,s,g['bt'],g['cl'],g['cr'])
TRACK=0.10; SPACE=0.85
def adv(ch,xh):
    if ch==' ': return SPACE*xh
    f,W,H,sx,sy,bt,cl,cr=glyph(ch,xh); return (cr-cl)*sx+TRACK*xh
def width(s,xh): return sum(adv(c,xh) for c in s)-TRACK*xh
# page geometry (A4 @300dpi)
PW,PH=2480,3508; CELL=59; LEFT=CELL*4; RIGHT=PW-CELL*3; TOP=CELL*4; PITCH=CELL*2
BOTTOM=PH-CELL*3
STY={'titleL':36,'name':34,'title':36,'h1':35,'h2':32,'ans':30,'p':30}
random.seed(7)
pages=[[]]; y=TOP
def newline(n=1):
    global y
    y+=PITCH*n
    if y>BOTTOM: pages.append([]); y=TOP
def put(text,x0,xh,drift):
    """place a single line of text starting at x0 on current baseline y"""
    x=x0; out=pages[-1]
    for i,ch in enumerate(text):
        if ch==' ': x+=SPACE*xh*random.uniform(0.9,1.12); continue
        f,W,H,sx,sy,bt,cl,cr=glyph(ch,xh)
        k=random.uniform(0.97,1.03); jy=random.uniform(-0.035,0.035)*xh
        by=y+drift(x)+jy
        out.append(('g',f,x-cl*sx*k,by-bt*sy*k,sx*k,sy*k,W,H,bt,random.random()))
        x+=(cr-cl)*sx*k+TRACK*xh*random.uniform(0.8,1.2)+(0.12*xh if ch in 'il1' else 0)
    return x
def mkdrift():
    a=random.uniform(-0.004,0.004); b=random.uniform(-3,3)
    return lambda x: b+a*(x-LEFT)
def wrap(text,xh,w):
    words=text.split(' '); lines=[]; cur=''
    for wd in words:
        t=(cur+' '+wd) if cur else wd
        if width(t,xh)<=w or not cur: cur=t
        else: lines.append(cur); cur=wd
    lines.append(cur); return lines
def underline(x0,x1):
    pts=[]; n=8
    for i in range(n+1):
        t=i/n; pts.append((x0+(x1-x0)*t, y+14+random.uniform(-2.5,2.5)+t*random.uniform(-3,3)))
    d='M'+' L'.join(f'{a:.1f} {b:.1f}' for a,b in pts)
    pages[-1].append(('u',d))
def wline(p0,p1,dash=False,w=5):
    (x0,y0),(x1,y1)=p0,p1; L=math.hypot(x1-x0,y1-y0); n=max(2,int(L/40))
    nx,ny=-(y1-y0)/L,(x1-x0)/L; ph=random.uniform(0,6); amp=random.uniform(1.5,3.5)
    pts=[(x0+(x1-x0)*t+nx*amp*math.sin(ph+t*random.uniform(2,4)),y0+(y1-y0)*t+ny*amp*math.sin(ph+t*3)) for t in [i/n for i in range(n+1)]]
    pages[-1].append(('u','M'+' L'.join(f'{a:.1f} {b:.1f}' for a,b in pts),dash,w))
def arrowhead(p,dx,dy,s=18):
    L=math.hypot(dx,dy); dx,dy=dx/L,dy/L
    for a in (2.6,-2.6):
        c,sn=math.cos(a),math.sin(a); wline(p,(p[0]+s*(dx*c-dy*sn),p[1]+s*(dx*sn+dy*c)))
def label(t,x,yb,xh=26):
    global y
    keep=y; y=yb; put(t,x,xh,lambda _:0); y=keep
def inter(a,b):
    (x1,y1,x2,y2),(x3,y3,x4,y4)=a,b
    d=(x1-x2)*(y3-y4)-(y1-y2)*(x3-x4)
    t=((x1-x3)*(y3-y4)-(y1-y3)*(x3-x4))/d
    return x1+t*(x2-x1),y1+t*(y2-y1)
def graph(kind):
    global y
    title=None
    if isinstance(kind,tuple): kind,title=kind
    Hg=CELL*9; Wg=CELL*12
    if y+Hg+CELL>BOTTOM: pages.append([]); y=TOP
    ox=LEFT+CELL*3; oy=y+CELL*0.5+Hg
    T=lambda u,v:(ox+u*Wg,oy-v*Hg)
    wline(T(0,0),T(0,1.05)); arrowhead(T(0,1.05),0,-1)
    wline(T(0,0),T(1.05,0)); arrowhead(T(1.05,0),1,0)
    label('P',ox-CELL*0.9,oy-Hg*1.0); label('Q',ox+Wg*1.07,oy+CELL*0.75)
    D=(0.08,0.92,0.9,0.12) if kind!=3 else (0.3,0.95,0.56,0.08)
    SA=(0.12,0.08,0.8,0.9); SB=(-0.12,0.08,0.56,0.9)   # SB = left-shifted
    names={1:('S1','S2','E1','E2','P1','P2','Q1','Q2'),2:('S3','S2','E3','E2','P3','P2','Q3','Q2'),3:('S2','S1','E2','E1','P2','P1','Q2','Q1')}[kind]
    def curve(L,name):
        u1,v1,u2,v2=L
        if u1<0: v1=v1+(v2-v1)*(-u1)/(u2-u1); u1=0
        wline(T(u1,v1),T(u2,v2)); label(name,T(u2,v2)[0]+8,T(u2,v2)[1]+10)
    wline(T(*D[:2]),T(*D[2:])); label('D',T(*D[2:])[0]+8,T(*D[2:])[1]+30)
    curve(SA,names[0]); curve(SB,names[1])
    XS=[T(*inter(D,L))[0] for L in (SA,SB)]
    gap=abs(XS[0]-XS[1]); push=max(0,(70-gap)/2)
    for idx,(L,e,p,q) in enumerate(((SA,names[2],names[4],names[6]),(SB,names[3],names[5],names[7]))):
        u,v=inter(D,L); X,Y=T(u,v)
        qoff=push if idx==0 else -push
        wline((X,Y),(ox,Y),True,4); wline((X,Y),(X,oy),True,4)
        pages[-1].append(('dot',X,Y))
        label(e,X+30,Y+10,22); label(p,ox-CELL*1.25,Y+10,24); label(q,X-18+qoff,oy+CELL*0.8,24)
    # shift arrow
    a=T(0.68,0.8); b=T(0.52,0.8)
    if kind==1: wline(a,b); arrowhead(b,-1,0,14)
    else: wline(b,a); arrowhead(a,1,0,14)
    if title:
        label(title,ox+Wg*0.22,oy-Hg*1.06,26)
        # consumer surplus (new equilibrium) hatched
        u2,v2=inter(D,SB)
        sl=(D[3]-D[1])/(D[2]-D[0]); v0=D[1]-sl*D[0]
        k=0.03
        while k<u2-0.01:
            top=v0+sl*k
            if top-v2>0.02: wline(T(k,v2),T(k,top),False,3)
            k+=0.035
        label('CS',T(0.05,v2+(v0-v2)*0.45)[0]-CELL*1.6,T(0,v2+(v0-v2)*0.45)[1],22)
    y=oy+CELL*1.6

def plot(sp):
    global y
    Hg=CELL*9; Wg=CELL*14
    if y+Hg+CELL*2>BOTTOM: pages.append([]); y=TOP
    ox=LEFT+CELL*3; oy=y+CELL*0.6+Hg
    xm,ym=sp['xmax'],sp['ymax']
    T=lambda u,v:(ox+u/xm*Wg,oy-v/ym*Hg)
    wline((ox,oy),(ox,oy-Hg*1.06)); arrowhead((ox,oy-Hg*1.06),0,-1)
    wline((ox,oy),(ox+Wg*1.05,oy)); arrowhead((ox+Wg*1.05,oy),1,0)
    label(sp['yl'],ox+CELL*0.4,oy-Hg*1.02,24); label(sp['xl'],ox+Wg*1.07,oy+CELL*0.8,24)
    for t in sp.get('xt',[]):
        X,_=T(t,0); wline((X,oy-8),(X,oy+8),False,4); label(str(t),X-12,oy+CELL*0.9,22)
    for t in sp.get('yt',[]):
        _,Y=T(0,t); wline((ox-8,Y),(ox+8,Y),False,4); label(str(t),ox-CELL*1.4,Y+10,22)
    labs=[]
    for name,pts,dash in sp['series']:
        pts=[p for p in pts if 0<=p[1]<=ym]
        P=[T(*p) for p in pts]
        if len(P)>2 and not sp.get('dots'):
            d='M'+' L'.join(f'{a:.1f} {b:.1f}' for a,b in P)
            pages[-1].append(('u',d,dash,5))
        else:
            for a,b in zip(P,P[1:]): wline(a,b,dash,5)
        if sp.get('dots'):
            for X,Y in P: pages[-1].append(('dot',X,Y))
        if name: labs.append([P[-1][0]+12,P[-1][1]+8,name])
    labs.sort(key=lambda l:l[1])
    for i in range(1,len(labs)):
        if labs[i][1]-labs[i-1][1]<42: labs[i][1]=labs[i-1][1]+42
    for X,Y,nm in labs: label(nm,X,Y,22)
    y=oy+CELL*1.8
first=True
for sty,text in DOC:
    if sty=='pagebreak': pages.append([]); globals()['y']=TOP; first=True; continue
    if sty=='graph': graph(text); newline(); continue
    if sty=='plot': plot(text); newline(); continue
    if sty=='pairs':
        xh=STY['p']
        for a,b in text:
            put(a,LEFT+CELL,xh,mkdrift()); put(b,LEFT+CELL*7,xh,mkdrift()); newline()
        newline(0.4); continue
    if sty=='table':
        xh=STY['p']; rows=text; nc=len(rows[0])
        x0=LEFT+CELL; RH=PITCH
        cw=[max(width(rw[c],xh) for rw in rows)+CELL*1.2 for c in range(nc)]
        if sum(cw)>RIGHT-x0:
            xh=xh*(RIGHT-x0-nc*CELL*1.2)/(sum(cw)-nc*CELL*1.2)
            cw=[max(width(rw[c],xh) for rw in rows)+CELL*1.1 for c in range(nc)]
        if y+RH*(len(rows)+1)>BOTTOM: pages.append([]); globals()['y']=TOP
        top=y-RH*0.72; xs=[x0]
        for w in cw: xs.append(xs[-1]+w)
        for i,rw in enumerate(rows):
            for c,cell in enumerate(rw): put(cell,xs[c]+CELL*0.5,xh,mkdrift())
            newline()
        bot=top+RH*len(rows)
        for i in range(len(rows)+1): wline((xs[0]-4,top+RH*i),(xs[-1]+4,top+RH*i),False,4)
        for xv in xs: wline((xv,top-4),(xv,bot+4),False,4)
        newline(0.4); continue
    xh=STY[sty]
    if sty=='name':
        x0=RIGHT-width(text,xh); put(text,x0,xh,mkdrift()); newline(2); continue
    if sty=='titleL':
        put(text,LEFT,xh,mkdrift()); newline(2); continue
    if sty=='title':
        for ln in wrap(text,xh,RIGHT-LEFT-CELL*2):
            x0=LEFT+(RIGHT-LEFT-width(ln,xh))/2; x1=put(ln,x0,xh,mkdrift()); newline()
        newline(); continue
    if sty=='h1':
        if not first: newline()
        first=False
        if y+PITCH*2>BOTTOM: pages.append([]); globals()['y']=TOP
        x1=put(text,LEFT,xh,mkdrift()); underline(LEFT-6,x1+6); newline(); continue
    if sty=='h2':
        if y+PITCH*2>BOTTOM: pages.append([]); globals()['y']=TOP
        for ln in wrap(text,xh,RIGHT-LEFT-CELL):
            x1=put(ln,LEFT+CELL,xh,mkdrift()); underline(LEFT+CELL-4,x1+4); newline()
        continue
    if sty=='ans':
        lab,rest=text.split(' ',1); ind=LEFT+CELL*2
        lines=wrap(rest,xh,RIGHT-ind)
        d=mkdrift(); put(lab,LEFT+CELL,xh,d)
        for i,ln in enumerate(lines):
            if i: d=mkdrift()
            put(ln,ind,xh,d); newline()
        continue
    if sty=='p':
        for ln in wrap(text,xh,RIGHT-LEFT-CELL):
            put(ln,LEFT+CELL,xh,mkdrift()); newline()
import math
_num=re.compile(r'-?\d*\.?\d+(?:e-?\d+)?')
def warp_d(d,W,H,R):
    """smooth random deformation of absolute path coords (pairs)"""
    A=H*R.uniform(0.018,0.035); B=H*R.uniform(0.012,0.028)
    fx=R.uniform(0.6,1.4)*2*math.pi/H; fy=R.uniform(0.6,1.4)*2*math.pi/max(W,1)
    px,py=R.uniform(0,6.3),R.uniform(0,6.3)
    out=[];buf=[]
    pos=0; res=[]
    toks=re.findall(r'[A-Za-z]|-?\d*\.?\d+(?:e-?\d+)?',d)
    nums=[]
    for t in toks:
        if t.isalpha():
            if nums: res.append(nums); nums=[]
            res.append(t)
        else: nums.append(float(t))
    if nums: res.append(nums)
    s=[]
    for r in res:
        if isinstance(r,str): s.append(r); continue
        q=[]
        for i in range(0,len(r)-1,2):
            x,y=r[i],r[i+1]
            nx=x+A*math.sin(fx*y+px); ny=y+B*math.sin(fy*x+py)
            q.append(f'{nx:.1f} {ny:.1f}')
        s.append(' '.join(q))
    return ''.join(x if x.isalpha() else x+' ' for x in s)
def vary(f,x,yy,sx,sy,W,H,bt,seed):
    R=random.Random(seed)
    body=inner(f)
    body=re.sub(r' d="([^"]+)"',lambda m:' d="'+warp_d(m.group(1),W,H,R)+'"',body)
    rot=R.gauss(0,2.2); sh=R.gauss(0,0.06)
    kx=R.uniform(0.92,1.08); ky=R.uniform(0.95,1.05)
    # pen pressure: thicken a bit with a stroke of ink colour, vary opacity
    thick=max(0,R.gauss(0.25,0.45))/max(sx,1e-6)
    op=R.uniform(0.88,1.0)
    body=body.replace('fill-rule="evenodd"',f'fill-rule="evenodd" stroke="{INK}" stroke-width="{thick:.2f}" stroke-linejoin="round"',)
    cx,cy=W/2,bt  # pivot at baseline centre
    tr=(f'translate({x:.1f} {yy:.1f}) scale({sx:.4f} {sy:.4f}) translate({cx:.1f} {cy:.1f}) '
        f'rotate({rot:.2f}) matrix({kx:.3f} 0 {sh:.3f} {ky:.3f} 0 0) translate({-cx:.1f} {-cy:.1f})')
    return f'<g opacity="{op:.2f}" transform="{tr}">{body}</g>'
def svg(items,pi):
    o=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{PW}" height="{PH}" viewBox="0 0 {PW} {PH}"><rect width="{PW}" height="{PH}" fill="#FDFDFB"/>']
    o.append('<g opacity="0.55">')
    for k in range(0,PH//CELL+1): o.append(f'<rect x="0" y="{k*CELL+20}" width="{PW}" height="2" fill="#A9C2DD"/>')
    for k in range(0,PW//CELL+1): o.append(f'<rect x="{k*CELL+3}" y="0" width="2" height="{PH}" fill="#A9C2DD"/>')
    o.append('</g>')
    for it in items:
        if it[0]=='g':
            o.append(vary(*it[1:]))
        elif it[0]=='dot': o.append(f'<circle cx="{it[1]:.1f}" cy="{it[2]:.1f}" r="8" fill="{INK}"/>')
        else:
            dash=' stroke-dasharray="14 12"' if len(it)>2 and it[2] else ''
            w=it[3] if len(it)>3 else 5
            o.append(f'<path d="{it[1]}" fill="none" stroke="{INK}" stroke-width="{w}"{dash} stroke-linecap="round" stroke-linejoin="round"/>')
    o.append('</svg>'); return ''.join(o)
os.makedirs(OUT,exist_ok=True)
for i,p in enumerate(pages):
    open(f'{OUT}/page{i+1}.svg','w').write(svg(p,i))
print('pages',len(pages))
