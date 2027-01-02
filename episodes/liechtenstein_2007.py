# 1 March 2007: about 170 Swiss soldiers get lost at night and walk into Liechtenstein by accident.
from lib import *
META=dict(title='Switzerland Invaded a Country. Nobody Noticed.')
GREEN,GREEN2,NIGHT='#6b7f4a','#55683f','#1b2a4a'; LB='#2b4fa0'
def swiss(c,x,y,w,t=0):
    h=w*.8; rect(c,x-w/2,y-h/2,w,h,RED,7); b=w*.16; rect(c,x-b/2,y-h*.33,b,h*.66,'#ffffff',0); rect(c,x-h*.33,y-b/2,h*.66,b,'#ffffff',0)
def liech(c,x,y,w):
    h=w*.8; rect(c,x-w/2,y-h/2,w,h/2,LB,0); rect(c,x-w/2,y,w,h/2,RED,0)
    k=w/260; cx,cy=x-w*.25,y-h*.22; poly(c,[(cx-34*k,cy+20*k),(cx-42*k,cy-16*k),(cx-18*k,cy),(cx,cy-28*k),(cx+18*k,cy),(cx+42*k,cy-16*k),(cx+34*k,cy+20*k)],GOLD,1,4*k+1)
    c.new_path(); c.rectangle(x-w/2,y-h/2,w,h); col(c,NAVY); c.set_line_width(7); c.stroke()
def pole(c,x,y,f,w,h=420): stroke(c,[(x,y),(x,y-h)],NAVY,18); stroke(c,[(x,y),(x,y-h)],'#aeb6ba',9); f(c,x+w/2+6,y-h+w*.4,w)
def soldier(c,x,y,s,ph,run_=.55,face=1,mood=0,wave=0,pack=1):
    b=abs(sin(ph))*16*s*run_
    if pack: c.save(); c.translate(x,y-b); c.scale(s*face,s); rrect(c,-86,-240,62,112,18,'#8a7a4a',7); rrect(c,-92,-266,74,32,14,'#a99a64',6); c.restore()
    jog(c,x,y,s,GREEN,ph,run_,GREEN2,1,.05,face,'helm',mood,None,'#f3c49b',wave)
def nsky(c,t=0,moon=True):
    g=cairo.LinearGradient(0,0,0,1200); g.add_color_stop_rgba(0,*hexc('#101b33')); g.add_color_stop_rgba(1,*hexc('#3e567f')); c.set_source(g); c.paint()
    if moon: circ(c,860,420,70,'#f5ecd0'); circ(c,890,400,62,'#22304f')
def peaks(c,y,h1='#2c3f60',h2='#dfe8ec',off=0,s=1):
    for x,w,h in((60,330,430),(420,360,560),(800,340,470),(1120,330,540)):
        x-=off; h*=s; poly(c,[(x-w,y),(x,y-h),(x+w,y)],h1,1,7); poly(c,[(x-w*.24,y-h*.76),(x,y-h),(x+w*.24,y-h*.76),(x+w*.09,y-h*.70),(x-.02*w,y-h*.78),(x-w*.12,y-h*.69)],h2,1,5)
def rain(c,t,n=46,a=.55,top=0,bot=1700):
    for k in range(n): x=(k*197-t*260)%1200-40; y=top+(k*353+t*1500)%(bot-top); stroke(c,[(x,y),(x-12,y+56)],'#a9c8e0',5,a)
def fir(c,x,y,s=1,h='#24483f'):
    rect(c,x-9*s,y-30*s,18*s,34*s,WOOD2,4)
    for k in range(3): w=(66-k*15)*s; poly(c,[(x-w,y-(25+k*44)*s),(x+w,y-(25+k*44)*s),(x,y-(110+k*44)*s)],h,1,5)
def s0(c,t,T,st):
    b=st[1]; cam(c,1.0+.03*t/T); sky(c,t=t); peaks(c,1120,'#7f96a8','#ffffff'); rect(c,-20,1110,W+40,H,'#8fbf73',8)
    for k in range(9): stroke(c,[(560+k*12,1130+k*90),(566+k*12,1175+k*90)],'#ffffff',14)
    pole(c,120,1120,swiss,200,520); pole(c,690,1120,liech,240,560)
    for k in range(5): soldier(c,-620+k*170+230*t,1290,1.05,t*8+k*.0)
    tag(c,'2007: INVASION!' if t<b else 'OOPS...',540,300,t/.3 if t<b else (t-b)/.3,92 if t<b else 130,RED if t<b else NAVY)
def s1(c,t,T,st):
    b=st[1]; nsky(c,moon=False); peaks(c,1130,off=(t*12)); off=t*150
    for k in range(7): fir(c,(k*190-off*.7)%1330-120,1130,1.35)
    rect(c,-20,1120,W+40,H,'#2f4a3c',8)
    for k in range(4):
        x=170+k*245+12*sin(t+k); soldier(c,x,1290,1.15,t*7+k*1.1,mood=1 if t>b else 0)
    rain(c,t,60 if t>b else 20,.65 if t>b else .3)
    tag(c,'ABOUT 170 SOLDIERS' if t<b else 'DARK AND WET',540,300,t/.3 if t<b else (t-b)/.3,84,NAVY if t<b else '#2b6cb0')
def path(u):
    return 130+u*800, 1200-430*ease(u*1.15)+70*sin(u*7)
def s2(c,t,T,st):
    b=st[1]
    if t<b:
        c.set_source_rgba(*hexc('#3b5b48')); c.paint(); poly(c,[(600,-20),(520,300),(640,620),(540,900),(660,1250),(600,1940),(1100,1940),(1100,-20)],'#56754f',1,0)
        B=[(600,-20),(520,300),(640,620),(540,900),(660,1250),(600,1940)]
        c.new_path(); c.move_to(*B[0]); [c.line_to(*p) for p in B[1:]]; c.set_dash([34,30]); col(c,'#ffffff'); c.set_line_width(11); c.stroke(); c.set_dash([])
        for x,y in((110,520),(260,690),(400,470),(820,560),(960,760),(760,1230),(960,1150),(330,1010),(80,860),(900,960)): fir(c,x,y,.85,'#2f5a44')
        text(c,'SWITZERLAND',280,410,54,'#ffffff',NAVY,12); text(c,'LIECHTENSTEIN',800,410,48,'#ffffff',NAVY,12)
        u=min(1,t/(b-.1))
        for k in range(int(u*34)): p=path(k/34); q=path((k+1)/34); a=math.atan2(q[1]-p[1],q[0]-p[0]); d=13 if k%2 else -13; c.save(); c.translate(p[0]-d*sin(a),p[1]+d*cos(a)); c.rotate(a); ell(c,0,0,15,8,CREAM,0); c.restore()
        for k in range(5):
            v=max(0,u-k*.05); x,y=path(v); circ(c,x,y,27,GREEN2,6); circ(c,x-4,y-5,10,GREEN)
        rain(c,t,26,.3); tag(c,'WRONG TURN',540,290,(t-.9)/.3,88)
    else:
        u=t-b; nsky(c); peaks(c,1130); rect(c,-20,1120,W+40,H,'#2f4a3c',8); [fir(c,x,1135,1.3) for x in(60,200,900,1030)]
        k=ease(u/.25); al=.95*k
        for q in range(7): stroke(c,[(540+(q-3)*52,1260-(0)),(540+(q-3)*52,930)],'#cfe0ee',9,al) if int(u*9+q)%7>1 else None
        c.set_dash([22,18]); stroke(c,[(370,990),(710,990)],'#cfe0ee',9,al); stroke(c,[(370,1170),(710,1170)],'#cfe0ee',9,al); c.set_dash([])
        rrect(c,370,570,340,150,20,'#2c3f60',7); text(c,'BORDER?',540,668,62,'#cfe0ee')
        j=pop((u-.5)/.3)
        if j>0: c.save(); c.translate(540,1060); c.scale(j,j); [stroke(c,[(-190,d*200),(190,-d*200)],NAVY,54) for d in(-1,1)]; [stroke(c,[(-190,d*200),(190,-d*200)],RED,34) for d in(-1,1)]; c.restore()
        soldier(c,-120+190*u,1300,.95,u*8); tag(c,'NOT MARKED',540,300,(u-.5)/.3,92)
def s3(c,t,T,st):
    b=st[1]; o=ease((t-b-.25)/.5)
    c.set_source_rgba(*hexc('#24365a')); c.paint(); rect(c,-20,1210,W+40,H,'#33495f',8)
    for k in range(8): stroke(c,[(-20,330+k*125),(1100,330+k*125)],'#2c426b',6)
    rect(c,410,560,420,650,'#ffe9b8',12)
    c.save(); c.rectangle(416,566,408,638); c.clip(); rect(c,400,1120,440,100,'#c98b5a',5)
    rrect(c,450,960,340,170,34,'#4a9a7a',8)
    for k,(x,h,hr) in enumerate(((545,RED,'#4a2f22'),(700,'#d97b3a','#d9a441'))):
        person(c,x,1185,.88,h,0,None,0,1,0,1 if False else 0); y=1185-275*.88-28; stroke(c,[(x-36,y-8),(x,y-26),(x+36,y-8)],hr,24); ell(c,x,1185-242*.88,10,12,'#8a2f2f',4)
    rrect(c,430,1085,380,60,24,'#3f8a6c',7); c.restore()
    w=420*(1-.86*o); poly(c,[(410,560),(410+w,560+70*o*(o>0)),(410+w,1210+60*o),(410,1210)],WOOD,1,10)
    if o<.9: circ(c,410+w*.86,905,20,GOLD,6)
    poly(c,[(380,540),(860,540),(800,450),(440,450)],'#55707a',1,8)
    if o>0: poly(c,[(440,1216),(820,1216),(1000,1400),(300,1400)],'#ffe9b8',.25*o,0)
    x=170+75*ease(t/1.6); jog(c,x,1300,1.45,'#2b6cb0',t*6,.45*(1-ease((t-1.3)/.4)),'#3b3f73',1,.03,1,None,1 if t<b else 2,None,wave=1 if t>b+.1 else 0)
    if t>b+.7: tag(c,"HI, HONEY... OH.",540,300,(t-b-.7)/.3,80)
    else: [text(c,'z',900+40*k,(380-60*((t*.6+k*.3)%1)),60+10*k,'#a9c8e0') for k in range(0)]; circ(c,900,300,58,'#f5ecd0'); circ(c,926,284,52,'#24365a')
def s4(c,t,T,st):
    b,d=st[1],st[2]; nsky(c); tv=170; off=tv*min(t,b)-(tv*1.6*(t-d-.35) if t>d+.35 else 0); peaks(c,1130,off=off*.1)
    for k in range(7): fir(c,(k*190-off*.7)%1330-120,1130,1.3)
    rect(c,-20,1120,W+40,H,'#2f4a3c',8); [ell(c,(k*230-off)%1500-150,1345,60,14,'#3d5c4b',0) for k in range(7)]
    back=t>d+.35; fc=-1 if back else 1; mv=.55 if (t<b or back) else 0
    for k in range(3): soldier(c,190+k*200,1290,1.1,t*(7 if t<b else 10)+k*1.1,mv,fc,0 if t<b else 1)
    lx=850; soldier(c,lx,1290,1.35,t*(7 if t<b else 10),mv,fc,0 if t<b else 1)
    if b<t<=d+.35:
        k=pop((t-b)/.3); c.save(); c.translate(800,1040); c.scale(k,k); c.rotate(-.08); [poly(c,[(-150+q*75,-70+(q%2)*16),(-75+q*75,-70+((q+1)%2)*16),(-75+q*75,80+((q+1)%2)*16),(-150+q*75,80+(q%2)*16)],CREAM if q%2 else '#f0dcae',1,6) for q in range(4)]; stroke(c,[(-110,50),(-40,0),(20,30),(70,-20)],RED,9); text(c,'?',105,55,80,NAVY); c.restore()
        text(c,'!',lx+20,760-10*sin(t*12),170,GOLD,NAVY,18); [text(c,'?',190+k*200,830-10*sin(t*9+k),90,'#ffffff',NAVY,12) for k in range(3)]
    if t<b: tag(c,f'{int(1000*ease(t/(b-.5)))} METERS',540,300,t/.3,92,NAVY)
    elif t<d+.35: tag(c,'WRONG COUNTRY!',540,300,(t-b)/.3,88)
    else: tag(c,'HEAD HOME!',540,300,(t-d-.35)/.3,92,'#3f7d53')
def s5(c,t,T,st):
    b=st[1]
    if t<b:
        c.set_source_rgba(*hexc('#d8c79a')); c.paint(); rect(c,-20,1060,W+40,H,'#a5673f',9); k=pop(t/.4); c.save(); c.translate(530,700); c.scale(k+.001,k+.001); c.rotate(-.12+.015*sin(t*3))
        poly(c,[(-420,-30),(-250,-45),(-230,45),(-280,45),(-400,90),(-430,80)],GREEN2,1,9); rect(c,-255,-60,420,100,GREEN,9); rect(c,160,-38,180,44,GREEN2,8); rect(c,335,-26,120,20,NAVY,0); rect(c,-130,-100,230,36,NAVY,0); poly(c,[(-190,40),(-130,40),(-160,150),(-215,150)],GREEN2,1,8)
        c.save(); d=150*ease((t-1.3)/.5); c.translate(0,d); poly(c,[(-60,42),(40,42),(64,190),(-28,200)],'#8b959c',1,9); c.restore(); c.restore()
        for q in range(5):
            p=pop((t-1.9-q*.07)/.25); x=300+q*120
            if p>0: c.save(); c.translate(x,1190); c.scale(p,p); c.new_path(); c.move_to(-20,60); c.line_to(-20,-20); c.curve_to(-18,-60,-6,-76,0,-84); c.curve_to(6,-76,18,-60,20,-20); c.line_to(20,60); c.close_path(); c.set_dash([12,10]); col(c,CREAM); c.set_line_width(7); c.stroke(); c.set_dash([]); c.restore()
        tag(c,'0 BULLETS',540,300,(t-1.5)/.3,110)
    else:
        u=t-b; sky(c,t=t); peaks(c,1120,'#7f96a8','#ffffff'); rect(c,-20,1110,W+40,H,'#8fbf73',8); rect(c,240,720,600,400,'#e8d5b0',10); poly(c,[(200,720),(880,720),(780,560),(300,560)],'#8c4a3d',1,10)
        rect(c,440,850,200,270,NAVY,8); [rect(c,x,820,90,100,'#5a6b7a',7) for x in(300,690)]; rrect(c,350,630,380,86,12,CREAM,7); text(c,'ARMY',540,695,70,NAVY)
        for q in range(4): a=pi/2*q/3; stroke(c,[(446,856),(446+130*cos(a),856+130*sin(a))],'#dfe8ec',4)
        for r in(50,95): c.new_path(); c.arc(446,856,r,0,pi/2); col(c,'#dfe8ec'); c.set_line_width(4); c.stroke()
        y=930+60*sin(u*2.2); stroke(c,[(570,856),(570,y)],'#dfe8ec',4); circ(c,570,y+16,18,'#ffffff',0); [circ(c,570+d*7,y+12,4,NAVY) for d in(-1,1)]; [stroke(c,[(570+d*14,y+16),(570+d*34,y+6+q*14)],'#ffffff',4) for d in(-1,1) for q in range(3)]
        x=(u*300)%1500-150; [circ(c,x+dx*.5,1230+dy*.5-20*abs(sin(u*6)),r*.6,'#b98a3c',5) for dx,dy,r in((0,0,70),(30,10,50))]; [stroke(c,[(x+50*cos(a+u*6),1230-20*abs(sin(u*6))+40*sin(a+u*6)),(x+50*cos(a+2.4+u*6),1230-20*abs(sin(u*6))+40*sin(a+2.4+u*6))],WOOD,5) for a in(0,1.6,3.2)]
        pole(c,930,1120,liech,0.1,1) if 0 else None; tag(c,'NO ARMY EITHER',540,300,(u-.3)/.3,88,NAVY)
def house(c,x,y,s,h,lit=0):
    rect(c,x-80*s,y-130*s,160*s,130*s,h,6); poly(c,[(x-105*s,y-125*s),(x,y-225*s),(x+105*s,y-125*s)],'#6b3b36',1,6); [rect(c,x+d*40*s-19*s,y-92*s,38*s,40*s,'#ffe3a8' if lit else '#2c3f60',4) for d in(-1,1)]
def s6(c,t,T,st):
    b,d=st[1],st[2]
    if t<d:
        nsky(c); peaks(c,1000,s=.8); poly(c,[(520,1130),(700,830),(1000,800),(1120,1130)],'#3b5b48',1,7)
        rect(c,760,640,130,170,'#b9ad98',7); rect(c,880,700,120,110,'#a99d88',7); poly(c,[(745,645),(825,540),(905,645)],'#6b3b36',1,7); [rect(c,x,690,24,40,'#2c3f60',4) for x in(790,840,930)]
        rect(c,-20,1120,W+40,H,'#2f4a3c',8)
        for k,(x,s,h) in enumerate(((140,1.25,'#8a8fa8'),(400,1.45,'#a3937f'),(680,1.2,'#8fa0a0'),(930,1.35,'#9a8a90'))):
            house(c,x,1190,s,h)
            for q in range(3): f=(t*.45+q/3+k*.2)%1; text(c,'z',x+60+50*f+14*sin(f*7),1190-230*s-190*f,int(40+45*f),'#dfe8ec',NAVY,8)
        for k in range(4): soldier(c,-250+k*120+210*t,1330,.55,t*9+k)
        tag(c,'STRANGEST PART' if t<b else 'NOBODY NOTICED',540,290,t/.3 if t<b else (t-b)/.3,86,NAVY if t<b else RED)
    else:
        u=t-d; c.set_source_rgba(*hexc('#e9cfa8')); c.paint(); [rect(c,k*120,0,54,1150,'#e2c497',0) for k in range(9)]; rect(c,-20,1150,W+40,H,'#a5673f',9)
        liech(c,800,620,250); swiss(c,270,620,230)
        bow=.32*ease((u-.5)/.4)*(1-.35*sin(u*2.5)); c.save(); c.translate(300,1290); c.rotate(bow*.0); jog(c,0,0,1.5,GREEN,0,0,GREEN2,1,.05+bow,1,None,1); c.restore()
        [ell(c,430+40*q,800-20*((u*1.5+q*.4)%1),8,13,'#8ecbd0',4) for q in range(2)]
        person(c,820,1290,1.5,'#3b3f73',0,None,0,1,.5+.2*sin(u*5)); stroke(c,[(820-60,1290-275*1.5-62),(820,1290-275*1.5-82),(820+60,1290-275*1.5-62)],'#8b959c',24)
        k=pop((u-.5)/.3)
        if k>0: c.save(); c.translate(440,790-60); c.scale(k,k); c.restore()
        tag(c,'"SO... ABOUT LAST NIGHT"',540,300,u/.3,60)
def heli(c,x,y,s,t):
    c.save(); c.translate(x,y+10*sin(t*4)); c.scale(s,s); c.rotate(.05*sin(t*3)); poly(c,[(-90,-30),(-390,-60),(-400,-20),(-90,40)],GREEN2,1,9); poly(c,[(-390,-40),(-440,-130),(-400,-130),(-350,-40)],GREEN,1,8); circ(c,-400,-60,46,'#dfe8ec',5,.6); a=t*25; stroke(c,[(-400-44*cos(a),-60-44*sin(a)),(-400+44*cos(a),-60+44*sin(a))],NAVY,8)
    ell(c,20,0,190,105,GREEN,9); c.new_path(); c.move_to(60,-90); c.curve_to(150,-80,200,-30,205,5); c.line_to(70,5); c.close_path(); shape(c,'#bfe3ea',7); rect(c,-12,-150,24,54,NAVY,0); w=330*abs(cos(t*16))+40; ell(c,0,-152,w,10,NAVY,0); [stroke(c,[(d*80,95),(d*90,140)],NAVY,10) for d in(-1,1)]; stroke(c,[(-140,142),(170,142)],NAVY,14); rrect(c,-60,60,150,42,16,'#8b959c',6); c.restore()
def s7(c,t,T,st):
    b=st[1]; sky(c,t=t); peaks(c,1130,'#7f96a8','#ffffff'); rect(c,-20,1120,W+40,H,'#8fbf73',8)
    if t<b: [rect(c,x,960+10*(k%2),14,170,WOOD2,0) for k,x in enumerate(())]
    person(c,300,1310,1.7,'#3b3f73',0,None,0,1,.3+.25*sin(t*4)); y=1310-275*1.7; stroke(c,[(300-68,y-70),(300,y-94),(300+68,y-70)],'#8b959c',26)
    if t<b:
        house(c,820,1160,1.5,'#e8d5b0',1); tag(c,'NO BIG DEAL',540,300,(t-.5)/.3,96,'#3f7d53')
    else:
        u=t-b; k=ease(u/.5); k2=ease((u-.9)/.5); rrect(c,470,420,560,470,60,CREAM,10); [circ(c,x,yy,r,CREAM,8) for x,yy,r in((480,880,30),(430,930,18))]
        c.save(); rrect(c,470,420,560,470,60,CREAM,0); c.rectangle(478,428,544,454); c.clip(); heli(c,620+190*k,590,.62,t); heli(c,500+190*k,770,.5,t+1); c.restore(); rrect(c,470,420,560,470,60,CREAM,0) if 0 else None
        j=pop((u-1.3)/.3)
        if j>0: c.save(); c.translate(750,655); c.scale(j,j); [stroke(c,[(-190,d*170),(190,-d*170)],NAVY,50) for d in(-1,1)]; [stroke(c,[(-190,d*170),(190,-d*170)],RED,32) for d in(-1,1)]; c.restore()
        tag(c,'COULD BE WORSE',540,300,u/.3,86,'#3f7d53')
def s8(c,t,T,st):
    b,d=st[1],st[2]; sky(c,'#9ccbe0','#f9e2b5',t=t); peaks(c,1000,'#7f96a8','#ffffff'); poly(c,[(-20,1130),(300,1010),(760,980),(1100,1090),(1100,1940),(-20,1940)],'#8fbf73',1,8)
    [rect(c,x,960,18,240,WOOD2,6) for x in(160,480)]; rect(c,130,930,400,40,WOOD,8); [rect(c,120,1120+k*44,420,44,'#c9a86a' if k%2 else '#b9985a',7) for k in range(3)]; poly(c,[(100,740),(560,740),(520,670),(140,670)],GREEN,1,9); [stroke(c,[(x,740),(x,935)],WOOD2,16) for x in(130,530)]
    look=12*sin(t*2)
    for k,x in enumerate((250,410)):
        circ(c,x,870,52,'#f3c49b',7); c.new_path(); c.arc(x,858,60,pi,2*pi); c.close_path(); shape(c,GREEN2,6); stroke(c,[(x-54,930),(x+20,890)],NAVY,30); stroke(c,[(x-54,930),(x+20,890)],GREEN,18)
        rrect(c,x+12+look*.4,848,70,34,10,NAVY,0); circ(c,x+84+look*.4,865,20,'#8ecbd0',6)
    rect(c,-20,1250,W+40,H,'#7aab60',0); 
    if t>d-.1:
        k=pop((t-d+.1)/.35); stroke(c,[(800,1290),(800,1000)],WOOD2,26); c.save(); c.translate(800,900); c.scale(k+.001,k+.001); c.rotate(.04*sin(t*4)); rrect(c,-225,-130,450,250,22,'#ffffff',10); text(c,'WELCOME TO',0,-60,46,NAVY); text(c,'LIECHTENSTEIN',0,0,52,LB); c.save(); c.translate(0,68); liech(c,0,0,100); c.restore(); c.restore()
    else:
        for k in range(3): soldier(c,690+k*130,1290,.8,0,0,-1,0,0,0) if t>b else None
    tag(c,'NOT THE FIRST TIME' if t<b else '1992' if t<d-.1 else 'AGAIN?!',540,290,t/.3 if t<b else (t-b)/.3 if t<d-.1 else (t-d+.1)/.3,76 if t<b else 120,NAVY if t<d-.1 else RED)
def old(c,x,y,s,ph,coat='#3b4f7a',mood=0,run_=.5,wave=0,hat=1):
    jog(c,x,y,s,coat,ph,run_,'#8b959c' if hat else '#a5673f',1,.04,1,None,mood,None,'#f3c49b',wave); b=abs(sin(ph))*16*s*run_
    if hat: c.save(); c.translate(x+22*s,y-b-322*s); c.scale(s,s); poly(c,[(-44,8),(-36,-58),(34,-58),(44,8)],NAVY,1,5); stroke(c,[(-46,10),(66,14)],NAVY,13); circ(c,6,-28,11,GOLD,3); c.restore()
def s9(c,t,T,st):
    b,d=st[1],st[2]; sky(c,'#e9b77b','#f9e2b5',False,t); peaks(c,1120,'#a98a86','#fff3dc',off=t*8); rect(c,-20,1110,W+40,H,'#a9b06a',8)
    if t<d-.15:
        for r,(y,s) in enumerate(((1180,.62),(1300,.85))):
            for k in range(8): x=((k*185+r*80+120*t)%1480)-200; old(c,x,y,s,t*7+k+r)
        n=int(80*ease((t-.9)/1.3)); tag(c,'1866' if t<b else f'{80} WENT TO WAR',540,300,t/.3 if t<b else (t-b)/.3,120 if t<b else 82,NAVY)
    else:
        u=t-d+.15; [old(c,760+k*185+30*u,1300,1.05,u*7+k) for k in range(2)]; [old(c,-60+k*175+30*u,1300,1.05,u*7+k) for k in range(2)] 
        x=480+30*u; old(c,x,1300,1.35,u*7+2,'#3f8a6c',2,.5,1,0)
        c.save(); c.translate(x+10,1300-1.35*325-abs(sin(u*7+2))*11); ell(c,0,0,95,18,GOLD,7); ell(c,0,-26,50,36,GOLD,7); rect(c,-50,-22,100,14,RED,0); c.restore()
        for k in range(20): f=(u*.45+k*.137)%1; c.save(); c.translate((k*211)%1040+20,380+560*f); c.rotate(t*4+k); rect(c,-12,-7,24,14,[RED,GOLD,'#2b6cb0','#4a9a7a'][k%4],0); c.restore()
        tag(c,'81 CAME BACK!',540,300,u/.3,100)
L=lambda *a:[(x,x) if isinstance(x,str) else x for x in a]
SCENES=[dict(draw=s0,lines=L(('Switzerland once invaded another country.','Switzerland once invaded another country.'),'By accident.'),hold=.35),
dict(draw=s1,lines=L(('March, two thousand seven. About a hundred seventy Swiss soldiers are on a night march.','March 2007. About 170 Swiss soldiers are on a night march.'),'It is dark, and it is raining.')),
dict(draw=s2,lines=L(('They take a wrong turn, and walk straight into Lichtenstein.','They take a wrong turn, and walk straight into Liechtenstein.'),'The border there is not even marked.'),hold=.25),
dict(draw=s3,lines=L('It is like walking home in the dark,',"and opening your neighbor's front door."),hold=.5),
dict(draw=s4,lines=L('They march for over a kilometer.','Then they realize: this is not Switzerland!','They turn around and go home.'),hold=.25),
dict(draw=s5,lines=L('They had rifles, but no bullets.',('And Lichtenstein has no army at all.','And Liechtenstein has no army at all.')),hold=.25),
dict(draw=s6,lines=L('The strangest part?',('Nobody in Lichtenstein had noticed.','Nobody in Liechtenstein had noticed.'),'The Swiss had to tell them, and say sorry.'),hold=.2),
dict(draw=s7,lines=L(('Lichtenstein was not angry.','Liechtenstein was not angry.'),'A spokesman said: at least they had no attack helicopters.')),
dict(draw=s8,lines=L('It was not the first time.',('In nineteen ninety-two, Swiss recruits were ordered to set up a lookout post.','In 1992, Swiss recruits were ordered to set up a lookout post.'),'In the wrong country.'),hold=.25),
dict(draw=s9,lines=L(("Lichtenstein's own army last went to war in eighteen sixty-six.","Liechtenstein's own army last went to war in 1866."),('Eighty men left. And legend says,','80 men left. And legend says,'),('eighty-one came back. They had made a friend.','81 came back. They had made a friend.')),hold=.6)]
_w=lambda d:np.sin(np.linspace(0,pi,int(d*SR)))**2
def sfx(x):
    s=[q['starts'] for q in x]; th=lambda d,lo,hi,k:noise(d,lo,hi,k)*np.exp(-np.linspace(0,7,int(d*SR)))
    steps=[(i,a+k*.45,th(.12,80,700,k),.22) for i,a,n in((0,.1,5),(1,.2,9),(4,.2,5)) for k in range(n)]
    return steps+[(1,s[1][1]-.3,noise(2.4,900,6000,1)*_w(2.4),.09),(2,.0,noise(3.2,900,6000,2)*_w(3.2),.06),(3,s[3][1]+.25,noise(.5,250,900,3)*_w(.5),.14),(7,s[7][1]+.1,noise(2.2,60,300,4)*_w(2.2)*(.5+.5*np.sign(np.sin(np.arange(int(2.2*SR))/SR*2*pi*11))),.3)]
QUIET=[]
