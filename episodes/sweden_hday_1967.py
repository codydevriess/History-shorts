# Dagen H, Sweden, 3 September 1967: the whole country moves to the other side of the road in one morning.
from lib import *
META=dict(title='The Morning a Whole Country Switched Sides')
ROAD,GRASS,GRASS2='#59626b','#8fbf73','#7aab60'; CARS=[RED,'#2b6cb0',GOLD,'#4a9a7a','#d97b3a','#8a5a9a']
def ground(c):
    c.set_source_rgba(*hexc(GRASS)); c.paint()
    for k in range(40): ell(c,(k*197)%1080,(k*331)%1920,26,12,GRASS2,0)
def road(c,x,w,off=0):
    rect(c,x-w/2,-20,w,H+40,ROAD,9)
    for d in(-1,1): stroke(c,[(x+d*(w/2-16),-20),(x+d*(w/2-16),H+20)],'#e8ebe6',5)
    for k in range(-1,18): stroke(c,[(x,k*120+off%120),(x,k*120+55+off%120)],'#ffffff',9)
def pine(c,x,y,s=1):
    rect(c,x-9*s,y-30*s,18*s,34*s,WOOD2,4)
    for k in range(3): w=(62-k*14)*s; poly(c,[(x-w,y-(25+k*42)*s),(x+w,y-(25+k*42)*s),(x,y-(105+k*42)*s)],'#3f7d53',1,5)
def traffic(c,x,w,side,off,s=1,ph=0):
    "side -1 = everyone keeps left, +1 = keeps right"
    L_=w/4*side; r=.55*(1-side*side)
    for k in range(-1,5):
        u=(k*600+ph-off)%2400-250; d=(k*600+300+ph+off)%2400-250
        car_top(c,x+L_,u,s,CARS[k%6],r); car_top(c,x-L_,d,s,CARS[(k+3)%6],pi+r)
def s0(c,t,T,st):
    a,b=.75,2.0; m=ease((t-a)/(b-a)); off=420*(min(t,a)-a)+420*max(0,t-b); cam(c,1.03+.02*t/T)
    ground(c); road(c,540,620); [pine(c,x,(y-off*0)%2000,1.1) for x,y in((110,560),(990,760),(90,1120),(1000,1260),(120,1750),(985,1800))]
    traffic(c,540,620,-1+2*m,off,1.15,100)
    tag(c,'EVERYBODY SWITCH!',540,300,(t-.5)/.3,74)
def s1(c,t,T,st):
    b=st[1]; g=ease((t-b+.1)/.5); ground(c)
    road(c,540,420-100*g); traffic(c,540,420-100*g,-1,300*t,1.0-.22*g,60)
    for d,n in((-1,'NORWAY'),(1,'FINLAND')):
        x=540+d*(345+500*(1-g))
        if g>0:
            stroke(c,[(540+d*(172+500*(1-g)),q) for q in(-20,H)],CREAM,10); road(c,x,290); traffic(c,x,290,1,300*t,.78,200)
            tag(c,n,540+d*322,420,(t-b-.3)/.3,42,NAVY)
            tag(c,'RIGHT',540+d*322,1290,(t-b-.5)/.3,48,'#3f7d53')
    tag(c,'SWEDEN, 1967' if g<.5 else 'SWEDEN',540,290,t/.3,84 if g<.5 else 54,NAVY)
    tag(c,'LEFT',540,1290,(t-.9)/.3,60 if g<.5 else 52)
def s2(c,t,T,st):
    b=st[1]; z=1.75-.75*ease((t-b+.2)/.7); cam(c,z,395,1120)
    ground(c); road(c,540,620,260*t); x=385
    hx,hy=x-26,1100
    if t>b: k=ease((t-b-.3)/.4); poly(c,[(hx,hy-30),(x-112,845),(x+100,845)],'#ffe27a',.6*k,0)
    car_top(c,x,1120,1.15,RED,.012*sin(t*9))
    c.save(); c.translate(x,650+5*sin(t*11)); [rrect(c,d*100-14,q-35,28,70,8,NAVY,0) for d in(-1,1) for q in(-150,120)]; rrect(c,-100,-235,200,120,24,'#2b6cb0'); rect(c,-108,-120,216,310,'#b98a3c',8); [stroke(c,[(-90,q),(90,q)],WOOD,7) for q in range(-80,190,50)]; c.restore()
    if t>b: car_top(c,700,(-250+620*(t-b-.1))%2600-100,1.15,GOLD,pi); 
    if t<b:
        k=pop((t-.5)/.35); c.save(); c.translate(hx,hy-4); c.scale(k+.001,k+.001); c.new_path(); c.arc(0,0,52+4*sin(t*7),0,2*pi); col(c,'#ffc93c'); c.set_line_width(12); c.stroke(); c.restore()
    else: tag(c,"CAN'T SEE PAST IT!",540,300,(t-b-.5)/.3,74)
def s3(c,t,T,st):
    b=st[1]; c.set_source_rgba(*hexc('#cfe0d8')); c.paint(); rect(c,-20,1180,W+40,H,'#8a6a4a',8)
    if t<b:
        rect(c,150,760,420,430,'#2b6cb0',10); rect(c,130,720,460,60,'#3f83c8',9); rect(c,260,738,200,20,NAVY,0)
        for k in range(9):
            f=t*1.1-k*.33
            if 0<f<1: y=300+450*f*f; c.save(); c.rectangle(0,0,W,748); c.clip(); c.translate(360+40*sin(k*2)*(1-f),y); c.rotate(.5*sin(k)*(1-f)); rect(c,-68,-88,136,130,'#ffffff',6); text(c,'NO' if k%6 else 'YES',0,2,54,RED if k%6 else '#3f7d53'); c.restore()
        g=ease((t-.9)/1.0); rect(c,680,520,200,670,CREAM,9); rect(c,684,1186-662*.83*g,192,662*.83*g,RED,0); rect(c,680,520,200,670,CREAM,0) if 0 else None
        stroke(c,[(680,520),(880,520),(880,1190),(680,1190),(680,520)],NAVY,9); text(c,f'{int(83*g)}%',780,900,84,'#ffffff',NAVY,12); text(c,'NO',780,1010,84,'#ffffff',NAVY,12); tag(c,'1955: THE VOTE',540,300,t/.3,80,NAVY)
    else:
        u=t-b; k=ease((u-.35)/.3); rect(c,140,930,800,60,WOOD,8); rect(c,180,990,60,200,WOOD2,7); rect(c,840,990,60,200,WOOD2,7)
        person(c,330,1190,1.9,'#55707a',0,None,0,1,1-k,0); rect(c,140,930,800,60,WOOD,8)
        c.save(); c.translate(660,930); rect(c,-130,-40,260,40,'#6b7680',8); rect(c,-18,-130+70*k,36,80,'#6b7680',6); ell(c,0,-130+75*k,92,46,RED,9); c.restore()
        if k>.9: [stroke(c,[(660+150*cos(a),830+90*sin(a)),(660+(190+40*sin(u*9))*cos(a),830+(125+20*sin(u*9))*sin(a))],GOLD,13) for a in(-2.8,-2.3,-1.57,-.85,-.35)]
        tag(c,'DOING IT ANYWAY',540,300,(u-.5)/.3,80)
def letterH(c,x,y,s,h='#2b6cb0'): text(c,'H',x,y+s*.36,s,h)
def s4(c,t,T,st):
    b=st[1]
    if t<b:
        sky(c,t=t); ground_y=1180; rect(c,-20,ground_y,W+40,H,GRASS,8); rect(c,90,1010,420,44,WOOD,8); rect(c,120,1054,36,130,WOOD2,6); rect(c,440,1054,36,130,WOOD2,6)
        k=pop(t/.35); w=.05*sin(t*5); c.save(); c.translate(300,1010); c.rotate(w); c.scale(k+.001,k+.001)
        rect(c,-130,-380,260,380,'#ffffff',9); poly(c,[(-130,-380),(130,-380),(90,-490),(-90,-490)],'#dfe8ec',1,9); rect(c,-95,-545,190,58,'#ffffff',8); rect(c,-126,-70,252,66,'#8ecbd0',0); letterH(c,0,-215,230); c.restore()
        k=pop((t-st[0]-1.9)/.35); stroke(c,[(560,560),(800,590),(1100,550)],WOOD2,9)
        c.save(); c.translate(780,588); c.rotate(.13*sin(t*3.2)); c.scale(k+.001,k+.001); c.new_path(); c.move_to(-170,0); c.line_to(170,0); c.line_to(185,150); c.curve_to(110,160,60,220,45,300); c.line_to(-45,300); c.curve_to(-60,220,-110,160,-185,150); c.close_path(); shape(c,'#ffffff',9); stroke(c,[(-166,34),(166,34)],RED,12); letterH(c,0,128,140); [rect(c,d*140-10,-26,20,54,GOLD,5) for d in(-1,1)]; c.restore()
        tag(c,'H = HÖGER = RIGHT',540,290,(t-.4)/.3,78,NAVY)
    else:
        u=t-b; c.set_source_rgba(*hexc('#5a2f4a')); c.paint()
        for d in(-1,1): poly(c,[(540+d*300,0),(540+d*420,0),(540+d*(60+90*sin(u*2)),1180),(540+d*(-260+90*sin(u*2)),1180)],'#ffe9b8',.16,0)
        rect(c,-20,1150,W+40,H,WOOD,9)
        for k,x in enumerate((210,540,870)):
            y=1180-26*abs(sin(u*6.5+k*.5)); person(c,x,y,1.35,[RED,'#2f9aa8',GOLD][k],u*6.5,None,.5,1,.5+.5*sin(u*6.5+k)); s=1.35; [stroke(c,[(x-52*s,y-290*s),(x-30*s,y-338*s),(x+30*s,y-338*s),(x+52*s,y-290*s)],['#4a2f22','#d9a441','#2b1d18'][k],26)]
            ell(c,x,y-256*s,15,8+10*abs(sin(u*8+k)),'#8a2f2f',5)
        stroke(c,[(540,1180),(540,905)],NAVY,10); circ(c,540,890,20,'#aeb6ba',6)
        for k in range(7):
            f=(u*.5+k*.29)%1; x=110+k*142+20*sin(u*3+k); y=800-330*f; a=min(1,3*(1-f),f*5); ell(c,x,y,21,16,GOLD,0,a); stroke(c,[(x+18,y),(x+18,y-68),(x+44,y-52)],GOLD,8,a)
        tag(c,'HIT SONG',540,290,u/.3,100)
def s5(c,t,T,st):
    b=st[1]
    if t<b:
        g=ease((t-1.0)/1.6); c.set_source_rgba(*hexc('#e9cfa8')); c.paint(); [rect(c,k*120,0,54,1150,'#e2c497',0) for k in range(9)]; rect(c,-20,1150,W+40,H,'#a5673f',9)
        X=lambda x:x+(1080-2*x)*g
        hop=lambda q:-70*sin(pi*min(1,max(0,g)))*(.5+.5*sin(q+t*9))
        y=1180+hop(0); x=X(270); f=1-2*g
        c.save(); c.translate(x,y); c.scale(f if abs(f)>.12 else .12,1); rrect(c,-205,-150,410,110,28,RED,9); rrect(c,-205,-290,410,160,40,'#d9584c',9); rrect(c,-235,-200,70,160,28,RED,9); rrect(c,165,-200,70,160,28,RED,9); c.restore()
        x=X(820); y=1180+hop(2); stroke(c,[(x,y),(x,y-430)],NAVY,16); stroke(c,[(x-60,y),(x+60,y)],NAVY,18); poly(c,[(x-60,y-560),(x+60,y-560),(x+100,y-420),(x-100,y-420)],GOLD,1,9)
        x=X(250); y=620+hop(4); rect(c,x-130,y-110,260,200,'#8ecbd0',10); poly(c,[(x-120,y+82),(x-40,y-40),(x+30,y+40),(x+70,y-10),(x+120,y+82)],'#3f7d53',1,0)
        x=X(800); y=600+hop(1); circ(c,x,y-60,75,CREAM,10); stroke(c,[(x,y-60),(x,y-110)],NAVY,9); stroke(c,[(x,y-60),(x+34,y-50)],NAVY,9)
        tag(c,'ALL IN ONE NIGHT',540,290,(t-1.2)/.3,84,NAVY)
    else:
        u=t-b; g=c; L0=cairo.LinearGradient(0,0,0,1200); L0.add_color_stop_rgba(0,*hexc('#1b2a4a')); L0.add_color_stop_rgba(1,*hexc('#4a5f86')); c.set_source(L0); c.paint(); [circ(c,(k*173)%1080,360+(k*97)%420,4+k%3,'#fff1cf',0,.5+.5*sin(u*4+k)) for k in range(26)]
        rect(c,-20,1120,W+40,H,ROAD,9); off=u*260; [stroke(c,[((k*200-off)%1400-150,1250),((k*200-off)%1400-60,1250)],'#ffffff',10) for k in range(7)]
        for k in range(4):
            x=(k*380-off)%1520-180; x=x; done=x<640; stroke(c,[(x,1120),(x,700)],'#aeb6ba',20); a=ease((700-x)/160)*pi
            c.save(); c.translate(x,690); ww=cos(a); c.scale(ww if abs(ww)>.06 else .06,1); circ(c,0,0,104,'#2b6cb0',10); poly(c,[(70,-20),(-15,-20),(-15,-62),(-82,0),(-15,62),(-15,20),(70,20)],'#ffffff',1,0); c.restore()
        person(c,640,1180,1.25,'#d97b3a',u*12,'cap',.7,1,1)
        tag(c,f'{int(350*ease((u-.1)/1.5))},000 SIGNS',540,300,u/.3,92)
def clock(c,x,y,r,h,m):
    circ(c,x,y,r,CREAM,12); [stroke(c,[(x+r*.82*cos(k*pi/6),y+r*.82*sin(k*pi/6)),(x+r*.9*cos(k*pi/6),y+r*.9*sin(k*pi/6))],NAVY,9) for k in range(12)]
    a=(m/60)*2*pi; b=((h+m/60)/12)*2*pi; stroke(c,[(x,y),(x+r*.72*sin(a),y-r*.72*cos(a))],RED,13); stroke(c,[(x,y),(x+r*.48*sin(b),y-r*.48*cos(b))],NAVY,18); circ(c,x,y,16,NAVY)
def s6(c,t,T,st):
    b,d=st[1],st[2]
    if t<d:
        g=cairo.LinearGradient(0,0,0,1200); g.add_color_stop_rgba(0,*hexc('#3b4f7a')); g.add_color_stop_rgba(1,*hexc('#e9a98b')); c.set_source(g); c.paint(); city(c,1020); rect(c,-20,1010,W+40,H,ROAD,9); [stroke(c,[(k*200-60,1330),(k*200+40,1330)],'#ffffff',10) for k in range(7)]
        clock(c,540,600,190,4,38+12*ease(t/(b+.2)))
        s=ease((t-b+.5)/.7)
        for k,(x,h) in enumerate(((240,RED),(790,GOLD))): car_side(c,x-700*(1-s),1230,.95,h,t,1-s,1,1)
        tag(c,'STOP!' if t>b else '3 SEPTEMBER',540,300,((t-b) if t>b else t)/.3,110 if t>b else 84,RED if t>b else NAVY)
    else:
        u=t-d; m=ease((u-.15)/1.7); ground(c); road(c,540,620); [pine(c,x,y,1.1) for x,y in((110,560),(990,760),(90,1120),(1000,1260))]; traffic(c,540,620,-1+2*m,0,1.15,100)
        for q in(-1,1): person(c,540+q*405,760 if q<0 else 1060,.8,'#2b6cb0',0,'cap',0,1,.5+.5*sin(u*8),0)
        tag(c,'SLOWLY...',540,300,u/.3,92,NAVY)
def front(c,x,y,s,h,back=0):
    c.save(); c.translate(x,y); c.scale(s,s); [rrect(c,d*120-30,-50,60,70,14,NAVY,0) for d in(-1,1)]; c.new_path(); c.move_to(-110,-150); c.curve_to(-95,-270,-80,-285,0,-285); c.curve_to(80,-285,95,-270,110,-150); c.close_path(); shape(c,h,9); rrect(c,-82,-255,164,95,24,'#bfe3ea',6); rrect(c,-165,-165,330,145,46,h,9); rect(c,-170,-42,340,20,'#c9d0d4',6)
    for d in(-1,1): circ(c,d*115,-105,27,RED if back else '#ffe9a8',6)
    if not back: circ(c,36,-205,26,'#f3c49b',5); [circ(c,36+d*9,-208,4,NAVY) for d in(-1,1)]; rrect(c,-55,-110,110,38,12,NAVY,0)
    else: circ(c,-36,-200,24,'#4a2f22',5)
    c.restore()
def s7(c,t,T,st):
    sky(c,t=t); hz=720; [pine(c,x,hz+8,.8) for x in range(20,1100,90)]; rect(c,-20,hz,W+40,H,GRASS,7); poly(c,[(515,hz),(565,hz),(1230,H),(-150,H)],ROAD,1,8)
    for k in range(6): f=((t*.5+k/6)%1)**2.2; g=min(1.05,f*1.35+.02); y=hz+1200*f; y2=hz+1200*g; w=3+26*f; poly(c,[(540-w*.5,y),(540+w*.5,y),(540+w*.8,y2),(540-w*.8,y2)],'#ffffff',1,0)
    P=[]
    for k in range(3): f=((t*.28+k/3+.1)%1); P.append((f**2,0,k))
    for k in range(3): f=(1-(t*.18+k/3)%1); P.append((f**2,1,k+3))
    for f,bk,k in sorted(P): y=hz+10+1000*f; w=18+ .5*1000*f*.56; front(c,540+(1 if bk else -1)*w,y,.06+1.25*f,CARS[k],bk)
    for k in range(26): f=(t*.5+k*.137)%1; c.save(); c.translate((k*211)%1040+20,120+620*f); c.rotate(t*4+k); rect(c,-12,-7,24,14,CARS[k%6],0); c.restore()
    tag(c,'KEEP RIGHT!',540,300,(t-.2)/.3,104,'#3f7d53')
def s8(c,t,T,st):
    b=st[1]; c.set_source_rgba(*hexc('#f4d9b0')); c.paint(); rect(c,-20,1180,W+40,H,'#c98b5a',8)
    if t<b:
        person(c,250,1330,1.5,'#2f9aa8',0,None,0,1,0,1); circ(c,360,890,24,'#ffffff',7); circ(c,420,830,36,'#ffffff',7)
        for q in(1,0): [circ(c,x,y,r+(8 if q else 0),NAVY if q else '#ffffff') for x,y,r in((400,620,150),(590,540,170),(770,620,160),(580,710,160),(760,730,110))]
        j=6*sin(t*14)
        for x,y,r,h in((430,690,-.3,RED),(720,700,.35,GOLD),(580,590+j,.1,'#2b6cb0')): c.save(); c.translate(x,y); c.rotate(r+.03*sin(t*9+x)); car_side(c,0,40,.52,h,t,0); c.restore()
        [puff(c,480+k*90,490-60*((t+k*.3)%1),34,'#8b959c',.8*(1-(t+k*.3)%1)) for k in range(3)]; tag(c,'CHAOS?',540,290,t/.3,104)
    else:
        u=t-b; n=int(157*ease((u-.1)/1.0)); rrect(c,230,440,620,500,30,CREAM,10); rect(c,230,440,620,110,RED,10); text(c,'SUNDAY 3 SEPT',540,518,62,'#ffffff'); text(c,str(n),540,800,250,NAVY); text(c,'ACCIDENTS',540,890,66,NAVY)
        k=ease((u-2.2)/.5); 
        if k>0: c.save(); c.translate(540,1120+14*sin(u*6)); c.scale(k,k); poly(c,[(-45,-120),(45,-120),(45,0),(105,0),(0,110),(-105,0),(-45,0)],'#3f7d53',1,9); c.restore()
        tag(c,'ONLY 157?' if k<=0 else 'FEWER THAN NORMAL',540,290,(u-.2)/.3 if k<=0 else (u-2.2)/.3,96 if k<=0 else 78,NAVY if k<=0 else '#3f7d53')
def snail(c,x,y,t):
    c.new_path(); c.move_to(x-95,y); c.curve_to(x-60,y-30,x+40,y-20,x+62,y-70); c.curve_to(x+75,y-100,x+118,y-90,x+112,y-55); c.curve_to(x+108,y-20,x+95,y,x+70,y); c.close_path(); shape(c,'#e3b98a',7); circ(c,x-18,y-58,52,'#b5543c',8); c.new_path(); [c.line_to(x-18+(40-q*2)*cos(q*.5),y-58+(40-q*2)*sin(q*.5)) for q in range(20)]; col(c,NAVY); c.set_line_width(6); c.stroke()
    for d in(0,24): stroke(c,[(x+84+d,y-88),(x+94+d+4*sin(t*6),y-122)],NAVY,6); circ(c,x+94+d+4*sin(t*6),y-126,9,NAVY)
    circ(c,x+100,y-62,5,NAVY)
def s9(c,t,T,st):
    b,d=st[1],st[2]; v=.15 if t<b else 1; off=40*t if t<b else 40*b+900*(t-b)
    sky(c,t=t); [pine(c,(k*210-off*.5)%1470-200,1010,1.5) for k in range(7)]; rect(c,-20,1000,W+40,H,ROAD,9); rect(c,-20,1000,W+40,40,GRASS,7); [stroke(c,[((k*220-off)%1540-200,1340),((k*220-off)%1540-90,1340)],'#ffffff',11) for k in range(7)]
    if t<b:
        car_side(c,420,1210+2*sin(t*12),1.35,RED,t,.25,1,1); [circ(c,(540+k*40),830-50*((t*1.3+k*.4)%1),9,'#8ecbd0',4) for k in range(3)]; snail(c,160+ (560*ease(t/b)),1310,t); tag(c,'SUPER CAREFUL',540,300,(t-.4)/.3,92,'#3f7d53')
    else:
        u=t-b
        for x0,h,sp,y in((100,GOLD,330,1175),(900,RED,330,1175),(0,'#2b6cb0',560,1310)): car_side(c,(x0+sp*u)%1700-300,y,.95,h,t,2)
        [stroke(c,[((k*370-1900*u)%1500-200,1080+k*38),((k*370-1900*u)%1500-20,1080+k*38)],CREAM,8,.8) for k in range(5)]
        tag(c,'BACK TO NORMAL...' if t<d else 'HUMANS!',540,300,(u if t<d else t-d)/.3,86 if t<d else 120)
L=lambda *a:[(x,x) if isinstance(x,str) else x for x in a]
SCENES=[dict(draw=s0,lines=L('One morning, a whole country switched sides of the road.'),hold=.3),
dict(draw=s1,lines=L(('Sweden, nineteen sixty-seven. Everybody drives on the left.','Sweden, 1967. Everybody drives on the left.'),'But the neighbors all drive on the right.')),
dict(draw=s2,lines=L('Most Swedish cars have the steering wheel on the left.','So if you want to pass a truck, you can hardly see.'),hold=.2),
dict(draw=s3,lines=L(('In nineteen fifty-five, people voted on switching. Eighty-three percent said no!','In 1955, people voted on switching. 83% said no!'),'Years later, the government did it anyway.'),hold=.2),
dict(draw=s4,lines=L(('They put the letter H on milk cartons, and even on underwear.','They put the letter H on milk cartons, and even on underwear.'),'There was a hit song about keeping right.')),
dict(draw=s5,lines=L('Imagine mirroring your whole house overnight.',('Now do that with about three hundred and fifty thousand road signs.','Now do that with about 350,000 road signs.'))),
dict(draw=s6,lines=L(('Sunday, September third, ten to five in the morning.','Sunday, September 3, ten to five in the morning.'),'All traffic stops.','Very slowly, everybody crosses over.'),hold=.3),
dict(draw=s7,lines=L("At five o'clock, Sweden drives on the right."),hold=.3),
dict(draw=s8,lines=L('You would expect total chaos.',('But there were only a hundred and fifty-seven accidents that day. Fewer than on a normal Sunday!','But there were only 157 accidents that day. Fewer than on a normal Sunday!'))),
dict(draw=s9,lines=L('Why? People were nervous, so they drove very carefully.','But within a few years, accidents were back to normal.','They got used to it.'),hold=.5)]
_w=lambda d:np.sin(np.linspace(0,pi,int(d*SR)))**2
def sfx(x):
    s=[q['starts'] for q in x]; th=lambda d,lo,hi,k:noise(d,lo,hi,k)*np.exp(-np.linspace(0,7,int(d*SR)))
    return [(0,.7,noise(1.3,200,1500,1)*_w(1.3),.15),(3,s[3][1]+.5,th(.35,50,900,2),.6),(6,s[6][1]-.3,noise(.6,1800,4000,3)*_w(.6),.07),(6,s[6][2]+.1,noise(1.8,150,900,4)*_w(1.8),.12),(9,s[9][1],noise(2,200,1600,5)*_w(2),.15)]
QUIET=[]
