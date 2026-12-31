# The Great Stink, London, 1858: a smell so bad that Parliament finally paid for sewers.
from lib import *
META=dict(title='The Smell That Beat Parliament')
STONE,STONE2,STONE3,FOG,FOG2,MUCK,MUCK2,MUCK3,GAS,BRICK,BRICK2,EARTH,EARTH2,CLEAN='#e3c98f','#c9a968','#8f7440','#d9d2a6','#f2dfae','#7a7a35','#93913f','#5c5a28','#8fae3a','#b5543c','#8f3f2d','#9a6d45','#7c5535','#4aa3b5'
def stroke(c,pts,h,w,a=1):
    c.new_path(); c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; col(c,h,a); c.set_line_width(w); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
def shape(c,h,line=7): col(c,h); c.fill_preserve(); col(c,NAVY); c.set_line_width(line); c.stroke()
def ell(c,x,y,rx,ry,h,line=7,a=1):
    c.save(); c.translate(x,y); c.scale(rx,ry); c.new_path(); c.arc(0,0,1,0,2*pi); c.restore(); col(c,h,a)
    if line: c.fill_preserve(); col(c,NAVY); c.set_line_width(line); c.stroke()
    else: c.fill()
def arch(c,x,y,w,h,f,line=5):
    "raam met spitse boog, y = onderkant"
    c.new_path(); c.move_to(x-w/2,y); c.line_to(x-w/2,y-h*.62); c.curve_to(x-w/2,y-h*.85,x-w*.15,y-h*.95,x,y-h); c.curve_to(x+w*.15,y-h*.95,x+w/2,y-h*.85,x+w/2,y-h*.62); c.line_to(x+w/2,y); c.close_path(); shape(c,f,line)
def parliament(c,x,y,s,t=0):
    "x,y = linksonder; ca. 900 breed, toren rechts"
    c.save(); c.translate(x,y); c.scale(s,s)
    rect(c,-20,-420,150,420,STONE,7); [arch(c,55,-60-k*130,70,100,'#55707a') for k in range(3)]; [poly(c,[(-26+q*126,-420),(-10+q*126,-490),(6+q*126,-420)],STONE2,1,5) for q in(0,1)]; stroke(c,[(55,-420),(55,-540)],NAVY,8); poly(c,[(58,-540),(130+6*sin(t*6),-522),(58,-496)],RED,1,4)
    rect(c,130,-250,560,250,STONE,7); rect(c,130,-262,560,26,STONE2,6)
    for k in range(7): arch(c,172+k*79,-120,46,92,'#ffe3a8' if k%3 else '#55707a'); arch(c,172+k*79,-14,46,82,'#55707a'); poly(c,[(200+k*79,-262),(211+k*79,-318),(222+k*79,-262)],STONE2,1,5)
    rect(c,690,-560,120,560,STONE,7); [stroke(c,[(q,-540),(q,-20)],STONE2,8) for q in(720,750,780)]
    rect(c,676,-690,148,134,STONE2,7); circ(c,750,-623,52,CREAM,7); stroke(c,[(750,-623),(750+36*sin(t*2),-623-36*cos(t*2))],NAVY,7); stroke(c,[(750,-623),(750+22*sin(t*.3+2),-623-22*cos(t*.3+2))],NAVY,8)
    poly(c,[(672,-690),(750,-840),(828,-690)],'#55707a',1,7); stroke(c,[(750,-840),(750,-880)],NAVY,8); c.restore()
def mp(c,x,y,s,coat='#3b3f55',ph=0,run=0,arm=0,sad=0,face=1,hanky=0,hat=1):
    "politicus met hoge hoed; hanky = zakdoek voor de neus"
    c.save(); c.translate(x,y); c.scale(face,1); person(c,0,0,s,coat,ph,None,run,1,arm,sad); c.scale(s,s)
    poly(c,[(-14,-222),(14,-222),(20,-150),(0,-128),(-20,-150)],CREAM,1,5)
    if hat: rect(c,-44,-430,88,110,NAVY,5); rect(c,-44,-345,88,20,RED,0); stroke(c,[(-74,-318),(74,-318)],NAVY,18)
    if hanky:
        stroke(c,[(42,-188),(74,-170),(30,-236)],NAVY,32); stroke(c,[(42,-188),(74,-170),(30,-236)],coat,19)
        poly(c,[(-36,-268),(38,-268),(46,-222),(18,-196+5*sin(ph)),(-4,-214),(-30,-198)],'#ffffff',1,6)
    c.restore()
def wisp(c,x,y,t,s=1,n=4,sp=110,h=GAS,a0=1):
    for k in range(n):
        f=(t*.42+k*.37)%1; xx=x+(k-(n-1)/2)*sp*s; yy=y-190*s*f; a=min(1,4*f,3*(1-f))*a0
        c.new_path(); c.move_to(xx,yy)
        for q in range(1,14): c.line_to(xx+22*s*sin(q*.7+t*3+k),yy-q*13*s)
        col(c,h,a); c.set_line_width(17*s); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
def gas(c,x,y,r,t,a=.85,face=0):
    P=[(x+r*.85*cos(q*pi/4+t*.4),y+r*.55*sin(q*pi/4+t*.4),r*(.5+.08*sin(q*3+t*2))) for q in range(8)]
    for q in P: circ(c,q[0],q[1],q[2]+6,NAVY)
    for q in P: circ(c,*q,GAS)
    circ(c,x,y,r*.75,GAS); 
    for q in range(3): circ(c,x-r*.5+q*r*.5,y-r*.35+(q%2)*r*.2,r*.16,'#b5cf5c')
    if face:
        for d in(-1,1): circ(c,x+d*r*.32,y-r*.05,r*.1,NAVY); stroke(c,[(x+d*r*.5,y-r*.32),(x+d*r*.18,y-r*.2)],NAVY,r*.07)
        c.new_path(); c.arc(x,y+r*.12,r*.3,.2,pi-.2); col(c,NAVY); c.set_line_width(r*.07); c.stroke()
def river(c,y,t,dirty=1):
    a,b=(MUCK2,MUCK) if dirty else ('#6fc0cc',CLEAN); waves(c,y,t,a,10); waves(c,y+70,t*1.2,b,12,1,1)
    if dirty:
        for k in range(12): x=(k*197+t*50)%1180-50; yy=y+110+(k*83)%700+7*sin(t*2+k); ell(c,x,yy,34+k%3*12,13+k%2*5,MUCK3,5)
        for k in range(8): f=(t*.7+k*.29)%1; circ(c,(k*331)%1040+20,y+90+(k*61)%400,20*f+2,GAS,4,1-f)
def fly(c,x,y,t,k,s=1):
    x+=60*sin(t*3.1+k*2)+22*sin(t*9+k); y+=40*cos(t*3.7+k*1.7); f=sin(t*50+k)
    for d in(-1,1): ell(c,x+d*13*s,y-10*s-5*f,12*s,7*s,'#dfeef0',3)
    circ(c,x,y,11*s,NAVY)
def houses(c,y,t,pipes=1):
    for k,(x,w,h,co) in enumerate(((-20,170,300,'#b98a5e'),(150,150,380,'#a5674a'),(300,190,290,'#c9a07a'),(490,150,410,'#8f5b45'),(640,180,320,'#b98a5e'),(820,140,370,'#a5674a'),(960,160,290,'#c9a07a'))):
        rect(c,x,y-h,w,h,co,7); poly(c,[(x-10,y-h),(x+w/2,y-h-90),(x+w+10,y-h)],'#4d4a4a',1,7); rect(c,x+w*.68,y-h-110,30,70,BRICK2,5)
        for q in range(4): f=(t*.35+q/4+k*.13)%1; circ(c,x+w*.68+15+40*f,y-h-115-150*f,12+26*f,'#6b6b6b',0,.55*(1-f))
        for r in range(2): [rect(c,x+w*(.16+.42*q),y-h+40+r*95,w*.24,54,'#ffe3a8' if (k+q+r)%3 else '#55707a',5) for q in range(2)]
    rect(c,-20,y,W+40,130,STONE3,7)
    for k in range(5):
        x=110+k*215; circ(c,x,y+62,38,NAVY); g=min(1,t/.5)
        if pipes:
            c.new_path(); c.move_to(x-28,y+62); c.line_to(x+28,y+62); c.line_to(x+36+4*sin(t*9+k),y+62+170*g); c.line_to(x-36+4*sin(t*8+k),y+62+170*g); c.close_path(); shape(c,MUCK,6)
            for q in range(3): f=(t*1.6+q/3+k*.2)%1; ell(c,x-10+q*10,y+75+140*f*g,12,8,MUCK3,0)
def s0(c,t,T,st):
    sky(c,FOG,FOG2,False,t); parliament(c,150,930,.78,t); rect(c,-20,925,W+40,60,STONE3,7); river(c,1010,t)
    g=ease((t-.3)/1.4); gas(c,-160+330*g,760,150,t,1,1); gas(c,-300+280*g,980,130,t+2,1)
    wisp(c,560,940,t,1.1,5)
    rect(c,-20,1300,W+40,H,'#a89a7c',8); [stroke(c,[(k*180+60,1300),(k*180+60,1380)],'#8a7d62',7) for k in range(6)]; stroke(c,[(-20,1380),(1100,1380)],'#8a7d62',7)
    for k in range(3): x=560+k*165+70*t; mp(c,x,1330+(k%2)*30,.95,['#3b3f55','#5a3d4a','#3f5548'][k],t*15+k,1,0,1,1,1)
    tag(c,'BEATEN BY A SMELL',540,255,(t-.5)/.3,84)
def s1(c,t,T,st):
    b=st[1]; sky(c,'#c9c3a8','#f2dfae',False,t); houses(c,860,t,1); river(c,1050,t)
    if t<b: tag(c,'LONDON, 1858',540,270,t/.3,88,NAVY)
    else: tag(c,'ALL INTO THE THAMES',540,270,(t-b)/.3,76)
    x=200+60*t; c.save(); c.translate(x,1200+8*sin(t*2)); c.rotate(.04*sin(t*2)); poly(c,[(-190,-20),(190,-20),(140,60),(-150,60)],WOOD,1,8); mp(c,-60,-10,.72,'#5a3d4a',0,0,0,1,1,1); stroke(c,[(40,-90),(150,90+20*sin(t*4))],WOOD2,14); c.restore()
def s2(c,t,T,st):
    b=st[1]
    if t<b:
        sky(c,'#f2a65a','#fbe0a0',False,t); c.save(); c.translate(330,620); c.rotate(t*.5); [poly(c,[(-26,-190),(26,-190),(0,-262-14*sin(t*5+k))],SUN,1,6) for k in range(10) if not c.rotate(pi/5)]; c.restore()
        circ(c,330,620,165,'#ffd23c',8); [circ(c,330+d*55,600,13,NAVY) for d in(-1,1)]; c.new_path(); c.arc(330,625,60,.3,pi-.3); col(c,NAVY); c.set_line_width(10); c.stroke()
        f=ease((t-.2)/(b-.4)); rect(c,745,440,90,480,CREAM,8); circ(c,790,960,88,RED,8); rect(c,768,900-390*f,44,400*f+30,RED,0); [stroke(c,[(840,500+q*70),(872,500+q*70)],NAVY,8) for q in range(6)]
        river(c,1130,t); wisp(c,400,1110,t,1.1,6); tag(c,'HEAT WAVE',540,280,t/.3,104)
    else:
        u=t-b; c.set_source_rgba(*hexc('#a9c4b8')); c.paint(); [stroke(c,[(k*120,0),(k*120,1190)],'#9ab7aa',6) for k in range(10)]; [stroke(c,[(0,k*120),(W,k*120)],'#9ab7aa',6) for k in range(10)]; rect(c,-20,1190,W+40,H,'#6e8a80',7)
        q=pop(u/.35); c.save(); c.translate(540,1230); c.scale(q*1.15+.001,q*1.15+.001)
        rect(c,-150,-720,300,250,'#ffffff',9); rect(c,-170,-745,340,36,'#ffffff',8); stroke(c,[(-110,-640),(-60,-634+4*sin(u*6))],NAVY,20); stroke(c,[(-110,-640),(-60,-634+4*sin(u*6))],GOLD,9)
        rect(c,-50,-480,100,90,'#ffffff',8); poly(c,[(-90,-160),(90,-160),(125,0),(-125,0)],'#ffffff',1,9)
        c.new_path(); c.move_to(-225,-390); c.curve_to(-210,-200,-110,-130,0,-130); c.curve_to(110,-130,210,-200,225,-390); c.close_path(); shape(c,'#ffffff',9); ell(c,0,-390,240,66,'#ffffff',9); ell(c,0,-390,190,46,MUCK,7)
        for k in range(4): f=(u*.8+k/4)%1; circ(c,-110+k*72,-394+(k%2)*14,22*f+2,GAS,4,1-f)
        c.restore(); wisp(c,540,690,t,1.4,4,100); [fly(c,240+k*120,640+(k%3)*110,t,k,1.4) for k in range(6)]; tag(c,'NOBODY FLUSHES',540,280,(u-.1)/.3,88)
def room(c,t,smell=1):
    c.set_source_rgba(*hexc('#7a3b3b')); c.paint(); [rect(c,k*120-20,0,60,1130,'#84433f',0) for k in range(10)]; rect(c,-20,1130,W+40,H,'#5a3a28',8); rect(c,-20,1085,W+40,50,WOOD,7)
def s3(c,t,T,st):
    b=st[1]
    if t<b:
        sky(c,FOG,FOG2,False,t); parliament(c,150,930,.78,t); rect(c,-20,925,W+40,60,STONE3,7); river(c,1010,t); wisp(c,540,960,t,1.3,6,150)
        tag(c,'WORST SEAT IN TOWN',540,255,(t-.2)/.3,76)
    else:
        u=t-b; room(c,t); rect(c,270,420,540,620,WOOD,9); c.save(); c.rectangle(300,450,480,560); c.clip(); c.translate(0,0); rect(c,300,450,480,330,FOG,0); c.translate(0,-250); river(c,1010,t); c.restore(); stroke(c,[(540,450),(540,1010)],WOOD,16); stroke(c,[(300,700),(780,700)],WOOD,16)
        w=ease(u/1.2)
        for d in(-1,1):
            x=540+d*250; c.new_path(); c.move_to(x-120,400); c.line_to(x+120,400); c.line_to(x+130+9*sin(u*3),1080)
            for q in range(6): c.line_to(x+130-(q+1)*43+9*sin(u*3),1080+(18 if q%2==0 else 0))
            c.close_path(); shape(c,'#c9b45a' if w<.02 else '#b9c98a',8)
            for q in range(4): stroke(c,[(x-80+q*52,420),(x-84+q*54+7*sin(u*3+q),1070)],'#93a566',8)
            for q in range(7): f=(u*1.1+q*.31)%1; ell(c,x-95+q*32,1080+150*f,8,13,'#e8f0c0',4,1-f)
        stroke(c,[(130,395),(950,395)],NAVY,30); stroke(c,[(130,395),(950,395)],GOLD,16)
        for d in(-1,1):
            x=540+d*350; mp(c,x,1350,1.05,'#55707a',0,0,1,0,-d,0,0); 
            for q in range(7): f=(u*1.7+q/7)%1; circ(c,x-d*(85+110*f),1350-275-220*f+190*f*f,9+3*sin(q),'#e8f0c0',4,1-f*.5)
        rect(c,470,1240,140,120,'#aeb6ba',8); ell(c,540,1240,70,20,'#e8f0c0',7); tag(c,'SMELL-PROOF CURTAINS?',540,280,(u-.2)/.3,68,NAVY)
def s4(c,t,T,st):
    b=st[1]; room(c,t)
    for k in range(3): arch(c,190+k*350,860,190,370,FOG,9); stroke(c,[(190+k*350,860),(190+k*350,500)],WOOD,9)
    g=ease((t-.1)/.9); m=max(0,t-b)
    if t<b:
        gas(c,540,900-60*sin(t*2),250*g+10,t,1,1); mp(c,130,1370,1.1,'#5a3d4a',0,0,0,1,1); mp(c,950,1370,1.1,'#3f5548',0,0,0,1,-1); tag(c,'NOPE.',540,290,(t-.1)/.25,130)
    else:
        for k in range(4): x=250+k*200+m*105; mp(c,x,1330+(k%2)*50,1.12,['#3b3f55','#5a3d4a','#3f5548','#6b5a34'][k],t*16+k*1.4,1,0,1,1,1)
        gas(c,-20+m*85,900,230,t,1,1); gas(c,-90+m*85,1200,160,t+1,1); tag(c,'EVERYBODY OUT!',540,290,m/.3,96)
def s5(c,t,T,st):
    b=st[1]; room(c,t); u=t-b
    if t<b:
        for k in range(4): x=(150+k*270); mp(c,x,1330+(k%2)*40-14*abs(sin(t*9+k)),1.15,['#3b3f55','#5a3d4a','#3f5548','#6b5a34'][k],0,0,1,1,1 if k<2 else -1,0); 
        c.save(); c.translate(540,640); circ(c,0,0,200,CREAM,12); [stroke(c,[(165*sin(q*pi/6),-165*cos(q*pi/6)),(182*sin(q*pi/6),-182*cos(q*pi/6))],NAVY,10) for q in range(12)]; stroke(c,[(0,0),(140*sin(t*9),-140*cos(t*9))],RED,12); stroke(c,[(0,0),(90*sin(t*1.5),-90*cos(t*1.5))],NAVY,16); circ(c,0,0,16,NAVY); c.restore(); tag(c,'HURRY!',540,310,t/.25,110)
    else:
        n=int(1+17*ease(u/1.3)); f=(u*12)%1 if n<18 else 1
        rect(c,320,430,440,430,CREAM,10); rect(c,320,430,440,100,RED,10); text(c,'DAY',540,506,72,'#ffffff'); text(c,str(n),540,780,230,NAVY)
        if f<1: c.save(); c.translate(560+500*f,640-260*f); c.rotate(1.6*f); rect(c,-160,-130,320,260,'#ffffff',7); c.restore()
        rect(c,120,1130,840,60,WOOD,8); [rect(c,q,1190,60,200,WOOD2,7) for q in(170,850)]; poly(c,[(360,1130),(420,1040),(700,1040),(740,1130)],'#ffffff',1,7); text(c,'NEW SEWERS',554,1104,40,NAVY)
        k=u-1.7; y=1040-(230*(1-ease(k/.2)) if k<.2 else 0)
        if k>-.3:
            c.save(); c.translate(860,y-20 if k<.2 else 1100-170*ease((k-.35)/.3)); rect(c,-60,-20,120,44,RED,7); rect(c,-20,-110,40,90,WOOD,7); circ(c,0,-120,32,WOOD,7); c.restore()
        if k>.2: c.save(); c.translate(560,960); c.rotate(-.12); z=pop((k-.2)/.2); c.scale(z+.001,z+.001); rect(c,-150,-52,300,104,CREAM,10); text(c,'LAW',0,30,84,RED); c.restore()
        tag(c,'18 DAYS',540,310,(u-1.0)/.3,110,'#3f7d53')
def bricks(c,x0,y0,w,h,n=9999,sz=60):
    k=0; r=0; y=y0+h
    while y>y0:
        y-=sz/2; x=x0-(sz/2 if r%2 else 0)
        while x<x0+w:
            if k<n: a=max(x,x0); rect(c,a,y,min(x+sz,x0+w)-a,sz/2,[BRICK,'#c06449',BRICK2][(k*7+r)%3],3)
            k+=1; x+=sz
        r+=1
def s6(c,t,T,st):
    b=st[1]; rect(c,0,0,W,H,EARTH,0)
    if t<b:
        sky(c,'#c9d6c8','#f2dfae',False,t); c.save(); c.translate(0,-350); houses(c,860,t,0); c.restore(); rect(c,-20,500,W+40,H,EARTH,8)
        for k in range(26): ell(c,(k*197)%1080,570+(k*113)%1300,16+k%3*7,9,EARTH2,0)
        X=250+620*ease(t/(b+.2)); r=235; cy=960
        rect(c,-30,cy-r-36,X+30,2*r+72,BRICK,9)
        for k in range(18): 
            if k*62<X-20: [stroke(c,[(k*62,q),(k*62,q+36)],BRICK2,6) for q in(cy-r-36,cy+r)]
        rect(c,-30,cy-r,X+30,2*r,'#4a3428',7); 
        for k in range(3): xx=X-420+k*185; ell(c,xx,cy-r+70,34,34,'#ffe3a8',0,.35); circ(c,xx,cy-r+70,15,'#ffd23c',5); stroke(c,[(xx,cy-r),(xx,cy-r+50)],NAVY,6)
        for k in range(3): mp(c,X-90-k*170,cy+r-4,.9,['#c98b3f','#2f9aa8','#7a2e4d'][k],t*8+k,.5,.5+.5*sin(t*10+k),0,1,0,0)
        for k in range(7): f=(t*1.5+k/7)%1; circ(c,X+30-110*f,cy+100-150*f+260*f*f+(k%3)*25,13-5*f,EARTH2,5)
        tag(c,f'{int(82*ease(t/(b-.6)))} MILES',540,290,t/.3,110,NAVY)
        text(c,'132 KM',540,1320,64,'#ffffff',NAVY,14)
    else:
        u=t-b; sky(c,'#c9d6c8','#f2dfae',False,t); rect(c,-20,1330,W+40,H,EARTH,8); g=ease(u/1.8); bricks(c,80,430,720,900,int(350*g)+8)
        mp(c,900,1330,1.15,'#3b3f55',t*8,0,1,0,-1,0,1); k=(u*2)%1; c.save(); c.translate(860-340*k,900-190*sin(k*pi)-150*k); c.rotate(-k*5); rect(c,-34,-18,68,36,BRICK,5); c.restore()
        tag(c,'318,000,000 BRICKS',540,310,(u-.1)/.3,80)
def s7(c,t,T,st):
    c.set_source_rgba(*hexc('#a9bf7c')); c.paint(); 
    for k in range(60): x=(k*137)%760-10; y=390+(k*89)%860; rect(c,x,y,46+k%3*14,38+k%2*14,['#d9956b','#c97b5a','#e3c98f'][k%3],5)
    def R():
        c.new_path(); c.move_to(-40,900); c.curve_to(160,1060,260,960,330,860); c.curve_to(400,740,520,760,570,860); c.curve_to(640,990,740,900,830,830); c.curve_to(900,790,1000,800,1120,760)
    R(); c.set_line_cap(cairo.LINE_CAP_ROUND); col(c,NAVY); c.set_line_width(134); c.stroke(); g=ease((t-.8)/2); R(); col(c,MUCK2); c.set_line_width(118); c.stroke(); R(); col(c,CLEAN,g); c.set_line_width(118); c.stroke()
    P=lambda o:[(-40,o+850+0)]+[(q,o+850+24*sin(q/150)) for q in range(20,880,40)]+[(930,800+(o)*.18),(985,790+o*.1)]
    for o,d in((-330,0),(-215,.3),(270,.15)):
        p=P(o); f=ease((t-.1-d)/1.0); n=max(2,int(len(p)*f)); stroke(c,p[:n],NAVY,46); stroke(c,p[:n],BRICK,30)
        if f>=1:
            for q in range(9): z=((t*.35+q/9)%1)*(len(p)-1); i=int(z); a,b_=p[i],p[min(i+1,len(p)-1)]; circ(c,a[0]+(b_[0]-a[0])*(z-i),a[1]+(b_[1]-a[1])*(z-i),11,GAS,4)
    if t>1.6: [circ(c,1000+ (k*31)%70+20*sin(t*2+k),770+(k*23)%50,16,MUCK,5) for k in range(5)]
    c.save(); c.translate(330,1260); rect(c,-150,-52,300,90,CREAM,7); text(c,'LONDON',0,14,60,NAVY); c.restore()
    x=720+90*ease((t%1.2)/1.2); poly(c,[(x-110,1190),(x+50,1190),(x+50,1150),(x+130,1215),(x+50,1280),(x+50,1240),(x-110,1240)],RED)
    tag(c,'FAR DOWNSTREAM',540,280,(t-.2)/.3,88,NAVY)
def s8(c,t,T,st):
    b,d=st[1],st[2]; c.set_source_rgba(*hexc('#dbe3c8')); c.paint(); rect(c,-20,1190,W+40,H,'#8a7a5a',8)
    if t<d:
        gas(c,700,720,230,t,1,1); mp(c,250,1370,1.5,'#5a3d4a',0,0,0,1,1,1 if t>b else 0)
        if t<b: tag(c,'THE TWIST',540,300,t/.3,100,NAVY)
        else: tag(c,'BLAME THE AIR!',540,300,(t-b)/.3,92,NAVY)
    else:
        u=t-d; k=ease(u/.35); c.save(); c.translate(840,520); c.scale(.55,.55); gas(c,0,0,200,t,1,0); [stroke(c,[(-190*z,-150),(190*z,150)],NAVY,64) for z in(1,-1)]; [stroke(c,[(-190*z,-150),(190*z,150)],RED,44) for z in(1,-1)]; c.restore()
        c.save(); c.translate(430,1190); rect(c,-330,0,660,50,WOOD,8); poly(c,[(-130,-330),(130,-330),(105,0),(-105,0)],'#dfeef0',1,9); lv=-265+6*sin(t*4); poly(c,[(-124,lv),(124,lv),(102,-10),(-102,-10)],'#a8b06a',1,0); c.restore()
        c.save(); c.translate(500,860); c.scale(k+.001,k+.001); stroke(c,[(190,190),(330,330)],NAVY,64); stroke(c,[(190,190),(330,330)],WOOD,44); circ(c,0,0,262,'#c3cc86',26)
        for q in range(6):
            x=150*cos(q*pi/3+t*.5); y=140*sin(q*pi/3+t*.5); c.save(); c.translate(x if q else 0,y if q else 0); c.rotate(q+t*1.4); c.new_path(); c.move_to(-46,10); c.curve_to(-20,-26,20,26,46,-10); col(c,NAVY); c.set_line_width(44); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); c.new_path(); c.move_to(-46,10); c.curve_to(-20,-26,20,26,46,-10); col(c,RED); c.set_line_width(30); c.stroke(); stroke(c,[(56,-14),(78,-4+10*sin(t*12+q)),(98,-16)],NAVY,7); c.restore()
        c.restore(); tag(c,'IT WAS THE WATER',540,300,u/.3,88)
def s9(c,t,T,st):
    b=st[1]
    if t<b:
        sky(c,'#8ecbd0',FOG2,True,t); parliament(c,150,930,.78,t); rect(c,-20,925,W+40,60,STONE3,7); river(c,1010,t,0)
        for k in range(3): x=(k*420+t*130)%1300-100; y=1130+k*70; a=abs(sin(t*3+k))*110; c.save(); c.translate(x,y-a); c.rotate(.5*cos(t*3+k)); ell(c,0,0,58,26,SUN,7); poly(c,[(-50,0),(-96,-28),(-96,28)],SUN,1,7); circ(c,28,-6,6,NAVY); c.restore()
        rect(c,-20,1300,W+40,H,'#a89a7c',8); [stroke(c,[(k*180+60,1300),(k*180+60,1380)],'#8a7d62',7) for k in range(6)]; stroke(c,[(-20,1380),(1100,1380)],'#8a7d62',7)
        for k in range(3): mp(c,190+k*350,1385-18*abs(sin(t*7+k)),.95,['#3b3f55','#5a3d4a','#3f5548'][k],0,0,1,0)
        tag(c,'WRONG REASON, RIGHT FIX',540,255,(t-1)/.3,66,'#3f7d53')
    else:
        u=t-b; sky(c,'#8ecbd0',FOG2,False,t); y=720
        for k,(x,w,h) in enumerate(((20,130,250),(160,110,360),(300,150,210),(640,120,330),(780,140,240),(935,110,300))): rect(c,x,y-h,w,h,['#7fa3b0','#5f8796','#9bb8c2'][k%3],7); [rect(c,x+18+q*(w-50)/1.6,y-h+30+r*52,24,28,'#ffe9b8',0) for r in range(int(h/62)) for q in range(2)]
        rect(c,-20,y,W+40,60,'#8b8f92',7); rect(c,-20,y+60,W+40,H,EARTH,0); [ell(c,(k*197)%1080,y+110+(k*113)%1100,16+k%3*7,9,EARTH2,0) for k in range(24)]
        for k in range(4): x=(k*300+t*(110 if k%2 else -90))%1240-80; person(c,x,y+34,.5,[RED,'#2b6cb0',GOLD,'#7a2e4d'][k],t*9+k,None,.6)
        cy=1070; circ(c,540,cy,262,BRICK,9)
        for k in range(24): a=k*pi/12; stroke(c,[(540+216*cos(a),cy+216*sin(a)),(540+256*cos(a),cy+256*sin(a))],BRICK2,7)
        circ(c,540,cy,212,'#4a3428',8); c.save(); c.new_path(); c.arc(540,cy,208,0,2*pi); c.clip(); c.new_path(); c.move_to(300,1400); [c.line_to(q,cy+60+12*sin(q/40+t*5)) for q in range(300,800,16)]; c.line_to(800,1400); c.close_path(); col(c,MUCK2); c.fill(); [ell(c,300+((t*170+k*110)%500),cy+110+(k%3)*36,26,9,MUCK,0) for k in range(6)]; c.restore()
        x=540; stroke(c,[(540,y+66),(540,cy-262)],NAVY,12); tag(c,'STILL IN USE',540,300,(u-.2)/.3,100)
L=lambda *a:[(x,x) if isinstance(x,str) else x for x in a]
SCENES=[dict(draw=s0,lines=L("London's politicians were once beaten by a smell."),hold=.5),
dict(draw=s1,lines=L(('It is eighteen fifty-eight. More than two million people live here.','It is 1858. More than two million people live here.'),('And their waste ends up in the river Tems.','And their waste ends up in the river Thames.'))),
dict(draw=s2,lines=L('Then comes a heat wave.','Picture a toilet that nobody flushes, all summer long.'),hold=.2),
dict(draw=s3,lines=L('Parliament stood right next to the river.','They soaked the curtains in chemicals to hide the smell.')),
dict(draw=s4,lines=L('It did not work.','Politicians fled the riverside rooms, handkerchiefs on their noses.')),
dict(draw=s5,lines=L('Suddenly, they were in a hurry.',('In just eighteen days, new sewers became law.','In just 18 days, new sewers became law.')),hold=.4),
dict(draw=s6,lines=L(('Engineer Joseph Bazzle-jet built eighty-two miles of big main sewers.','Engineer Joseph Bazalgette built 82 miles of big main sewers.'),('The project took three hundred and eighteen million bricks!','The project took 318 million bricks!'))),
dict(draw=s7,lines=L('The tunnels carried the waste far down the river, past the city.'),hold=.3),
dict(draw=s8,lines=L('But here is the twist.','Back then, many people blamed bad air for diseases like cholera.','The real problem was dirty water.'),hold=.2),
dict(draw=s9,lines=L('So they fought a smell, and helped beat a disease by accident.','And those old tunnels? London still uses them today.'),hold=.7)]
_w=lambda d:np.sin(np.linspace(0,pi,int(d*SR)))**2
def sfx(x):
    s=[q['starts'] for q in x]; th=lambda d,lo,hi,k:noise(d,lo,hi,k)*np.exp(-np.linspace(0,7,int(d*SR)))
    return [(1,.2,noise(4,200,900,1)*_w(4),.12),(3,s[3][1]+.3,noise(2,1500,6000,2)*_w(2),.05),(4,s[4][1],noise(1.6,80,500,3)*_w(1.6),.2),(5,s[5][1]+1.85,th(.35,50,900,4),.7),(7,.3,noise(3,200,900,5)*_w(3),.12)]+[(6,s[6][1]+k*.24,th(.1,300,2000,6+k),.15) for k in range(8)]
QUIET=[]
