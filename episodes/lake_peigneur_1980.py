# Lake Peigneur, Louisiana, 1980: a drilling accident drains a lake into a salt mine. Nobody died.
from lib import *
META=dict(title='The Lake That Vanished Down a Hole')
MUD,MUD2,SALT,SALT2,CAVE='#8a5a3c','#6b432c','#e9e4ee','#c9c0d6','#4a4560'
GRASS,YEL='#6f9a4f','#f2b632'
def stroke(c,pts,h,w,a=1):
    c.new_path(); c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; col(c,h,a); c.set_line_width(w); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
def worker(c,x,y,s,coat,ph=0,run=0,arm=0,sad=0):
    person(c,x,y,s,coat,ph,None,run,1,arm,sad)
    c.save(); c.translate(x,y); c.scale(s,s); c.new_path(); c.arc(0,-292,60,pi,2*pi); c.close_path(); col(c,YEL); c.fill_preserve(); col(c,NAVY); c.set_line_width(7); c.stroke(); rect(c,-74,-300,148,16,YEL,6); circ(c,0,-322,13,CREAM,4); c.restore()
def tree(c,x,y,s,t=0):
    c.save(); c.translate(x,y); c.rotate(.02*sin(t*1.5+x)); c.scale(s,s); rect(c,-14,-120,28,120,WOOD2,5)
    for dx,dy,r in((-55,-150,60),(55,-150,60),(0,-205,75)): circ(c,dx,dy,r,'#4a7c59',6)
    for dx,dy,r in((-50,-150,54),(50,-150,54),(0,-190,70)): circ(c,dx,dy,r,'#5b9168')
    c.restore()
def rig(c,t,pipe=0):
    "boorplatform, oorsprong = waterlijn"
    if pipe:
        rect(c,-9,-120,18,120+pipe,'#8b959c',4)
        for k in range(int(pipe//46)): stroke(c,[(-8,(k*46+t*90)%pipe),(8,(k*46+t*90)%pipe+12)],NAVY,4)
    for x in(-150,-60,60,150): rect(c,x-10,-90,20,190,'#55707a',5)
    rect(c,-200,-125,400,40,RED,7)
    for a,b in(((-85,-125),(-22,-540)),((85,-125),(22,-540))): stroke(c,[a,b],NAVY,20); stroke(c,[a,b],YEL,10)
    for k in range(6):
        u,v=k/6,(k+1)/6; y0,y1=-125-415*u,-125-415*v; w0,w1=85-63*u,85-63*v
        stroke(c,[(-w0,y0),(w1,y1)],NAVY,7); stroke(c,[(w0,y0),(-w1,y1)],NAVY,7); stroke(c,[(-w1,y1),(w1,y1)],NAVY,7)
    rect(c,-36,-566,72,30,RED,6); rect(c,-190,-205,86,80,CREAM,6); rect(c,-170,-185,44,32,'#8ecbd0',4)
def barge(c,s=1,k=0):
    c.save(); c.scale(s,s); poly(c,[(-130,-40),(130,-40),(105,35),(-105,35)],['#b5653f','#55707a','#7a2e4d'][k%3],1,7)
    for x in(-70,0,70): rect(c,x-28,-78,56,38,[GOLD,CREAM,'#8ecbd0'][(k+x//70)%3],6)
    c.restore()
def tug(c,s=1):
    c.save(); c.scale(s,s); rect(c,-45,-105,80,65,CREAM,6); rect(c,-28,-90,24,24,'#8ecbd0',4); rect(c,45,-120,26,80,RED,6); poly(c,[(-110,-40),(125,-55),(100,30),(-90,30)],'#2b6cb0',1,7); c.restore()
def lake(c,t,lev,spin=1,cy=880,rx=500,ry=300):
    "schuin van boven: meer met draaikolk, lev = 1 vol, 0 leeg"
    def el(r,h,line=0,a=1,dy=0):
        c.save(); c.translate(540,cy+dy); c.scale(rx*r,ry*r); c.new_path(); c.arc(0,0,1,0,2*pi); c.restore(); col(c,h,a); (c.fill() if not line else (c.fill_preserve(),col(c,NAVY),c.set_line_width(line),c.stroke()))
    el(1.05,MUD2,8); el(1,MUD)
    for k in range(3): el(.8-.2*k,MUD2,0,.35,18*k)
    w=.16+.84*lev; el(w,SEA2,0,1,(1-lev)*30); el(w*.8,SEA,0,.7,(1-lev)*34); 
    for a0 in range(5):
        pts=[]
        for q in range(26):
            r=w*(.94-.86*q/25); a=a0*2*pi/5+q*.17-t*3.2*spin; pts.append((540+cos(a)*rx*r,cy+(1-lev)*32+sin(a)*ry*r+30*(q/25)))
        stroke(c,pts,CREAM,9,.7)
    el(.13,NAVY,0,1,34)
def bank(c,t):
    sky(c,t=t); rect(c,0,560,W,H,GRASS,0)
    for x,y,s in((90,600,.8),(260,570,.6),(800,575,.65),(985,610,.85)): tree(c,x,y,s,t)
def s0(c,t,T,st):
    cam(c,1+.05*t/T); bank(c,t); lake(c,t,1-ease((t-.7)/(T-1.3)))
    for x,s in((120,.55),(960,.55)): person(c,x,1290,s*1.3,[RED,'#2b6cb0'][x>500],0,None,0,1,ease((t-.8)/.3),1)
    tag(c,'WHOLE LAKE: GONE',540,330,(t-1.0)/.3,80)
def s1(c,t,T,st):
    b=st[2]; sky(c,t=t); rect(c,0,860,W,H,GRASS,0)
    for x,s in((70,.8),(210,.6),(900,.7),(1020,.9)): tree(c,x,880,s,t)
    waves(c,930,t,SEA2,10,ph=1)
    c.save(); c.translate(560,1010+4*sin(t*2)); c.scale(1.12,1.12); rig(c,t,250); c.restore()
    c.save(); c.translate(560,1010); worker(c,150,-140,.42,'#2b6cb0',t*8,.5); worker(c,20,-140,.42,'#4a7c59',0,0,.5+.5*sin(t*6)); c.restore()
    waves(c,1000,t,SEA,12,.72); c.move_to(0,H); [c.line_to(x,1235+14*sin(x/90)) for x in range(0,W+30,30)]; c.line_to(W+30,H); c.close_path(); col(c,MUD); c.fill_preserve(); col(c,NAVY); c.set_line_width(7); c.stroke()
    tag(c,'LOUISIANA, 1980',540,300,t/.3,80,NAVY) if t<b else tag(c,'3 METERS DEEP',540,300,(t-b)/.3,84)
    k=ease((t-b)/.4)
    if k>0:
        stroke(c,[(190,1010),(190,1010+210*k)],CREAM,12)
        for y in(1010,1010+210*k): stroke(c,[(155,y),(225,y)],CREAM,12)
def mine(c,t,y0=880,miners=True,flood=0):
    "zoutmijn met pilaren"
    rect(c,-20,y0,W+40,H,SALT,8)
    for k in range(14): x=(k*173)%1080; y=y0+30+(k*97)%900; poly(c,[(x,y),(x+34,y-18),(x+52,y+12),(x+16,y+26)],SALT2,1,0)
    for x in(50,395,740): 
        c.save(); c.new_path(); c.move_to(x,y0+400); c.line_to(x,y0+140); c.curve_to(x+10,y0+70,x+270,y0+70,x+290,y0+140); c.line_to(x+290,y0+400); c.close_path(); col(c,CAVE); c.fill_preserve(); col(c,NAVY); c.set_line_width(8); c.stroke()
        circ(c,x+145,y0+125,16,'#ffe9b8',4); poly(c,[(x+130,y0+138),(x+160,y0+138),(x+255,y0+396),(x+35,y0+396)],'#ffe9b8',.16,0); c.restore()
    for x in(340,685): rect(c,x-4,y0+300,63,96,CAVE,0)
    if flood: rect(c,54,y0+396-240*flood,972,240*flood,SEA2,0)
def truck(c,x,y):
    c.save(); c.translate(x,y); poly(c,[(-90,-95),(40,-95),(25,-30),(-80,-30)],GOLD,1,6)
    for k in range(4): circ(c,-65+k*28,-100-(k%2)*9,18,'#ffffff',4)
    rect(c,35,-85,60,55,RED,6); rect(c,55,-75,30,24,'#8ecbd0',4); [(circ(c,q,-18,20,NAVY),circ(c,q,-18,8,CREAM)) for q in(-50,55)]; c.restore()
def s2(c,t,T,st):
    p=ease((t-.1)/1.4); c.translate(0,330*(1-p)); rect(c,0,-500,W,2600,'#8ecbd0',0)
    waves(c,390,t,SEA2,8); c.save(); c.translate(540,390); c.scale(.62,.62); rig(c,t,560); c.restore()
    c.save(); c.rectangle(0,385,W,155); c.clip(); waves(c,400,t,SEA,8,.6); c.restore()
    rect(c,-20,530,W+40,390,MUD,8)
    for k in range(16): circ(c,(k*211)%1080,580+(k*67)%280,12+k%3*5,MUD2)
    rect(c,534,390,12,410,'#8b959c',3); poly(c,[(515,795),(565,795),(540,840)],RED,1,5)
    mine(c,t); 
    for k,(x,cl) in enumerate(((120,'#2b6cb0'),(480,'#4a7c59'),(620,RED),(960,'#2b6cb0'))): worker(c,x+12*sin(t*2+k),1278,.52,cl,t*7+k,.4)
    truck(c,200+t/T*620,1280)
    tag(c,'SALT MINE',540,690,(t-1.1)/.3,84) if t<st[1] else tag(c,'ABOUT 50 PEOPLE',540,690,(t-st[1])/.3,76,NAVY)
def s3(c,t,T,st):
    b,d=st[1],st[2]; lean=ease((t-b)/2.2); sky(c,'#5c7f8c','#e8cfa0',False,t*4); rect(c,0,850,W,100,GRASS,0)
    for x,s in((70,.7),(200,.55),(900,.6),(1020,.8)): tree(c,x,870,s,t)
    waves(c,930,t,SEA2,12,ph=1); sh=(6*sin(t*38) if t<b else 2*sin(t*20))
    c.save(); c.translate(430+sh,1010+70*lean); c.rotate(-.30*lean); c.scale(1.15,1.15); rig(c,0,170); c.restore()
    waves(c,1020,t,SEA,16,.88); waves(c,1190,t*.8,DEEP,18,1,2,300)
    g=ease((t-d+.3)/2)*330; k=ease((t-b-.6)/.6)
    if k>0:
        c.save(); c.translate(660+g*.75,1130+8*sin(t*5)+60*(1-k)); c.scale(k,k)
        for q in range(3): worker(c,-70+q*70,10,.5,['#2b6cb0','#4a7c59',RED][q],0,0,.5+.5*sin(t*9+q),1)
        poly(c,[(-150,-55),(170,-55),(130,40),(-120,40)],CREAM,1,8); rect(c,-172,-75,34,70,NAVY,0); c.restore()
        for q in range(4): stroke(c,[(470+g*.6-q*30,1165+q*10),(500+g*.6-q*30,1165+q*10)],CREAM,8,.6)
    tag(c,'STUCK!',540,300,t/.25,110) if t<b else tag(c,'EVERYBODY OFF!',540,300,(t-d)/.25,88)
def s4(c,t,T,st):
    b=st[1]; c.set_source_rgba(*hexc(SALT)); c.paint()
    for k in range(22): x=(k*233)%1080; y=(k*161)%1920; poly(c,[(x,y),(x+44,y-22),(x+66,y+14),(x+20,y+32)],SALT2,1,0)
    if t<b:
        k=ease(t/1.6); rect(c,520,-20,40,380+260*k,'#8b959c',7)
        for q in range(12): 
            y=(q*60+t*200)%(370+260*k); stroke(c,[(524,y),(556,y+20)],NAVY,6)
        yy=360+260*k; poly(c,[(470,yy),(610,yy),(590,yy+70),(540,yy+110),(490,yy+70)],RED,1,8)
        c.save(); c.new_path(); c.move_to(130,1420); c.line_to(130,900); c.curve_to(160,730,920,730,950,900); c.line_to(950,1420); c.close_path(); col(c,CAVE); c.fill_preserve(); col(c,NAVY); c.set_line_width(10); c.stroke(); c.restore()
        worker(c,300,1300,1.05,'#2b6cb0',0,0,1,1); worker(c,790,1300,1.05,'#4a7c59',0,0,1,1)
        if t>1.3:
            for q in range(7):
                f=((t-1.3)*1.6+q*.15)%1; circ(c,540+(q-3)*36*f,800+470*f,14,SALT2,4)
        tag(c,'PROBABLY...',540,300,(t-.2)/.3,84,NAVY)
    else:
        u=t-b; circ(c,300,820,205,NAVY); circ(c,300,820,185,'#22182e'); 
        for q in range(3): circ(c,300,820,150-40*q,'#0c0814',0,.4)
        x=780; y=820+18*sin(u*3); c.save(); c.translate(x,y); c.rotate(u*.5); circ(c,0,0,205,'#d9964a',9); circ(c,0,0,172,'#f6cf6a'); 
        for q in range(9): a=q*2.4; r=50+(q%3)*46; circ(c,cos(a)*r,sin(a)*r,25,RED,4)
        for q in range(4): a=q*pi/4; stroke(c,[(-cos(a)*200,-sin(a)*200),(cos(a)*200,sin(a)*200)],'#b8752f',5)
        c.restore(); text(c,'THE HOLE',300,1120,62,NAVY); text(c,'A PIZZA',780,1120,62,NAVY); text(c,'=',540,850,130,RED); tag(c,'36 CM WIDE',540,360,(u-.2)/.3,92)
def s5(c,t,T,st):
    b=st[1]
    if t<b:
        c.set_source_rgba(*hexc('#a8d5d8')); c.paint()
        for k in range(8): rect(c,k*150-30,0,5,1200,'#cfeaea',0); rect(c,0,k*150,W,5,'#cfeaea',0)
        rect(c,0,1180,W,H,'#e6b58a',0); u=ease((t-.9)/(b-.9)); y=800+210*u
        def tub(): c.new_path(); c.move_to(130,740); c.line_to(950,740); c.curve_to(940,1000,880,1100,760,1110); c.line_to(320,1110); c.curve_to(200,1100,140,1000,130,740); c.close_path()
        for x in(300,780): rect(c,x-25,1100,50,85,GOLD,7)
        tub(); col(c,'#ffffff'); c.fill(); c.save(); tub(); c.clip(); waves(c,y,t,SEA2,8); 
        for q in range(4): c.save(); c.translate(540,y+30+q*22); c.scale(1,.22); c.new_path(); c.arc(0,0,130-q*30,t*9+q,t*9+q+4.6); c.restore(); col(c,CREAM,.8 if t>.9 else 0); c.set_line_width(8); c.stroke()
        c.restore(); tub(); col(c,NAVY); c.set_line_width(12); c.stroke(); rect(c,105,715,870,40,'#ffffff',8)
        c.save(); c.translate(730-150*u,y-10); c.rotate(.2*sin(t*5)); 
        c.new_path(); c.move_to(-60,-30); c.curve_to(-50,40,60,40,70,-35); c.line_to(25,-25); c.close_path(); col(c,'#ffc93c'); c.fill_preserve(); col(c,NAVY); c.set_line_width(6); c.stroke(); circ(c,-35,-55,34,'#ffc93c',6); poly(c,[(-66,-60),(-98,-48),(-64,-42)],SUN,1,5); circ(c,-42,-62,5,NAVY); c.restore()
        p=ease((t-.5)/.5); py=1085-560*p; stroke(c,[(540,py-10),(560+60*sin(t*3)*p,py-90),(540,min(py-150,480))],'#8b959c',9); poly(c,[(500,py-14),(580,py-14),(568,py+22),(512,py+22)],NAVY,1,5)
        if u>0: rect(c,526,1112,28,75,SEA2,0); 
        tag(c,'PLUG OUT!',540,300,(t-.6)/.25,96)
    else:
        u=ease((t-b-.2)/(T-b-.4)); c.set_source_rgba(*hexc('#8ecbd0')); c.paint(); waves(c,400+90*u,t*3,SEA2,12); rect(c,-20,560,W+40,360,MUD,8)
        mine(c,t,880,True,.15+.8*u); w=24+200*u
        poly(c,[(540-w*1.7,556),(540+w*1.7,556),(540+w,900),(540+w*.8,1000),(540-w*.8,1000),(540-w,900)],SEA2,1,8)
        rect(c,540-w*.72,985,w*1.44,140,SEA2,0)
        for q in range(12):
            f=(t*1.5+q*.083)%1; x=540+(((q*37)%20)/10-1)*w*.6; stroke(c,[(x,560+470*f),(x,610+470*f)],CREAM,8,.8)
        for s in(-1,1):
            c.save(); c.translate(540+s*(w*1.5+110),760); c.scale(s,1); poly(c,[(-30,-24),(30,-24),(30,-55),(85,0),(30,55),(30,24),(-30,24)],RED); c.restore()
        tag(c,'SALT DISSOLVES',540,300,(t-b)/.3,84)
def s6(c,t,T,st):
    bank(c,t); lake(c,t,.93,1.3); n=0
    def spiral(at,a0,f,r0=.86):
        u=max(0,min(1,(t-at)/1.5)); r=r0*(1-u)**.8; a=a0-(1.5*t+3.5*u*u); x,y=540+cos(a)*500*r,880+sin(a)*300*r+30*u
        if u<1: c.save(); c.translate(x,y); c.scale(1-.75*u,1-.75*u); c.rotate(.25*sin(t*4+a0)+u*2); f(); c.restore()
        return u>=1
    rigd=ease((t-.2)/1.3); c.save(); c.translate(540,900+40*rigd); c.rotate(-.5*rigd); c.scale(.85*(1-rigd*.85),.85*(1-rigd*.85)); (rig(c,0) if rigd<1 else 0); c.restore()
    b=st[1]; spiral(b-.35,2.5,lambda:tug(c,.8))
    n=sum(spiral(b+.55+k*.13,k*.571+t*0,lambda:barge(c,.5,k),.62+.3*(k%2)) for k in range(11))
    tag(c,'PLATFORM: GONE',540,310,t/.3,80,NAVY) if t<b else tag(c,'TUGBOAT: GONE',540,310,(t-b)/.3,80,NAVY) if t<b+1.1 else tag(c,'11 BARGES: GONE',540,310,(t-b-1.1)/.3,80)
def s7(c,t,T,st):
    b=st[1]; rect(c,0,0,W,H,'#8ecbd0',0); rect(c,-20,430,W+40,H,SALT,8)
    for k in range(20): x=(k*233)%1080; y=480+(k*161)%1400; poly(c,[(x,y),(x+44,y-22),(x+66,y+14),(x+20,y+32)],SALT2,1,0)
    rect(c,330,380,420,1600,CAVE,10); u=ease((t-.8)/(T-1.6)); y=1210-390*u
    wy=1330-330*u; rect(c,335,wy,410,900,SEA2,0); 
    for k in range(5): f=(t*2+k*.2)%1; circ(c,360+k*90,wy-30*sin(f*pi),14,CREAM,0,.8)
    rect(c,300,360,480,46,RED,8); rect(c,532,390,16,max(0,y-690+300),NAVY,0); circ(c,540,384,34,GOLD,7)
    rect(c,350,y-300,380,330,'#6a6485',9); 
    for k in range(4): worker(c,405+k*90,y+18,.72,['#2b6cb0',RED,'#4a7c59','#7a2e4d'][k],0,0,(.5+.5*sin(t*8+k)) if t>b else 0,0 if t>b else 1)
    for k in range(6): rect(c,350+k*74,y-300,9,330,NAVY,0)
    rect(c,340,y+15,400,24,GOLD,7); rect(c,340,y-320,400,26,GOLD,7)
    on=int(t*5)%2
    for x in(170,910):
        circ(c,x,620,60,RED if on else '#7a2e2a',8)
        if on:
            for q in range(8): a=q*pi/4; stroke(c,[(x+cos(a)*78,620+sin(a)*78),(x+cos(a)*108,620+sin(a)*108)],RED,10)
    tag(c,'ALARM!',540,270,t/.25,104) if t<b else tag(c,'EVERYONE SAFE',540,270,(t-b-.1)/.3,90,'#3f7d53')
def s8(c,t,T,st):
    b=st[1]; sky(c,t=t); rect(c,-20,640,560,H,MUD,8); rect(c,-20,640,560,40,GRASS,6)
    for k in range(12): circ(c,(k*131)%480+10,760+(k*89)%900,15+k%3*6,MUD2)
    rect(c,540,1180,W,H,MUD2,0); 
    c.new_path(); c.move_to(-20,585); c.line_to(480,585); c.curve_to(640,590,690,720,700,1200); c.line_to(500,1200); c.line_to(500,690); c.line_to(-20,690); c.close_path(); col(c,SEA2); c.fill_preserve(); col(c,NAVY); c.set_line_width(8); c.stroke()
    for k in range(7):
        f=(t*.9+k/7)%1; stroke(c,[(-60+480*f,612+(k%3)*24),(10+480*f,612+(k%3)*24)],CREAM,9,.8)
        g=(t*1.6+k/7)%1; x=525+k*23; y0=640+max(0,k-3)*42; stroke(c,[(x,y0+(1130-y0)*g),(x,min(1190,y0+70+(1130-y0)*g))],CREAM,10,.8)
    waves(c,1200,t*2,SEA2,14); waves(c,1270,t*2,SEA,14)
    for k in range(9): f=(t*1.7+k*.11)%1; circ(c,520+k*26+(k-4)*30*f,1200-90*sin(f*pi),22-12*f,CREAM,0,.85)
    tree(c,80,585,.55,t)
    if t<b:
        k=max(.01,pop(t/.3)); c.save(); c.translate(250,470); c.scale(k,k); poly(c,[(-120,-26),(40,-26),(40,-66),(130,0),(40,66),(40,26),(-120,26)],RED); c.restore(); tag(c,'WRONG WAY!',540,290,(t-.4)/.3,92)
    else: person(c,900,1185,.62,RED,0,None,0,1,1); person(c,1000,1185,.5,'#2b6cb0',0,None,0,1,.8); rect(c,840,1180,W,40,MUD,7); tag(c,'TALLEST WATERFALL',540,290,(t-b)/.3,78)
def s9(c,t,T,st):
    b=st[1]
    if t<b:
        sky(c,t=t); rect(c,0,680,W,100,GRASS,0); [tree(c,x,700,.6,t) for x in(60,190,890,1020)]; waves(c,770,t,SEA2,10)
        n=0
        for k in range(9):
            at=.25+k*.2; u=(t-at)/.55; x=190+(k%3)*350; y=880+(k//3)*165
            if u>0:
                n+=1; h=-150*sin(min(1,u)*pi)+(1-min(1,u))*70; c.save(); c.translate(x,y+h+6*sin(t*3+k)); c.rotate(.12*sin(t*3+k)); barge(c,.95,k); c.restore()
                for q in range(5): f=min(1,u); circ(c,x+(q-2)*60*(.5+f),y+20-120*sin(f*pi)*(1-abs(q-2)*.2),16*(1-f)+.1,CREAM)
            c.save(); c.rectangle(x-175,y+22,350,60); c.clip(); waves(c,y+30,t,SEA2,5); c.restore()
        waves(c,1290,t,SEA,10); tag(c,f'{max(n,1)} OF 11',540,320,(t-.2)/.3,100,NAVY)
    else:
        u=ease((t-b-.3)/1.8); c.set_source_rgba(*hexc('#8ecbd0')); c.paint(); sky(c,t=t); rect(c,-20,500,W+40,H,MUD,8)
        d=100+620*u; c.new_path(); c.move_to(120,496); c.curve_to(200,496+d*.8,330,496+d,560,496+d); c.curve_to(760,496+d,860,496+d*.7,960,496); c.close_path(); col(c,SEA); c.fill_preserve(); col(c,NAVY); c.set_line_width(9); c.stroke()
        for k in range(4): x=360+(k*130+t*50)%360; y=496+d*(.25+.13*k); c.save(); c.translate(x,y); c.scale(.6,.6); poly(c,[(-60,0),(-100,-28),(-100,28)],SUN,1,5); c.save(); c.scale(1,.55); circ(c,0,0,62,SUN,6); c.restore(); circ(c,30,-8,7,NAVY); c.restore()
        c.save(); c.translate(540+30*sin(t),490); barge(c,.6,1); c.restore(); [tree(c,x,505,.6,t) for x in(50,1030)]
        stroke(c,[(540,520),(540,480+d)],CREAM,8,.8); text(c,f'{int(3+57*u)} METERS',540,560+d*.5,70,'#ffffff',NAVY,14)
        tag(c,'DEEPEST IN THE STATE',540,300,(t-b)/.3,74) if t<st[2] else tag(c,'...AND SALTY',540,300,(t-st[2])/.3,96,NAVY)
L=lambda *a:[(x,x) if isinstance(x,str) else x for x in a]
SCENES=[dict(draw=s0,lines=L('This entire lake disappeared down a hole.'),hold=.5),
dict(draw=s1,lines=L(('Louisiana, nineteen eighty.','Louisiana, 1980.'),'An oil crew is drilling in a lake.','It is only about three meters deep.')),
dict(draw=s2,lines=L('But under this lake lies a giant salt mine.','About fifty people are at work down there.')),
dict(draw=s3,lines=L('Suddenly, the drill gets stuck.','Then the whole platform starts to lean.','The crew gets off just in time.')),
dict(draw=s4,lines=L('The drill had probably broken into the mine.','The hole was only as wide as a large pizza.')),
dict(draw=s5,lines=L('It was like pulling the plug out of a bathtub.','But this drain was made of salt. The water dissolved it, and the hole kept growing.')),
dict(draw=s6,lines=L('A whirlpool swallowed the platform.','Then a tugboat, and eleven barges.'),hold=.6),
dict(draw=s7,lines=L('Down in the mine, the alarm went off.','And everyone got out alive.'),hold=.3),
dict(draw=s8,lines=L('Then a canal started to flow backwards, into the empty lake.','For a few days, it was the tallest waterfall in Louisiana.')),
dict(draw=s9,lines=L('Later, nine of the barges popped back up, like corks.','And that shallow little lake? Now it is the deepest one in the state.','And the water is salty.'),hold=.7)]
_w=lambda d:np.sin(np.linspace(0,pi,int(d*SR)))**2
def sfx(x):
    s=[q['starts'] for q in x]; th=lambda d,lo,hi,k:noise(d,lo,hi,k)*np.exp(-np.linspace(0,7,int(d*SR)))
    return [(0,.6,noise(2,200,1600,1)*_w(2),.18),(3,.1,th(.5,40,500,2),.6),(3,s[3][1],noise(2.2,60,400,3)*_w(2.2),.3),(4,1.3,th(.5,50,900,4),.5),(5,.6,th(.25,300,2500,5),.35),(5,s[5][1],noise(4,150,1300,6)*_w(4),.17),(6,.1,noise(4,120,1100,7)*_w(4),.2),(8,.1,noise(5,300,2600,8)*_w(5),.13)]+[(9,.25+k*.2,th(.18,250,1400,20+k),.32) for k in range(9)]
QUIET=[]
