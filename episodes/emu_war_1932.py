# The Great Emu War, Western Australia, 1932: soldiers with machine guns versus emus.
from lib import *
META=dict(title='The Army Went to War With Birds. And Lost.')
SOIL,SOIL2,WHEAT,WHEAT2,KHAKI,FEA,FEA2,BUSH='#c9713f','#a8562f','#f0c04a','#d99f2e','#9a8a56','#6d5646','#4c3a30','#6f8f4a'
def stroke(c,pts,h,w,a=1):
    c.new_path(); c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; col(c,h,a); c.set_line_width(w); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
def shape(c,h,line=7): col(c,h); c.fill_preserve(); col(c,NAVY); c.set_line_width(line); c.stroke()
def ell(c,x,y,rx,ry,h,line=7,a=1):
    c.save(); c.translate(x,y); c.scale(rx,ry); c.new_path(); c.arc(0,0,1,0,2*pi); c.restore(); col(c,h,a)
    if line: c.fill_preserve(); col(c,NAVY); c.set_line_width(line); c.stroke()
    else: c.fill()
def emu(c,x,y,s,ph=0,run=0,face=1,medal=0,duck=0,blink=0):
    "voeten op y, ca. 440 hoog, kijkt naar rechts bij face=1"
    c.save(); c.translate(x,y); c.scale(s*face,s); b=-abs(sin(ph))*16*run; c.translate(0,b)
    for d,h in((1,'#3b2f2a'),(-1,'#57473d')):
        a=sin(ph+(0 if d>0 else pi))*run; kx,ky=6+a*38,-85; fx,fy=-6+a*88,-b-max(0,cos(ph+(0 if d>0 else pi)))*52*run
        stroke(c,[(d*12,-165),(kx,ky),(fx,fy-6)],NAVY,24); stroke(c,[(d*12,-165),(kx,ky),(fx,fy-6)],h,12)
        stroke(c,[(fx-6,fy-5),(fx+34,fy-3)],NAVY,15)
    hx,hy=132+40*duck,-405+150*duck+5*sin(ph*2)
    def neck(): c.new_path(); c.move_to(64,-225); c.curve_to(130,-250,95,-330,hx-8,hy+10)
    neck(); col(c,NAVY); c.set_line_width(50); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); neck(); col(c,'#6f97a8'); c.set_line_width(35); c.stroke()
    c.new_path(); c.move_to(105,-235); c.curve_to(80,-300,-30,-310,-95,-250); c.curve_to(-150,-205,-165,-150,-150,-105)
    for k in range(7): x0=-150+k*36; c.line_to(x0+18,-150+(k%2)*8); c.line_to(x0+36,-112-k*5)
    c.curve_to(120,-170,125,-200,105,-235); c.close_path(); shape(c,FEA,8)
    for k in range(5): stroke(c,[(-95+k*38,-235+(k%2)*16),(-108+k*38,-190+(k%2)*16)],FEA2,8)
    poly(c,[(hx+20,hy-14),(hx+82,hy+6),(hx+18,hy+18)],'#3b3a40',1,6)
    circ(c,hx,hy,37,FEA2,7); 
    for k in(-1,0,1): stroke(c,[(hx-8+k*12,hy-34),(hx-20+k*20,hy-62-6*sin(ph+k))],NAVY,7)
    circ(c,hx+9,hy-6,16,SUN,5); (stroke(c,[(hx-4,hy-6),(hx+22,hy-6)],NAVY,6) if blink else circ(c,hx+13,hy-6,7,NAVY))
    if medal>0:
        k=pop(medal); c.save(); c.translate(88,-268); c.scale(k,k); poly(c,[(-30,-10),(0,-10),(14,58),(-14,58)],RED,1,5); poly(c,[(30,-10),(0,-10),(-14,58),(14,58)],'#2b6cb0',1,5); circ(c,0,86,40,GOLD,7); circ(c,0,86,25,'#ffd970'); c.restore()
    c.restore()
def soldier(c,x,y,s,ph=0,run=0,face=1,arm=0,sad=0):
    c.save(); c.translate(x,y); c.scale(face,1); person(c,0,0,s,KHAKI,ph,None,run,1,arm,sad); c.scale(s,s)
    stroke(c,[(-42,-110),(42,-110)],WOOD2,14)
    c.new_path(); c.move_to(-48,-312); c.curve_to(-46,-372,-20,-368,0,-360); c.curve_to(20,-368,46,-372,48,-312); c.close_path(); shape(c,'#8a7a48',7); stroke(c,[(-44,-322),(44,-322)],WOOD2,12)
    c.new_path(); c.move_to(-96,-322); c.curve_to(-60,-298,60,-298,96,-306); c.curve_to(60,-286,-60,-282,-96,-322); c.close_path(); shape(c,'#8a7a48',6); c.restore()
def farmer(c,x,y,s,ph=0,arm=0,sad=0,coat='#2b6cb0',face=1):
    c.save(); c.translate(x,y); c.scale(face,1); person(c,0,0,s,coat,ph,None,0,1,arm,sad); c.scale(s,s); ell(c,0,-312,104,20,GOLD,6); c.new_path(); c.move_to(-50,-316); c.curve_to(-46,-385,46,-385,50,-316); c.close_path(); shape(c,GOLD,6); stroke(c,[(-46,-326),(46,-326)],RED,11); c.restore()
def gun(c,x,y,s,a=0,face=1):
    "Lewis-achtig, op driepoot; voet op y, loop naar rechts"
    c.save(); c.translate(x,y); c.scale(s*face,s)
    for q in(-60,0,55): stroke(c,[(0,-110),(q,0)],NAVY,15)
    c.translate(0,-120); c.rotate(a); poly(c,[(-120,-8),(-60,-16),(-60,14),(-115,34)],WOOD,1,6); rect(c,-62,-20,92,36,'#55707a',6); rect(c,28,-17,120,30,'#6b7f88',6); rect(c,146,-9,34,14,NAVY,3); ell(c,-8,-30,50,15,'#3d4d55',6); c.restore()
def wheat(c,y,t,n=30,s=1,h=WHEAT):
    for k in range(n):
        x=k*1120/n-10+(k%3)*8; a=9*sin(t*2+k*.6); stroke(c,[(x,y),(x+a,y-110*s)],WHEAT2,6)
        for q in range(4): ell(c,x+a*(1-q*.12)+(-7 if q%2 else 7),y-(112-q*15)*s,8,12,h,0)
def outback(c,t,y=820,top='#7cc3cf',bot='#fbe0b0'):
    sky(c,top,bot,True,t); c.new_path(); c.move_to(0,y+5); [c.line_to(q*90,y-40*abs(sin(q*1.3+.5))) for q in range(13)]; c.line_to(1080,y+5); c.close_path(); col(c,'#d99563'); c.fill()
    rect(c,-20,y,W+40,H,SOIL,0)
    for k in range(14): ell(c,(k*271)%1080,y+70+(k*113)%900,46+k%3*14,9,SOIL2,0,.5)
def bush(c,x,y,s,t=0,h=BUSH):
    c.save(); c.translate(x+3*sin(t*2+x),y); c.scale(s,s)
    for q in((-70,-40,55),(0,-70,72),(72,-42,56)): circ(c,*q,h,7)
    for q in((-66,-38,49),(0,-64,64),(66,-40,50)): circ(c,*q,h)
    rect(c,-118,-42,236,46,h,0); c.restore()
def dust(c,x,y,t,s=1,n=5):
    for k in range(n): f=(t*1.8+k/n)%1; circ(c,x-130*f*s,y-14-34*f*s+(k%2)*10,(12+26*f)*s,'#e9b98a',0,.8*(1-f))
def s0(c,t,T,st):
    b=st[1]; outback(c,t,800); cam(c,1+.04*t/T)
    for k,(x,y,s) in enumerate(((610,960,.72),(900,950,.7),(760,1060,.95),(560,1210,1.05),(880,1260,1.2))):
        i=ease((t+.7-k*.12)/.6); emu(c,x+60*(1-i),y,s,t*3+k,.12 if t<b else .55*abs(sin(t*3+k)),-1,0,0,(t+k*.7)%2<.12)
    r=ease((t-b-.2)/1.2)
    if t<b+.2: gun(c,275,1270,1.0,.02*sin(t*30) if t<b else 0); soldier(c,130,1275,.95,0,0,1,.45); soldier(c,300,1080,.75,0,0,1,.4)
    else: gun(c,275,1270,1.0,.35*r); soldier(c,130-520*r,1275,.95,t*16,1,-1,1,1); soldier(c,300-560*r,1080,.75,t*16+1,1,-1,1,1); dust(c,150-480*r,1275,-t,1)
    tag(c,'ARMY vs BIRDS',540,330,(t+.25)/.25,88,NAVY) if t<b else tag(c,'BIRDS WIN',540,330,(t-b)/.25,110)
def s1(c,t,T,st):
    b=st[1]; outback(c,t,760); rect(c,-20,900,W+40,H,'#e3ae3c',0); wheat(c,930,t,26,.8)
    for k in range(9):
        r=k//3; x=(-420+k*173+t*(210+20*r))%1500-240; emu(c,x,1000+r*110,.62+.12*r,t*9+k*1.3,.8 if t>0 else 0,1)
        if r<2 and k%3==2: wheat(c,1040+r*115,t+r,24,.75)
    wheat(c,1310,t,24,1); rect(c,-20,1300,W+40,H,'#c98f2c',0)
    if t<b: tag(c,'AUSTRALIA, 1932',540,310,t/.3,84,NAVY)
    else: tag(c,f'{int(20*ease((t-b)/1.3))},000 EMUS' if t-b>.12 else '1,000 EMUS',540,310,(t-b)/.3,92)
def s2(c,t,T,st):
    b=st[1]
    if t<b:
        outback(c,t,820); wheat(c,900,t,24,.9); farmer(c,290,1270,1.45,0,.5+.4*sin(t*6),1); farmer(c,90,1230,1.05,0,0,1,'#4a7c59')
        k=pop((t-.5)/.35)
        if k>0:
            c.save(); c.translate(690,680); c.scale(k,k); ell(c,0,0,265,205,CREAM,8); circ(c,-190,215,34,CREAM,7); circ(c,-245,285,18,CREAM,6); gun(c,-25,110,1.35,.06*sin(t*5)); c.restore()
        tag(c,'HELP!',540,320,(t-.2)/.3,104)
    else:
        u=t-b; c.set_source_rgba(*hexc('#c7d3a0')); c.paint(); rect(c,-20,1180,W+40,H,'#7f9150',0); rect(c,60,440,900,700,'#e8e3c0',8); rect(c,60,440,900,60,KHAKI,8); rect(c,110,800,800,24,WOOD2,6)
        n=st[1]; 
        for k in range(3):
            q=ease((u-.55-k*.18)/.35); soldier(c,(210,510,810)[k],1290-(1-q)*0+400*(1-q),.98,0,0,1,1 if k==1 and u>1 else 0)
        for k in range(2):
            q=pop((u-1.3-k*.2)/.3)
            if q>0: c.save(); c.translate(270+k*250,800); c.scale(q,q); gun(c,0,0,1.0); c.restore()
        q=pop((u-2.0)/.3)
        if q>0:
            c.save(); c.translate(805,800); c.scale(q,q); rect(c,-115,-130,230,130,WOOD,8); rect(c,-115,-130,230,26,WOOD2,6); text(c,'10,000',0,-34,58,CREAM)
            for k in range(6): rect(c,-93+k*33,-172,18,42,GOLD,4); poly(c,[(-93+k*33,-172),(-84+k*33,-200),(-75+k*33,-172)],'#c9713f',1,4)
            c.restore()
        tag(c,'3 MEN' if u<1.3 else '2 GUNS' if u<2.0 else '10,000 BULLETS',540,310,(u-(.5 if u<1.3 else 1.25 if u<2 else 1.95))/.25,92,NAVY)
def s3(c,t,T,st):
    b=st[1]
    if t<b:
        outback(c,t,900); k=ease((t-.4)/.6); y0=1270-630*1.0
        farmer(c,300,1270,1.62,0,0,0); emu(c,650,1270,1.36,t*2,0,1,0,0,(t%1.6)<.12)
        for q in range(15): 
            if q/15<k: stroke(c,[(130+q*56,640),(160+q*56,640)],RED,10)
        tag(c,'UP TO 1.9 METERS',540,330,(t-.5)/.3,82,NAVY)
    else:
        u=t-b; sky(c,t=t*4); 
        for k in range(8):
            x=(k*190-t*420)%1500-200; h=190+(k*67)%150; rect(c,x,860-h,150,h+20,['#d9956b','#e6b58a','#c97b5a'][k%3],6); rect(c,x-8,846-h,166,22,'#8c4a3d',5)
            for q in range(2): rect(c,x+24+q*62,900-h,38,50,'#8ecbd0',4)
        rect(c,-20,870,W+40,H,'#8b959c',8); rect(c,-20,930,W+40,H,'#4d5a66',8)
        for k in range(8): x=(k*200-t*900)%1600-200; rect(c,x,1105,110,18,CREAM,0)
        cx=330+30*sin(u*2); c.save(); c.translate(cx,1075+4*sin(t*22)); rect(c,-175,-110,350,75,'#2b6cb0',8); poly(c,[(-90,-110),(-60,-190),(70,-190),(110,-110)],'#2b6cb0',1,8); poly(c,[(-66,-114),(-44,-172),(0,-172),(0,-114)],CREAM,1,5); poly(c,[(14,-114),(14,-172),(58,-172),(84,-114)],CREAM,1,5); circ(c,165,-85,14,'#ffe9b8',4)
        for x in(-110,110): circ(c,x,-32,38,NAVY); circ(c,x,-32,17,CREAM); stroke(c,[(x,-32),(x+16*cos(t*20),-32+16*sin(t*20))],NAVY,5)
        c.restore(); emu(c,560+70*u/(T-b),1290,1.05,t*17,1,1); dust(c,430,1290,t,1.2)
        tag(c,'50 KM/H',540,330,(u-.3)/.3,110)
def s4(c,t,T,st):
    b,d=st[1],st[2]; outback(c,t,720); ell(c,650,960,350,95,WOOD2,8); ell(c,650,955,325,80,SEA2,0)
    for k in range(4): ell(c,650+40*sin(t+k),955,300-70*k,68-17*k,CREAM,0,.13)
    run=ease((t-d+.1)/.25)
    for k in range(11):
        r=k//4; tx=(420+k%4*170+r*40); y=(880,1010,1110)[r]; s=(.52,.66,.78)[r]; i=ease((t-k*.07-.2)/(b-.2)); x=tx+620*(1-i)+(1 if 0 else 0); fc=-1; g=.7*(1-i)
        if run>0: v=max(0,t-d); dr=1 if k%3 else -1; x=tx+dr*v*(620+k*25); y=y-(k%4)*8*min(1,v); fc=dr; g=run
        emu(c,x,y,s,t*(15 if run else 8)+k,g,fc,0,.7 if (run==0 and i>=1 and k%3==0) else 0)
        if run>0: dust(c,x-fc*50,y,t*fc if fc>0 else -t,s)
    jam=b+1.15
    if b+.35<t<d-.25:
        for k in range(3):
            f=((t-b)*5+k/3)%1; 
            if t<jam-.1: stroke(c,[(400+240*f,1070-60*f),(440+240*f,1060-60*f)],GOLD,9,1-f)
    gun(c,270,1235,1.15,-.12); soldier(c,110,1300,1.0,0,0,1,.45,1 if t>d-.4 else 0)
    if t>d-.45:
        for k in range(5): f=((t)*.8+k/5)%1; circ(c,255+30*sin(k*2+t),1060-240*f,20+36*f,'#8b959c',0,.75*(1-f))
    bush(c,90,1330,1.15,t); bush(c,340,1345,1.05,t,'#5f7f3d'); 
    tag(c,'QUIET...',540,310,(t-.3)/.3,88,NAVY) if t<b else tag(c,'1,000 EMUS',540,310,(t-b)/.3,92,NAVY) if t<d else tag(c,'GUN JAMMED!',540,310,(t-d)/.25,96)
def s5(c,t,T,st):
    b,d=st[1],st[2]; outback(c,t,760)
    for k in range(7): x=(k*230-t*640)%1600-250; bush(c,x,800+(k%2)*22,.55,0,BUSH)
    away=ease((t-b)/1.6)*(1); 
    for k,(x,y,s) in enumerate(((640,940,.62),(840,1000,.72),(700,1110,.85))): emu(c,x+away*(190+60*k),y,s,t*17+k*2,1,1); dust(c,x+away*(190+60*k)-70,y,t,.8,4)
    amp=(5 if t<b else 9 if t<d else 24); j=amp*sin(t*19); a=.0+.004*amp*sin(t*13); x=300-50*away
    dust(c,x-180,1290,t,1.7,7)
    c.save(); c.translate(x,1235+j); c.rotate(a)
    rect(c,-225,-150,265,95,KHAKI,8); [stroke(c,[(-225+q*66,-146),(-225+q*66,-60)],'#7d6f41',6) for q in(1,2,3)]
    c.save(); c.translate(-95,-150-(abs(j)*1.6 if t>=d else 0)); c.rotate(a*3); soldier(c,-55,20,.72,0,0,1,.4+(.6*abs(sin(t*9)) if t>=d else 0),1 if t>=b else 0); gun(c,45,10,.8,-.05+a*6); c.restore()
    rect(c,-225,-150,265,95,KHAKI,8); [stroke(c,[(-225+q*66,-146),(-225+q*66,-60)],'#7d6f41',6) for q in(1,2,3)]
    poly(c,[(40,-55),(40,-250),(135,-250),(160,-150),(250,-140),(250,-55)],'#7f9150',1,8); poly(c,[(62,-165),(62,-228),(122,-228),(138,-165)],'#bfe6ea',1,6); circ(c,238,-105,15,'#ffe9b8',4); c.restore()
    for q in(-140,165):
        c.save(); c.translate(x+q,1240+.4*j+(12*sin(t*23+q) if t>=d else 0)); circ(c,0,0,50,NAVY); circ(c,0,0,25,CREAM,5); [stroke(c,[(0,0),(21*cos(t*18+z*pi/2),21*sin(t*18+z*pi/2))],NAVY,5) for z in range(4)]; c.restore()
    for k in range(9): xx=(k*170-t*900)%1500-150; ell(c,xx,1310+(k%3)*6,42,15,SOIL2,5)
    tag(c,'PLAN B',540,310,t/.3,100,NAVY) if t<b else tag(c,'TOO SLOW',540,310,(t-b)/.3,100) if t<d else tag(c,'TOO BUMPY',540,310,(t-d)/.3,100)
def s6(c,t,T,st):
    b=st[1]; outback(c,t,740); sp=ease((t-.3)/1.3)
    for g,(gx,gy,s) in enumerate(((230,900,.5),(850,880,.48),(300,1240,.72))):
        for k in range(3): x=540+(gx-540)*sp+(k-1)*170*s*(1+.5*sp); emu(c,x,(1000+(gy-1000)*sp)+(k%2)*34,s,t*(12 if sp<1 else 2)+k+g,.8*(1-sp),1 if gx>540 else -1,0,(1 if (sp>=1 and k!=1) else 0)*(.5+.5*sin(t*2.2+k)))
    hx=ease((t-b+.5)/.6)
    c.new_path(); c.move_to(520,1330); c.curve_to(640,1040,860,1040,1010,1330); c.close_path(); shape(c,SOIL2,8)
    emu(c,770,1125+260*(1-hx),1.15,0,0,1 if sin(t*2.6)>0 else -1) if hx>0 else None
    c.save(); c.rectangle(480,1118,600,220); c.clip(); c.new_path(); c.move_to(520,1330); c.curve_to(640,1040,860,1040,1010,1330); c.close_path(); shape(c,SOIL2,8); c.restore()
    rect(c,-20,1326,W+40,H,SOIL,0)
    if t>b+.2:
        f=1 if sin(t*2.6)>0 else -1; hhx,hhy=770+f*152,1125-466
        for q in range(3): c.new_path(); a0=(0 if f>0 else pi); c.arc(hhx+f*60,hhy,50+q*34+20*((t*1.5)%1),a0-.5,a0+.5); col(c,CREAM,.9-.25*q); c.set_line_width(9); c.stroke()
    tag(c,'EMUS SPLIT UP',540,310,(t-.2)/.3,88,NAVY) if t<b else tag(c,'LOOKOUT',540,310,(t-b)/.3,100)
def s7(c,t,T,st):
    b=st[1]; outback(c,t,780,'#e9a15b','#fbe3b4'); 
    n=int(2500*ease((t-.4)/1.3))
    for k in range(int(46*ease((t-.3)/1.4))):
        r=0; q=k
        while q>=10-r: q-=10-r; r+=1
        x=310+q*50+r*25; y=1290-r*44; c.save(); c.translate(x,y); c.rotate(((k*37)%7-3)*.09); rect(c,-22,-20,44,34,GOLD,5); ell(c,0,-20,22,8,'#8a5a1c',4); c.restore()
    if t<b:
        soldier(c,150,1290,1.05,0,0,1,0,1); [emu(c,x,910+q*8,.5,t*2+x,0,-1) for q,x in enumerate((760,890,620))]
    else:
        u=t-b; [soldier(c,170-u*120+k*150,1290-k*45,.95-.1*k,t*9+k,.8,-1,0,1) for k in range(3)]
        for k,x in enumerate((640,790,920)): emu(c,x-60*ease(u/1.2),1010+k*110,.72+.12*k,t*6+k,.35,-1)
        c.save(); c.translate(450-u*120,1200); c.rotate(.1*sin(t*6)); stroke(c,[(0,0),(0,-250)],WOOD2,14); poly(c,[(0,-250),(150,-236+8*sin(t*8)),(140,-150+8*sin(t*8)),(0,-160)],'#ffffff',1,7); c.restore()
    tag(c,f'{max(n,1):,} BULLETS',540,310,(t-.2)/.3,92,NAVY) if t<b else tag(c,'RETREAT!',540,310,(t-b)/.25,108)
def s8(c,t,T,st):
    b=st[1]; c.set_source_rgba(*hexc('#3f6b57')); c.paint()
    for k in range(6): rect(c,k*200-20,0,110,1000,'#4a7a64',0)
    for x in(130,950): rect(c,x-48,380,96,700,'#e8dcc0',7); rect(c,x-66,350,132,40,'#e8dcc0',7)
    rect(c,-20,1000,W+40,H,'#6b3720',8)
    if t<b:
        c.save(); c.translate(540,1130); c.scale(1.55,1.55); person(c,0,0,1,'#3b3f73',0,None,0,1,.6+.4*sin(t*9)); poly(c,[(-16,-222),(16,-222),(0,-150)],CREAM,1,4); poly(c,[(-8,-215),(8,-215),(0,-160)],RED,1,3); stroke(c,[(-46,-318),(-20,-335),(40,-322)],'#8b959c',20); c.restore()
        rect(c,330,900,420,330,WOOD,9); rect(c,300,870,480,46,WOOD2,8); circ(c,540,1060,60,GOLD,7)
        for k in range(4): farmer_=person(c,150+k*260,1400,1.05,['#7a2e4d','#55707a','#4a7c59','#2b6cb0'][k],0,None,0,1,.5+.5*sin(t*10+k))
        tag(c,'IN PARLIAMENT',540,300,t/.3,84,NAVY)
    else:
        u=t-b
        for q in range(8): a=q*pi/4+t*.3; poly(c,[(540,800),(540+1100*cos(a-.12),800+1100*sin(a-.12)),(540+1100*cos(a+.12),800+1100*sin(a+.12))],'#ffe9b8',.16,0)
        for x,y,w,h,n in((230,1130,230,170,'2'),(540,1050,240,250,'1'),(845,1170,230,130,'3')): rect(c,x-w/2,y,w,h,CREAM,8); text(c,n,x,y+100,90,RED)
        for k,(x,y,s) in enumerate(((215,1130,.98),(520,1050,1.15),(830,1170,.92))): emu(c,x,y-abs(sin(t*5+k))*14,s,t*2+k,0,1,(u-.35-k*.2)/.3)
        for k in range(22): f=(t*.45+k*.137)%1; c.save(); c.translate((k*197)%1000+40,220+1080*f); c.rotate(t*3+k); rect(c,-10,-6,20,12,[RED,GOLD,'#8ecbd0',CREAM][k%4],0); c.restore()
        tag(c,'MEDALS FOR EMUS',540,300,u/.3,84)
def s9(c,t,T,st):
    b,d=st[1],st[2]
    if t<b:
        outback(c,t,780,'#e9825b','#fbd9a0'); u=t/b
        for k in range(3): soldier(c,820-360*u-k*180,1270-k*30,.95-.06*k,t*8+k,.7,-1,0,1)
        emu(c,900,1290,1.15,t*2,0,-1,0,0,(t%1.3)<.12); tag(c,'DECEMBER 1932',540,310,(t-.8)/.3,84,NAVY)
    else:
        c.set_source_rgba(*hexc('#d9b98a')); c.paint(); rect(c,-20,1080,W+40,H,WOOD,8)
        for k in range(5): stroke(c,[(0,1130+k*80),(1080,1125+k*80)],WOOD2,5)
        for k,yr in enumerate(('1934','1943','1948')):
            i=ease((t-b-.3-k*.35)/.35); c.save(); c.translate((250,540,830)[k],760+(k%2)*70-900*(1-i)); c.rotate((-.07,.03,.08)[k]); rect(c,-130,-190,260,380,'#fffaf0',7); text(c,yr,0,-105,66,NAVY)
            for q in range(4): stroke(c,[(-90,-50+q*44),(90-(q==3)*70,-50+q*44)],'#8b959c',8)
            z=(t-d-.15-k*.22)/.18
            if z>0: g=1+1.4*(1-min(1,z)); c.rotate(-.25); c.scale(g,g); rect(c,-105,-60,210,110,'#fffaf0',0); c.new_path(); c.rectangle(-105,-60,210,110); col(c,RED); c.set_line_width(13); c.stroke(); text(c,'NO',0,30,96,RED)
            c.restore()
        tag(c,'REMATCH?',540,310,(t-b)/.3,96,NAVY) if t<d else tag(c,'NO. NO. NO.',540,310,(t-d-.1)/.3,100)
        farmer(c,170,1320,1.0,0,1-ease((t-d)/.4),1 if t>d else 0); p=ease((t-d-.7)/.5); emu(c,930-60*p+300*(1-p),1330,1.0,t*3,0,-1,1,0,(t%1.1)<.12)
L=lambda *a:[(x,x) if isinstance(x,str) else x for x in a]
SCENES=[dict(draw=s0,lines=L('Australia once sent its army to fight birds.','And the birds won.'),hold=.4),
dict(draw=s1,lines=L(('Western Australia, nineteen thirty-two.','Western Australia, 1932.'),('About twenty thousand eemews invade the wheat fields.','About 20,000 emus invade the wheat fields.'))),
dict(draw=s2,lines=L('The farmers ask for machine guns.',('They get three men, two guns, and ten thousand bullets.','They get three men, two guns, and 10,000 bullets.')),hold=.2),
dict(draw=s3,lines=L(('But an eemew can be as tall as a grown man.','But an emu can be as tall as a grown man.'),'And it runs as fast as a car in town.')),
dict(draw=s4,lines=L('The soldiers hide near a dam.',('About a thousand eemews walk right up.','About a thousand emus walk right up.'),'Then the gun jams.'),hold=.5),
dict(draw=s5,lines=L('Next idea: a gun on a truck.','But the truck is too slow.','And it is so bumpy that nobody can aim.')),
dict(draw=s6,lines=L('The birds split up into small groups.','Observers said each group even had its own lookout.')),
dict(draw=s7,lines=L(('After a week, about twenty-five hundred bullets are gone.','After a week, about 2,500 bullets are gone.'),'Most of the birds are not. The army pulls back.'),hold=.2),
dict(draw=s8,lines=L('In parliament, one politician joked about medals.',('Give them to the eemews, he said. They have won every round so far.','Give them to the emus, he said. They have won every round so far.'))),
dict(draw=s9,lines=L('After a second try, the soldiers went home in December.','Later, farmers asked for a rematch. Three times.','The government said no. Every time.'),hold=.5)]
_w=lambda d:np.sin(np.linspace(0,pi,int(d*SR)))**2
def sfx(x):
    s=[q['starts'] for q in x]; th=lambda d,lo,hi,k:noise(d,lo,hi,k)*np.exp(-np.linspace(0,7,int(d*SR)))
    return [(0,s[0][1]+.2,noise(1.2,150,1200,1)*_w(1.2),.16),(1,.1,noise(4,60,350,2)*_w(4),.22),(3,s[3][1],noise(2.2,80,700,3)*_w(2.2),.15)]+[(4,s[4][2]-.05,th(.3,600,3500,5),.4),(4,s[4][2]+.2,noise(1.3,80,500,6)*_w(1.3),.3)]+[(5,.1,noise(5.5,50,300,7)*_w(5.5),.2)]+[(9,s[9][2]+.3+k*.22,th(.2,60,700,20+k),.55) for k in range(3)]
QUIET=[]
