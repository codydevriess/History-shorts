# The exploding whale, Florence, Oregon, 1970: half a ton of dynamite versus one dead whale.
from lib import *
META=dict(title='They Blew Up a Whale. It Went Very Wrong.')
WH,WH2,WH3,BEACH,BEACH2,WET,BLUB,BLUB2,OCEAN='#66788a','#8b9cab','#4c5c6c','#ecd3a0','#d8b87c','#c9a869','#e79a94','#c96f6c','#3b8ea5'
def stroke(c,pts,h,w,a=1):
    c.new_path(); c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; col(c,h,a); c.set_line_width(w); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
def shape(c,h,line=7): col(c,h); c.fill_preserve(); col(c,NAVY); c.set_line_width(line); c.stroke()
def ell(c,x,y,rx,ry,h,line=7,a=1):
    c.save(); c.translate(x,y); c.scale(rx,ry); c.new_path(); c.arc(0,0,1,0,2*pi); c.restore(); col(c,h,a)
    if line: c.fill_preserve(); col(c,NAVY); c.set_line_width(line); c.stroke()
    else: c.fill()
def whale(c,x,y,s,hole=0):
    "dode potvis op zijn buik, kop links, oorsprong = midden onder, ca. 840 breed en 250 hoog"
    c.save(); c.translate(x,y); c.scale(s,s)
    poly(c,[(330,-70),(400,-165),(470,-190),(440,-110),(480,-40),(420,-35)],WH3,1,8)
    c.new_path(); c.move_to(-395,-55); c.curve_to(-425,-130,-420,-225,-350,-243); c.curve_to(-200,-275,20,-262,120,-215); c.curve_to(230,-165,300,-115,365,-95); c.curve_to(400,-80,395,-50,350,-42); c.curve_to(240,-15,60,0,-120,0); c.curve_to(-250,0,-370,-8,-395,-55); c.close_path(); shape(c,WH,9)
    c.new_path(); c.move_to(-360,-30); c.curve_to(-250,-70,0,-60,200,-34); c.curve_to(60,-2,-250,2,-360,-30); c.close_path(); col(c,WH2); c.fill()
    c.new_path(); c.move_to(-392,-62); c.curve_to(-330,-50,-250,-62,-195,-84); col(c,NAVY); c.set_line_width(8); c.stroke()
    for q in(-14,14): stroke(c,[(-172-q,-126-14),(-172+q,-126+14)],NAVY,8)
    c.new_path(); c.move_to(-90,-62); c.curve_to(-60,-20,-20,14,40,10); c.curve_to(30,-30,0,-60,-30,-72); c.close_path(); shape(c,WH3,7)
    for q in range(4): stroke(c,[(60+q*48,-180+q*24),(84+q*48,-170+q*24)],WH3,9)
    for q in((-300,-190,16),(-250,-205,9),(-40,-200,13)): circ(c,*q,WH2)
    if hole:
        ell(c,-60,-120,130,85,BLUB,8); ell(c,-60,-115,85,52,BLUB2,5); [stroke(c,[(-60+130*cos(a),-120+85*sin(a)),(-60+165*cos(a),-120+112*sin(a))],NAVY,8) for a in(3.5,4.3,5.2,6.0,.5,2.6)]
    c.restore()
def stink(c,x,y,t,s=1,n=3,h='#7fa65a'):
    for k in range(n):
        f=(t*.45+k/n)%1; xx=x+(k-(n-1)/2)*110*s; yy=y-190*s*f; a=min(1,4*f,3*(1-f))
        c.new_path(); c.move_to(xx,yy)
        for q in range(1,14): c.line_to(xx+22*s*sin(q*.7+t*3+k),yy-q*13*s)
        col(c,h,a); c.set_line_width(17*s); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
def gull(c,x,y,s,t=0,fly=0,face=1,beak=0):
    "voeten op y; fly=1 vliegend"
    c.save(); c.translate(x,y); c.scale(s*face,s); f=sin(t*11)
    if not fly: [stroke(c,[(q,-34),(q,0),(q+16,0)],SUN,7) for q in(-10,14)]
    c.new_path(); c.move_to(-95,-62); c.curve_to(-50,-95,10,-105,34,-128); c.curve_to(40,-165,98,-165,98,-124); c.curve_to(98,-70,50,-28,-10,-30); c.curve_to(-50,-32,-70,-45,-95,-62); c.close_path(); shape(c,'#ffffff',7)
    poly(c,[(94,-138),(140,-124-6*beak),(94,-118)],SUN,1,5); 
    if beak: poly(c,[(94,-118),(132,-104+8*beak),(90,-106)],SUN,1,5)
    circ(c,72,-134,7,NAVY)
    if fly: poly(c,[(-30,-76),(30,-86),(-10,-90-120*f),(-70,-80-150*f)],'#b9c6cf',1,7)
    else: poly(c,[(-88,-62),(-10,-88),(24,-66),(-20,-48)],'#b9c6cf',1,6)
    c.restore()
def beach(c,t,y=1000,top='#9ccfda',bot='#f6e6c4'):
    sky(c,top,bot,False,t); waves(c,y-130,t,OCEAN,8); waves(c,y-80,t*1.2,'#5fb0bf',8,1,1); 
    c.new_path(); c.move_to(0,y); [c.line_to(q,y-26+10*sin(q/90+t*1.5)) for q in range(0,W+30,30)]; c.line_to(W+20,H); c.line_to(0,H); c.close_path(); col(c,CREAM); c.fill()
    c.new_path(); c.move_to(0,y); [c.line_to(q,y-8+10*sin(q/90+t*1.5)) for q in range(0,W+30,30)]; c.line_to(W+20,H); c.line_to(0,H); c.close_path(); col(c,BEACH); c.fill()
    for k in range(20): ell(c,(k*271)%1080,y+90+(k*113)%820,26+k%3*12,6,BEACH2,0,.8)
def helm(c,x,y,s,coat,ph=0,run=0,arm=0,sad=0,face=1,hat=GOLD):
    c.save(); c.translate(x,y); c.scale(face,1); person(c,0,0,s,coat,ph,None,run,1,arm,sad); c.scale(s,s)
    c.new_path(); c.move_to(-60,-302); c.curve_to(-58,-365,58,-365,60,-302); c.close_path(); shape(c,hat,7); stroke(c,[(-72,-300),(74,-300)],NAVY,16); stroke(c,[(-68,-301),(70,-301)],hat,7); c.restore()
def crate(c,x,y,s=1):
    c.save(); c.translate(x,y); c.scale(s,s)
    for q in(-42,0,42): rect(c,q-16,-112,32,60,RED,5); stroke(c,[(q,-112),(q+8,-132)],NAVY,5)
    rect(c,-75,-76,150,76,'#c98b3f',7); stroke(c,[(-70,-38),(70,-38)],WOOD,5); text(c,'TNT' if 0 else 'BOOM',0,-22,38,NAVY); c.restore()
def car(c,x,y,s,sq=0,h=RED):
    "wielen op y; sq = platgedrukt dak"
    c.save(); c.translate(x,y); c.scale(s,s); d=112*sq; b=16*sq
    c.new_path(); c.move_to(-150,-128+b); c.line_to(-105-20*sq,-232+d); c.line_to(80+40*sq,-232+d*1.05); c.line_to(150,-128+b); c.close_path(); shape(c,'#bfe3ea',8)
    stroke(c,[(-15,-230+d),(-10,-130+b)],NAVY,12)
    if sq>.5: [stroke(c,[(q,-122+b),(q+22,-142+b),(q+8,-150+b)],NAVY,5) for q in(-90,-50,40,85)]
    poly(c,[(-300,-128+b),(270,-128+b),(300,-100+b),(300,-42+b),(-300,-42+b),(-310,-100+b)],h,1,9); rect(c,-296,-78+b,592,13,CREAM,3)
    circ(c,282,-104+b,17,'#ffe9a8',5); rect(c,-322,-60+b,60,18,'#aeb6ba',5); rect(c,262,-60+b,60,18,'#aeb6ba',5)
    for q in(-185,180): (ell(c,q,-34+12*sq,46+12*sq,46-12*sq,NAVY,0),ell(c,q,-34+12*sq,22,22-6*sq,CREAM,0))
    c.restore()
def chunk(c,x,y,r,a=0,k=0):
    c.save(); c.translate(x,y); c.rotate(a); p=[(r*(1+.22*sin(q*2.7+k))*cos(q*pi/4),r*(.8+.2*cos(q*1.9+k))*sin(q*pi/4)) for q in range(8)]
    poly(c,p,BLUB,1,max(4,r*.1)); poly(c,[p[4],p[5],p[6],p[7],(r*.3,-r*.25),(-r*.4,-r*.3)],WH,1,max(3,r*.08)); c.restore()
def cloud(c,x,y,r,h,seed=0,a=1):
    P=[(x+r*.75*cos(q*pi/4+seed),y+r*.6*sin(q*pi/4+seed),r*(.5+.12*sin(q*3+seed))) for q in range(8)]
    for q in P: circ(c,q[0],q[1],q[2]+5,NAVY,0,a)
    for q in P: circ(c,*q,h,0,a)
    circ(c,x,y,r*.75,h,0,a)
def blast(c,x,y,u,s=1):
    "u = seconden na de knal"
    g=ease(u/.5); h=690*g*s; f=1-ease((u-1.4)/1.8)*.55
    A=[(x+(k-5.5)*66*g*s,y+10*sin(k*1.7)-(24*g*s if k%3==1 else 0),64*g*s+1,BEACH2 if k%2 else BEACH,k) for k in range(12)]
    B=[(x+m*(30+330*(k/6)**1.3)*g*s+18*sin(k*2.1+u*2+m)*s,y-70*g*s-h*(k/6)*f*(1-.3*abs(m)),(88+34*k/6-14*abs(m))*s*g+1,[BEACH2,BEACH,WET][(k+int(2*m)+2)%3],k+u*.4) for k in range(7) for m in(-1,1,-.5,.5,0)]
    for G in(B,A):
        for q in G: circ(c,q[0],q[1],q[2]*1.12+6,NAVY)
        for q in G: circ(c,q[0],q[1],q[2]*1.12,q[3])
        for q in G: circ(c,q[0]-q[2]*.3,q[1]-q[2]*.3,q[2]*.5,CREAM,0,.35)
    for k in range(20):
        a=-pi/2+(k-9.5)*.115; v=(900+(k*173)%600)*s; tx=x+cos(a)*v*u*.9; ty=y-80+sin(a)*v*u*1.05+620*u*u*s
        chunk(c,tx,ty,(20+(k*37)%28)*s,u*5+k,k)
def s0(c,t,T,st):
    b=st[1]; c.save(); 
    if t>.75: c.translate(12*sin(t*70)*math.exp(-(t-.75)*2.5),14*cos(t*60)*math.exp(-(t-.75)*2.5))
    beach(c,t); u=t-.75
    if u<0: whale(c,520,1170,1.05+.05*sin(t*25)*t); [stroke(c,[(860,1165),(960,1180)],NAVY,8),circ(c,860-60*t,1160,16+8*sin(t*50),SUN)]
    else: blast(c,520,1140,u,.95)
    c.restore()
    if 0<u<.16: rect(c,-20,-20,W+40,H+40,'#ffffff',0)
    helm(c,150,1370,.95,SUN,t*16,1 if u>.2 else 0,1,1 if u>0 else 0,-1); person(c,930,1370,.95,'#2b6cb0',t*16+1,None,1 if u>.2 else 0,1,1,1 if u>0 else 0)
    if t>b: tag(c,'OOPSIE',540,330,(t-b)/.25,130)
def s1(c,t,T,st):
    b=st[1]; beach(c,t); k=ease(t/.9); whale(c,540+260*(1-k),1050,1.12); 
    if t<b:
        tag(c,'OREGON, 1970',540,330,t/.3,88,NAVY); gull(c,170+30*sin(t),600+20*sin(t*2),.9,t,1); gull(c,860-30*sin(t),520+16*sin(t*2+1),.7,t+.4,1,-1)
        person(c,250,1370,.9,'#2b6cb0',0,None,0,1,1); person(c,850,1370,.9,'#7a2e4d',0,None,0,1,.5+.5*sin(t*7))
    else:
        q=ease((t-b)/.6); stink(c,520,760,t,1.15,5); c.save(); c.translate(1300*(1-q)+0,-65); 
        rect(c,130,1180,820,185,GOLD,9); [rect(c,160+n*94,1205,76,72,'#bfe3ea',6) for n in range(7)]; rect(c,835,1205,88,160,'#bfe3ea',6); rect(c,130,1300,700,16,CREAM,0)
        for x in(290,760): circ(c,x,1366,42,NAVY); circ(c,x,1366,18,CREAM)
        c.restore(); tag(c,'14 METERS / 45 FEET',540,330,(t-b-.2)/.3,72,NAVY)
def road(c,t):
    c.set_source_rgba(*hexc('#d8e3e0')); c.paint(); rect(c,-20,1080,W+40,H,'#9aa88f',0)
def s2(c,t,T,st):
    b=st[1]
    if t<b:
        beach(c,t); whale(c,620,1080,.95); stink(c,600,800,t,.9,4)
        for k,x in enumerate((130,300)): helm(c,x,1300+k*50,1.15,SUN,t*2,0,.5+.5*sin(t*6+k*2) if k else 0,1)
        c.save(); c.translate(780,1240); rect(c,-11,-20,22,130,WOOD2,6); rect(c,-190,-140,380,130,'#3f7d53',8); text(c,'HIGHWAY',0,-82,54,'#ffffff'); text(c,'DEPARTMENT',0,-32,48,'#ffffff'); c.restore()
    else:
        u=t-b; c.set_source_rgba(*hexc('#2f6b5b')); c.paint(); rect(c,60,430,960,760,'#245446',12)
        m=ease((u-.5)/.5); 
        if m<1: whale(c,540,890,.8*(1-m)+.02)
        if m>0:
            c.save(); c.translate(540,900); c.scale(m,m); poly(c,[(-300,0),(-330,-130),(-220,-270),(-30,-320),(170,-280),(300,-150),(310,0)],'#9aa3a8',1,10); poly(c,[(-220,-270),(-30,-320),(170,-280),(40,-200),(-120,-190)],'#b9c1c5',1,0); stroke(c,[(60,-150),(20,-90),(70,-40)],NAVY,8); c.restore()
        k=u-1.7
        if k>0: [crate(c,x,1140-30*abs(sin(max(0,k*4-n)))*math.exp(-k),1.15*pop((k-n*.12)/.25)+.001) for n,x in enumerate((250,540,830))]
        helm(c,170,1400,1.15,SUN,0,0,.7+.3*sin(t*6)); tag(c,'JUST A BIG ROCK?',540,310,u/.3,80,NAVY) if u<1.9 else tag(c,'DYNAMITE!',540,310,(u-1.9)/.25,104)
def s3(c,t,T,st):
    beach(c,t); f=ease((t-.5)/.6)
    for k in range(5): gull(c,170+k*190,1200+(k%2)*110-24*abs(sin(t*7+k)),1.15,t,0,1 if k%2 else -1,.5+.5*sin(t*14+k))
    for k in range(9):
        x=130+k*105; yy=820+(k%3)*36+14*sin(t*4+k); chunk(c,x,700-(700-yy)*f,(26+k%3*8)*max(.01,f),t+k,k)
    c.save(); c.translate(540,590); r=pop((t-.1)/.3); c.scale(r+.001,r+.001); rect(c,-330,-110,660,190,CREAM,9); text(c,'MENU',0,-38,60,NAVY); text(c,'whale, bite size',0,38,62,RED); c.restore()
    tag(c,'THE PLAN',540,340,t/.3,92,NAVY)
def s4(c,t,T,st):
    b=st[1]; beach(c,t); whale(c,600,1010,.85)
    if t<b:
        helm(c,300,1370,1.35,SUN,0,0,0,0); person(c,790,1370,1.35,'#4a7c59',0,None,0,1,.5+.5*sin(t*9),1)
        k=pop((t-.5)/.3); c.save(); c.translate(640,640); c.scale(k+.001,k+.001); poly(c,[(60,90),(150,90),(150,190)],CREAM,1,8); rect(c,-360,-120,720,215,CREAM,9); rect(c,56,84,92,12,CREAM,0); text(c,'WRONG',0,-20,84,RED); text(c,'AMOUNT!',0,66,84,RED); c.restore()
        tag(c,'THE WARNING',540,330,t/.3,84,NAVY)
    else:
        u=t-b; n=int(1+19*ease(u/1.2))
        for k in range(n):
            r,q=(0,k) if k<8 else (1,k-8) if k<15 else (2,k-15); crate(c,150+r*55+q*111,1330-r*108-40*(1-min(1,(u*16-k+4)/2) if u*16-k<0 else 0),.72)
        helm(c,110,1000,.7,SUN,0,0,1); tag(c,'HALF A TON',540,330,u/.3,104)
def s5(c,t,T,st):
    b=st[1]; sky(c,'#9ccfda','#f6e6c4',False,t); waves(c,760,t,OCEAN,6); rect(c,-20,800,W+40,H,BEACH,0); [ell(c,(k*271)%1080,860+(k*61)%200,30,6,BEACH2,0) for k in range(10)]
    whale(c,780,850,.26); [crate(c,740+k*36,868,.22) for k in range(3)]
    c.new_path(); c.move_to(0,1160); c.curve_to(250,1040,450,1130,600,1150); c.curve_to(800,1180,950,1100,1080,1080); c.line_to(1080,H); c.line_to(0,H); c.close_path(); shape(c,BEACH2,8)
    for k in range(6): stroke(c,[(60+k*190,1190+k%2*60),(50+k*190+8*sin(t*2+k),1130+k%2*60)],'#6f8f4a',8)
    p=ease((t-.2)/(b*.8)); 
    for k in range(6):
        x=130+k*165; person(c,x,1200+(1-p)*-190+(k%2)*80,(.55+.35*p),[RED,'#2b6cb0',GOLD,'#7a2e4d','#4a7c59','#2f9aa8'][k],t*12+k,None,1-p,1,(.5+.5*sin(t*6+k)) if k%2 and t>b else 0)
    tag(c,'400 METERS AWAY',540,330,t/.3,80,NAVY) if t<b else tag(c,'SAFE, RIGHT?',540,330,(t-b)/.25,92,'#3f7d53')
def s6(c,t,T,st):
    c.save(); c.translate(16*sin(t*70)*math.exp(-t*1.6),18*cos(t*61)*math.exp(-t*1.6)); beach(c,t); blast(c,540,1180,max(.02,t*.9),1.02); c.restore()
    if t<.14: rect(c,-20,-20,W+40,H+40,'#ffffff',0)
    k=ease((t-1.2)/.5)
    if k>0:
        stroke(c,[(100,1180),(100,1180-760*k)],NAVY,22); stroke(c,[(100,1180),(100,1180-760*k)],CREAM,10); [stroke(c,[(74,1180-q*190*k),(126,1180-q*190*k)],NAVY,10) for q in range(5)]
    tag(c,'BOOM!',540,330,(t-.1)/.2,150) if t<1.25 else tag(c,'100 FEET HIGH',540,330,(t-1.25)/.3,88,NAVY)
def s7(c,t,T,st):
    b=st[1]; sky(c,'#a9b6b8','#ecdcc0',False,t); 
    if t<b+.05:
        rect(c,-20,1000,W+40,H,BEACH,0); 
        for k in range(5): x=120+k*200+60*sin(t+k)+40*t*(1 if k>2 else -1); person(c,x,1290+(k%2)*60,1.0,[RED,'#2b6cb0',GOLD,'#7a2e4d','#4a7c59'][k],t*17+k,None,1,1,1,1)
        c.save(); c.translate(540-0*t,900); c.restore()
        for k in range(26): yy=(t*(620+k%4*90)+k*211)%1400; chunk(c,(k*197)%1040+20,yy-60,16+(k*13)%26,t*4+k,k)
        tag(c,'IT RAINS WHALE',540,330,(t-.2)/.3,88)
    else:
        u=t-b; rect(c,-20,1080,W+40,H,'#8b8f92',0); rect(c,-20,1080,W+40,18,'#6d7275',0); [rect(c,40+k*230,1330,120,16,CREAM,0) for k in range(5)]
        h=.95; f=min(1,u/h)**2; sq=pop((u-h)/.18) if u>h else 0; sh=10*sin(u*60)*math.exp(-(u-h)*5) if u>h else 0
        ell(c,540,1215,330*(.3+.7*f),24,NAVY,0,.25); c.save(); c.translate(sh,sh); car(c,540,1230,1.35,max(0,min(1,sq)))
        y=-150+f*(1230-1.35*150-60+150+42); chunk(c,520,y,150,.4*(1-f)*3,2); c.restore()
        for k in range(8): yy=(t*700+k*211)%1300; chunk(c,(k*331)%1040+20,yy-60,13+k%3*6,t*4+k,k)
        if u>h:
            w=u-h
            for k in range(12): a=pi+k*pi/11; circ(c,540+cos(a)*520*ease(w/.5),1130+sin(a)*330*ease(w/.5)+500*w*w,max(.1,16-9*w),'#bfe3ea',4)
            tag(c,'CRUNCH!',540,330,w/.2,120)
        else: tag(c,'LOOK OUT!',540,330,u/.2,96)
def s8(c,t,T,st):
    b=st[1]; beach(c,t)
    if t<b:
        for k in range(5): person(c,140+k*200,1290+(k%2)*60-16*abs(sin(t*8+k)),1.05,[RED,'#2b6cb0',GOLD,'#7a2e4d','#4a7c59'][k],0,None,0,1,.5+.5*sin(t*8+k)); chunk(c,150+k*200,1290+(k%2)*60-350*1.05-16*abs(sin(t*8+k)),20,k,k)
        tag(c,'NOBODY HURT',540,330,t/.3,96,'#3f7d53')
    else:
        u=t-b; ell(c,540,1200,470,46,BEACH2,6); whale(c,540,1190,1.12,1); stink(c,480,870,t,1.1,5)
        for k in range(7): chunk(c,90+k*150,1290+(k*47)%90,20+k%3*9,k,k)
        helm(c,170,1420-20,.95,SUN,0,0,0,1); helm(c,900,1420-20,.95,SUN,0,0,.5+.5*sin(t*6),1,-1); tag(c,'STILL THERE',540,330,(u-.2)/.3,104)
        gull(c,540+560*ease((u-.5)/1.6),700-150*ease((u-.5)/1.6),.9,t,1)
def s9(c,t,T,st):
    b=st[1]
    if t<b:
        sky(c,'#9ccfda','#f6e6c4',False,t); rect(c,-20,1080,W+40,H,'#8b8f92',0); [rect(c,40+k*230,1380,120,14,CREAM,0) for k in range(5)]
        car(c,610,1240,1.2,1); chunk(c,600,1012,120,.1+.02*sin(t*3),2); stink(c,600,880,t,.8,3); person(c,190,1330,1.35,'#4a7c59',0,None,0,1,.5+.5*sin(t*7),1)
        k=t-1.6
        if k>0: q=pop(k/.3); c.save(); c.translate(330,690); c.scale(q+.001,q+.001); rect(c,-215,-100,430,165,CREAM,9); poly(c,[(-120,60),(-50,60),(-120,120)],CREAM,1,8); rect(c,-114,50,58,16,CREAM,0); text(c,'I TOLD YOU!',0,8,60,RED); c.restore()
        tag(c,'HIS OWN CAR!',540,330,(t-2.1)/.3,96)
    else:
        u=t-b; sky(c,'#8ecbd0','#fbe0b0',True,t); rect(c,-20,1080,W+40,H,'#8b8f92',0); rect(c,90,600,900,480,CREAM,9); [rect(c,130+k*285,740,250,250,'#bfe3ea',7) for k in range(3)]
        k=pop((u-.7)/.35)
        for q in range(12): poly(c,[(40+q*84,470+12*sin(q+t*3)),(110+q*84,470+12*sin(q+1+t*3)),(75+q*84,530+12*sin(q+t*3))],[RED,GOLD,'#2b6cb0'][q%3],1,4)
        car(c,560,1270,1.25,0); person(c,150,1380,1.2,'#4a7c59',0,None,0,1,1)
        c.save(); c.translate(540,660); c.scale(k+.001,k+.001); c.rotate(-.04+.02*sin(t*5)); rect(c,-420,-100,840,190,RED,10); text(c,'A WHALE',0,-14,84,'#ffffff'); text(c,'OF A DEAL!',0,68,84,'#ffd23c'); c.restore()
L=lambda *a:[(x,x) if isinstance(x,str) else x for x in a]
SCENES=[dict(draw=s0,lines=L('These engineers blew up a dead whale.','It went very, very wrong.'),hold=.3),
dict(draw=s1,lines=L(('Oregon, nineteen seventy. A dead whale washes up on the beach.','Oregon, 1970. A dead whale washes up on the beach.'),'It is longer than a city bus, and it stinks.'),hold=.2),
dict(draw=s2,lines=L('The highway department has to get rid of it.','Their idea? Treat it like a giant rock, and use dynamite.'),hold=.3),
dict(draw=s3,lines=L('The seagulls would eat the little pieces.'),hold=.3),
dict(draw=s4,lines=L('A man with explosives training warned them: that is the wrong amount!','They used half a ton anyway.'),hold=.2),
dict(draw=s5,lines=L(('The crowd moved back about four hundred meters.','The crowd moved back about 400 meters.'),'That felt safe.'),hold=.2),
dict(draw=s6,lines=L(('Boom! Sand and whale flew a hundred feet into the air.','Boom! Sand and whale flew 100 feet into the air.')),hold=.3),
dict(draw=s7,lines=L('Then it started raining blubber.','One huge piece flattened a parked car.'),hold=.3),
dict(draw=s8,lines=L('Luckily, nobody was hurt.','But a big part of the whale was still lying there.'),hold=.2),
dict(draw=s9,lines=L('And that flattened car? It belonged to the man who warned them.','He had just bought it at a sale called: a whale of a deal.'),hold=.7)]
_w=lambda d:np.sin(np.linspace(0,pi,int(d*SR)))**2
def sfx(x):
    s=[q['starts'] for q in x]; th=lambda d,lo,hi,k,e=6:noise(d,lo,hi,k)*np.exp(-np.linspace(0,e,int(d*SR)))
    return [(0,.75,th(1.8,30,900,1),.75),(1,.0,noise(3,200,1200,2)*_w(3),.08),(6,0,th(2.6,30,1100,3,5),.8),(7,.1,noise(1.8,300,1800,4)*_w(1.8),.12),(7,s[7][1]+.95,th(.7,50,2500,5),.75)]+[(4,s[4][1]+k*.17,th(.1,200,1200,6+k),.18) for k in range(7)]
QUIET=[]
