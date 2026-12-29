# The Mechanical Turk, 1770: a chess "robot" with a human hidden inside.
from lib import *
META=dict(title='The 1770 Chess Robot With a Secret')
WALL,WALL2,FLOOR,SKIN,PUR,GRN='#7a2e4d','#8d3a5b','#5b3a2e','#f3c49b','#5a3d7a','#3f7d63'
def stroke(c,pts,h,w,a=1):
    c.new_path(); c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; col(c,h,a); c.set_line_width(w); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
def shape(c,h,line=7): col(c,h); c.fill_preserve(); col(c,NAVY); c.set_line_width(line); c.stroke()
def room(c,t,wall=WALL,wall2=WALL2,fy=1180):
    c.set_source_rgba(*hexc(wall)); c.paint()
    for k in range(6): rect(c,k*200+20,0,90,fy,wall2,0)
    rect(c,-20,fy,W+40,H,FLOOR,8)
    for k in range(9): stroke(c,[(k*150-100,H),(300+k*60,fy+6)],'#4a2e24',5)
    for x in(120,960):
        rect(c,x-6,520,12,60,GOLD,3); circ(c,x,500,60+4*sin(t*9+x),'#ffe9b8',0,.25); flame(c,x,505,1,t+x)
def flame(c,x,y,s,t):
    c.save(); c.translate(x,y); c.scale(s,s*(1+.1*sin(t*13))); c.new_path(); c.move_to(0,-46); c.curve_to(26,-14,20,12,0,12); c.curve_to(-20,12,-26,-14,0,-46); col(c,SUN); c.fill(); circ(c,0,0,9,'#ffe9b8'); c.restore()
def gear(c,x,y,r,a,h=GOLD):
    c.save(); c.translate(x,y); c.rotate(a); n=10; c.new_path()
    for k in range(n*4): q=k*2*pi/(n*4); R=r*(1.0 if k%4<2 else .78); c.line_to(cos(q)*R,sin(q)*R)
    c.close_path(); shape(c,h,5); circ(c,0,0,r*.34,WOOD2,5); [circ(c,cos(q*pi/2)*r*.55,sin(q*pi/2)*r*.55,r*.1,WOOD2) for q in range(4)]; c.restore()
def piece(c,x,y,s=1,h=CREAM,k='pawn',rot=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s)
    poly(c,[(-20,-8),(-9,-48),(9,-48),(20,-8)],h,1,5); rect(c,-25,-12,50,12,h,5)
    if k=='pawn': circ(c,0,-58,16,h,5)
    if k=='king': poly(c,[(-18,-48),(-24,-84),(24,-84),(18,-48)],h,1,5); rect(c,-4,-108,8,24,h,4); rect(c,-11,-101,22,7,h,3)
    if k=='rook': rect(c,-20,-78,40,30,h,5); [rect(c,q,-88,10,12,h,4) for q in(-20,-5,10)]
    c.restore()
def turk(c,t,hand=(-150,-420),man=None,xr=0,L=0,R=0,lit=1,head=0,back=True):
    "kast 660 breed, 360 hoog, oorsprong = midden onder; hand = plek van de houten hand"
    # figuur achter de kast
    c.new_path(); c.move_to(-130,-350); c.curve_to(-150,-560,-90,-610,0,-615); c.curve_to(90,-610,150,-560,130,-350); c.close_path(); shape(c,GRN,8)
    poly(c,[(-34,-612),(34,-612),(0,-420)],CREAM,1,6)
    for y in(-560,-510,-460): circ(c,0,y,8,GOLD,3)
    c.save(); c.translate(0,-670); c.rotate(head)
    circ(c,0,0,72,'#d9a06b',8)
    for d in(-1,1): circ(c,d*25,-4,10,'#ffffff',4); circ(c,d*25-3,-2,5,NAVY); stroke(c,[(d*12,-26),(d*40,-30)],NAVY,7)
    c.new_path(); c.move_to(-38,30); c.curve_to(-18,10,18,10,38,30); c.curve_to(18,26,-18,26,-38,30); c.close_path(); col(c,NAVY); c.fill(); stroke(c,[(-14,46),(14,46)],NAVY,5)
    for y,w,h in((-52,88,44),(-86,74,42),(-116,50,34)): c.new_path(); c.save(); c.translate(0,y); c.scale(w,h); c.arc(0,0,1,0,2*pi); c.restore(); shape(c,CREAM,7)
    circ(c,0,-62,13,RED,5); c.restore()
    # stilstaande arm + bewegende arm
    stroke(c,[(120,-540),(190,-440),(150,-385)],NAVY,54); stroke(c,[(120,-540),(190,-440),(150,-385)],GRN,38); circ(c,150,-385,22,'#d9a06b',6)
    hx,hy=hand; ex,ey=(-110+hx)/2-50,min(-430,(-540+hy)/2+20); stroke(c,[(-110,-545),(ex,ey),(hx,hy)],NAVY,54); stroke(c,[(-110,-545),(ex,ey),(hx,hy)],GRN,38); circ(c,hx,hy,26,'#d9a06b',6); circ(c,ex,ey,14,GOLD,5)
    # kast
    rect(c,-330,-345,660,320,WOOD,9); rect(c,-350,-372,700,34,WOOD2,8)
    for x in(-290,290): circ(c,x,-14,20,NAVY); circ(c,x,-14,8,GOLD)
    for i,(x,w,o) in enumerate(((-305,190,L),(-90,395,R))):
        rect(c,x,-315,w,225,'#2a1a18' if (o or xr) else '#a05a34',6)
        if (o or xr): 
            c.save(); c.rectangle(x+3,-312,w-6,219); c.clip()
            if man is None or (man<0 and i==1 and not xr) or (man>0 and i==0) :
                if i==0: gear(c,-250,-250,48,t*1.6); gear(c,-175,-195,42,-t*1.9,'#b98a3c'); gear(c,-245,-140,36,t*2.2,CREAM)
                else: gear(c,-30,-240,46,-t*1.5); gear(c,55,-170,58,t*1.2,'#b98a3c'); gear(c,240,-230,44,t*1.7,CREAM)
            c.restore()
        else:
            rect(c,x+18,-297,w-36,189,WOOD,5); circ(c,x+w-34 if i==0 else x+34,-202,10,GOLD,4)
    rect(c,-305,-78,610,38,'#a05a34',5); circ(c,-60,-59,8,GOLD,3); circ(c,60,-59,8,GOLD,3)
    for o,x,w,d in((L,-305,190,-1),(R,305,180,1)):
        if o: q=o*w*.62; poly(c,[(x,-315),(x+d*q,-340),(x+d*q,-70),(x,-90)],'#a05a34',1,7); circ(c,x+d*q*.8,-200,9,GOLD,3)
def pieces(c,skip=(),dx=0):
    for k,(x,h,kk) in enumerate(((-265,CREAM,'king'),(-195,CREAM,'pawn'),(-60,NAVY,'pawn'),(10,CREAM,'pawn'),(75,'#8b959c','rook'),(235,'#8b959c','pawn'),(295,'#8b959c','king'))):
        if k not in skip: piece(c,x,-372,.78,'#8b959c' if h==NAVY else h,kk)
def sitter(c,x,y,s,t,look=0,coat='#2b6cb0',arm=0):
    "mens in de kast, zittend; y = zitvlak"
    c.save(); c.translate(x,y); c.scale(s,s)
    stroke(c,[(-10,-14),(62,-20),(66,40)],NAVY,36); stroke(c,[(-10,-14),(62,-20),(66,40)],'#55707a',22)
    c.new_path(); c.move_to(-42,0); c.curve_to(-50,-90,-30,-120,0,-120); c.curve_to(30,-120,50,-90,42,0); c.close_path(); shape(c,coat,7)
    stroke(c,[(30,-90),(74,-70-30*arm),(100,-90-50*arm)],NAVY,30); stroke(c,[(30,-90),(74,-70-30*arm),(100,-90-50*arm)],coat,18); circ(c,100,-90-50*arm,13,SKIN,4)
    circ(c,0,-165,50,SKIN,7); c.new_path(); c.arc(0,-172,51,pi+.1,2*pi-.1); c.close_path(); shape(c,WOOD2,6)
    for d in(-1,1): circ(c,d*17+look*8,-160,6,NAVY)
    c.new_path(); c.arc(look*8,-146,15,.4,pi-.4); col(c,NAVY); c.set_line_width(5); c.stroke(); c.restore()
def gent(c,x,y,s,coat,wig='#ffffff',arm=0,sad=0,ph=0,run=0):
    person(c,x,y,s,coat,ph,None,run,1,arm,sad); c.save(); c.translate(x,y); c.scale(s,s)
    c.new_path(); c.arc(0,-288,62,pi,2*pi); c.close_path(); shape(c,wig,6); [circ(c,d*62,-268+q*26,17,wig,5) for d in(-1,1) for q in(0,1)]; poly(c,[(-26,-222),(26,-222),(0,-180)],CREAM,1,5); c.restore()
def lady(c,x,y,s,arm=0):
    c.save(); c.translate(x,y); c.scale(s,s); c.new_path(); c.move_to(-34,-170); c.curve_to(-60,-110,-130,-50,-140,0); c.line_to(140,0); c.curve_to(130,-50,60,-110,34,-170); c.close_path(); c.restore(); shape(c,'#2b6cb0',7)
    person(c,x,y-20*s,s,'#2b6cb0',0,None,0,1,arm); c.save(); c.translate(x,y-20*s); c.scale(s,s); c.new_path(); c.arc(0,-285,66,pi-.25,2*pi+.25); c.curve_to(40,-318,-40,-318,-66,-268); c.close_path(); shape(c,'#ffffff',6); circ(c,0,-358,40,'#ffffff',6)
    poly(c,[(-44,-335),(-50,-385),(-22,-360),(0,-400),(22,-360),(50,-385),(44,-335)],GOLD,1,6); c.restore()
def s0(c,t,T,st):
    b=st[1]; room(c,t); cam(c,1+.04*t/T); m=.5+.5*sin(t*3-1.2); hx=-195+130*m; hy=-440-70*sin(m*pi)
    c.save(); c.translate(470,1180); c.scale(1.0,1.0); turk(c,t,(hx,hy),head=.08*sin(t*3)); pieces(c,(1,2)); piece(c,hx,hy+62,.78); c.restore()
    gent(c,955,1290,1.15,'#c8843a','#ffffff',ease((t-1)/.4),1); tag(c,'CHESS ROBOT',540,265,t/.25,92,NAVY) if t<b else tag(c,'IN 1770?!',540,265,(t-b)/.25,110)
def s1(c,t,T,st):
    b=st[1]; room(c,t,'#c9a25e','#d6b373'); k=ease((t-b-.9)/.8)
    for s in(-1,1): poly(c,[(540+s*560,0),(540+s*330,0),(540+s*400,500),(540+s*560,900)],RED,1,7)
    c.save(); c.translate(600,1180); c.scale(.86,.86); turk(c,t,head=.06*sin(t*2)); pieces(c)
    if k<1:
        c.translate(0,-950*k); c.new_path(); c.move_to(-380,0); c.line_to(-370,-380); c.curve_to(-200,-420,-150,-800,0,-840); c.curve_to(150,-800,200,-420,370,-380); c.line_to(380,0); c.close_path(); shape(c,PUR,9)
        for x in(-220,-80,80,220): stroke(c,[(x,-20),(x*.8,-340)],'#46305f',8)
    c.restore()
    lady(c,170,1300,1.02,ease((t-b-1.6)/.4)); gent(c,960,1290,1.0,GRN,WOOD2,ease((t-b-.6)/.4))
    tag(c,'VIENNA, 1770',540,265,t/.3,88,NAVY)
def s2(c,t,T,st):
    b=st[1]; room(c,t); l=ease((t-.4)/.5); r=ease((t-b-.1)/.5)
    c.save(); c.translate(540,1190); c.scale(1.02,1.02); turk(c,t,L=l,R=r); pieces(c); c.restore()
    x=310+360*ease((t-b+.2)/.9); y=1085+10*sin(t*3); circ(c,x,y-50,150,'#ffe9b8',0,.22); rect(c,x-13,y-20,26,90,CREAM,6); flame(c,x,y-32,1.1,t); stroke(c,[(x+14,y+60),(x+80,1330)],NAVY,54); stroke(c,[(x+14,y+60),(x+80,1330)],GRN,38); circ(c,x+8,y+50,28,SKIN,6)
    tag(c,'LOOK INSIDE!',540,265,(t-.3)/.3,88,NAVY) if t<b else tag(c,'ONLY GEARS',540,265,(t-b-.3)/.3,92)
def s3(c,t,T,st):
    b=st[1]; c.set_source_rgba(*hexc(WALL)); c.paint(); [rect(c,k*200+20,0,90,1100,WALL2,0) for k in range(6)]
    # schuin bord
    def P(i,j): y=720+j*62; w=300+j*21; return 540-w+i*w/4,y
    poly(c,[(200,690),(880,690),(1070,1250),(10,1250)],WOOD,1,9)
    for i in range(8):
        for j in range(8): poly(c,[P(i,j),P(i+1,j),P(i+1,j+1),P(i,j+1)],'#e9c89a' if (i+j)%2 else '#8a5a3c',1,0)
    m=ease((t-.5)/1.2); hit=ease((t-b-.2)/.35); f=lambda i,j:((P(i,j)[0]+P(i+1,j)[0])/2,P(i,j)[1]+48)
    for i,j,h,kk in((1,1,'#8b959c','pawn'),(5,0,'#8b959c','rook'),(2,2,'#8b959c','pawn'),(6,2,'#8b959c','pawn'),(1,6,CREAM,'king'),(3,6,CREAM,'pawn'),(6,6,CREAM,'pawn')): x,y=f(i,j); piece(c,x,y,1.05+j*.08,h,kk)
    kx,ky=f(4,3); piece(c,kx,ky,1.4,'#8b959c','king',1.45*ease((t-b-.35)/.3))
    x0,y0=f(2,5); x1,y1=f(3,4); x=x0+(x1-x0)*m+(kx-70-x1)*hit; y=y0+(y1-y0)*m+(ky-y1)*hit-80*sin(m*pi); piece(c,x,y,1.45,CREAM,'rook')
    hx,hy=x-6,y-140; stroke(c,[(-40,420),(hx-150,hy-190),(hx-10,hy-20)],NAVY,110); stroke(c,[(-40,420),(hx-150,hy-190),(hx-10,hy-20)],GRN,90); circ(c,hx-150,hy-190,22,GOLD,6)
    circ(c,hx,hy,46,'#d9a06b',8); [stroke(c,[(hx+d*18,hy+30),(hx+d*22,hy+62)],NAVY,24) for d in(-1,1)]; [stroke(c,[(hx+d*18,hy+30),(hx+d*22,hy+62)],'#d9a06b',13) for d in(-1,1)]
    tag(c,'IT MOVES!',540,290,t/.3,92,NAVY) if t<b else tag(c,'IT WINS!',540,290,(t-b-.35)/.25,110)
def s4(c,t,T,st):
    sky(c,t=t); x0=-(t/T)*2350
    c.save(); c.translate(x0*.35,0); [rect(c,k*230,760-(k*97)%170,170,500,'#d9956b' if k%2 else '#c97b5a',0) or poly(c,[(k*230-10,760-(k*97)%170),(k*230+85,670-(k*97)%170),(k*230+180,760-(k*97)%170)],'#8c4a3d',1,0) for k in range(10)]; c.restore()
    rect(c,-20,980,W+40,H,'#6f9a4f',7); rect(c,-20,1090,W+40,150,'#c9a25e',6)
    for k in range(12): x=(k*170+x0)%1340-120; rect(c,x,1158,90,12,'#a8834a',0)
    for k,s in enumerate(('VIENNA','PARIS','LONDON','NEW YORK')):
        x=560+k*760+x0; rect(c,x-9,800,18,250,WOOD2,5); rect(c,x-165,720,330,105,CREAM,8); text(c,s,x,792,60,NAVY)
    c.save(); c.translate(560,1150+5*abs(sin(t*9))); rect(c,-190,-60,390,34,WOOD2,7); c.save(); c.translate(0,-58); c.scale(.5,.5); turk(c,t,(-150+40*sin(t*6),-440),head=.1*sin(t*5)); c.restore()
    for x in(-120,130):
        circ(c,x,0,62,WOOD,8); circ(c,x,0,42,'#c9a25e',5); [stroke(c,[(x+cos(a)*44,sin(a)*44),(x-cos(a)*44,-sin(a)*44)],WOOD2,8) for a in(t*5,t*5+pi/3,t*5+2*pi/3)]; circ(c,x,0,12,GOLD,4)
    stroke(c,[(200,-44),(300,-70)],NAVY,10); c.restore(); gent(c,890,1210,.85,GRN,WOOD2,0,0,t*8,1)
    tag(c,'WORLD TOUR',540,290,(t-.2)/.3,96,NAVY)
def s5(c,t,T,st):
    b,d=st[1],st[2]; room(c,t,'#3b4a7a','#475891'); sw=ease((t-d-.7)/.55); ch=ease((t-b-.5)/.5)
    hx=-200+520*sw; hy=-440+30*sin(sw*pi)
    c.save(); c.translate(430,1180); turk(c,t,(hx,hy) if t>d else (-200,-440),head=(.13*sin(t*13) if b+1<t<d+.6 else 0))
    if sw<=0: pieces(c,(5,)); piece(c,235-95*ch,-372-60*sin(ch*pi),.78,'#8b959c')
    else:
        for k in range(7):
            x0=-265+k*93; u=max(0,t-d-.7-(x0+200)/1000*.8); piece(c,x0+520*u,-372-620*u+1150*u*u,.78,[CREAM,'#8b959c'][k%2],['pawn','rook','king'][k%3],u*9)
    c.restore()
    x=880; person(c,x,1290,1.25,'#2f4a8a',0,'adm',0,1,0,1 if t>d else 0); hh=ease((t-b-.2)/.3)*(1-ease((t-b-1.3)/.3)); 
    if hh>0: stroke(c,[(x-50,1052),(x-50-150*hh,960-150*hh)],NAVY,44); stroke(c,[(x-50,1052),(x-50-150*hh,960-150*hh)],'#2f4a8a',29); circ(c,x-50-150*hh,960-150*hh,20,SKIN,6)
    tag(c,'VS. NAPOLEON',540,265,t/.3,88,NAVY) if t<b else tag(c,'CHEATER!',540,265,(t-b-.8)/.3,100) if t<d+.7 else tag(c,'GAME OVER',540,265,(t-d-.8)/.25,104)
def inside(c,t,x,s=1,arm=0,look=0):
    circ(c,x+110,-190,105,'#ffe9b8',0,.28); sitter(c,x,-104,s,t,look,arm=arm)
    rect(c,x+118,-150,18,50,CREAM,4); flame(c,x+127,-160,.6,t)
def s6(c,t,T,st):
    b=st[1]; room(c,t); k=ease((t-b-.05)/.5); z=1.15+.18*k; cam(c,1+.04*k,540,1185); m=.5+.5*sin(t*3.4)
    c.save(); c.translate(540,1185); c.scale(1.0,1.0); hx=-195+120*m*k; hy=-440-50*sin(m*pi)*k; turk(c,t,(hx,hy),man=1 if k else None,xr=k>0); pieces(c)
    if k>0: c.save(); c.rectangle(-87,-312,389,219); c.clip(); inside(c,t,60,.98,m); c.restore()
    c.restore()
    if t<b: [text(c,'?',x,y+18*sin(t*4+x),150,GOLD,NAVY,18) for x,y in((150,760),(930,760),(880,480))]
    tag(c,'BUT HOW?',540,275,t/.3,96,NAVY) if t<b else tag(c,'A HUMAN!',540,275,(t-b-.2)/.25,112)
def s7(c,t,T,st):
    c.set_source_rgba(*hexc('#f4c9a0')); c.paint(); [rect(c,k*170-20,0,80,1180,'#f0bd8e',0) for k in range(7)]; rect(c,0,1180,W,H,'#b5653f',0)
    b=T*.5; o=ease((t-T*.42)/.5); rect(c,250,400,520,830,RED,10); rect(c,285,440,450,570,'#22313f',8)
    c.save(); c.rectangle(289,444,442,562); c.clip(); circ(c,510,720,260,'#ffe9b8',0,.2*o+.1)
    if o>0: c.save(); c.translate(0,430*(1-o)); person(c,510,1130,1.45,'#2f9aa8',0,None,0,1,.5+.5*sin(t*6)); c.restore()
    for r in range(3):
        y=600+r*170-700*o*(1 if r<2 else 0)+(400*o if r==2 else 0); rect(c,280,y,460,14,'#8b959c',4)
        for q in range(4): rect(c,310+q*106,y-88,72,88,[GOLD,'#2f9aa8',CREAM,SUN][(q+r)%4],5); circ(c,346+q*106,y-44,16,RED,3)
    c.restore(); rect(c,300,1060,300,110,NAVY,7); rect(c,650,1050,70,34,GOLD,5); [circ(c,665+q*20,1115+w*24,7,CREAM) for q in range(3) for w in range(2)]
    g=ease((t-T*.6)/.5)
    if g>0: 
        yy=1120+100*g; stroke(c,[(450,1090),(450,yy-20)],NAVY,46); stroke(c,[(450,1090),(450,yy-20)],'#2f9aa8',30); circ(c,450,yy,24,SKIN,6); rect(c,410,yy+10,80,70,GOLD,6)
    gent(c,915,1290,1.05,'#5a3d7a',WOOD2,ease((t-T*.62)/.3)); tag(c,'SNACKS',510,330,t/.3,84,NAVY)
def s8(c,t,T,st):
    b=st[1]; c.set_source_rgba(*hexc('#2a2036')); c.paint(); circ(c,540,840,620,'#443459',0,.6)
    if t<b:
        u=ease((t-b*.5)/.6); x=195-0-385*u; c.save(); c.translate(540,1130); c.scale(1.32,1.32)
        rect(c,-330,-345,660,320,WOOD,9); rect(c,-350,-372,700,34,WOOD2,8); rect(c,-305,-315,610,265,'#2a1a18',6); 
        gx=-190+385*u; gear(c,gx-40,-240,50,t*1.5); gear(c,gx+45,-180,50,-t*1.5,'#b98a3c'); gear(c,gx-30,-120,38,t*2,CREAM)
        rect(c,-300,-66,600,14,'#8b959c',4); rect(c,x-62,-92,124,26,RED,6); sitter(c,x-12,-92,.86,t,1-2*u)
        for d,xx,on in((-1,-305,1-u),(1,305,u)):
            if on>.02: q=on*85; poly(c,[(xx,-315),(xx+d*q,-338),(xx+d*q,-30),(xx,-50)],'#a05a34',1,7)
        c.restore(); k=max(.01,pop((t-.6)/.3)); c.save(); c.translate(540,1240); c.scale(k*(1 if u<.5 else 1),k); s=1 if u<.5 else 1; poly(c,[(110,-18),(-50,-18),(-50,-46),(-120,0),(-50,46),(-50,18),(110,18)],GOLD); c.restore(); pieces_top=0
        tag(c,'SLIDING SEAT',540,300,t/.3,92)
    else:
        q=t-b; rect(c,60,700,920,60,WOOD,8); [rect(c,64+k*114.5,704,114.5,22,'#e9c89a' if k%2 else '#8a5a3c',0) for k in range(8)]
        m=ease((q-.7)/.9); xs=[175,405,635,865]; xs[1]+=115*m
        for k,x in enumerate(xs):
            h=90*sin(m*pi) if k==1 else 0; piece(c,x,700-h,1.7,[CREAM,'#8b959c'][k%2],['king','pawn','rook','pawn'][k]); rect(c,x-30,692-h,60,16,RED,4)
            g=(38*sin(m*pi) if k==1 else 0)+ (6*sin(q*16) if k==1 and .6<q<2 else 0); stroke(c,[(x,762),(x,812+g)],CREAM,5); circ(c,x,832+g,24,'#8b959c',6); circ(c,x,832+g,8,RED)
        c.save(); c.translate(430,1300); c.scale(1.75,1.75); circ(c,150,-120,110,'#ffe9b8',0,.25); sitter(c,0,0,1,t,1,arm=.3+.3*sin(q*3)); rect(c,170,-70,20,64,CREAM,4); flame(c,180,-82,.7,t); c.restore()
        tag(c,'SECRET MAGNETS',540,330,q/.3,84)
def s9(c,t,T,st):
    b=st[1]
    if t<b:
        c.set_source_rgba(*hexc('#3a2430')); c.paint(); rect(c,-20,1180,W+40,H,'#2a1a22',0); circ(c,540,900,520,SUN,0,.22)
        for x,s in((110,2.3),(330,3),(760,3.1),(960,2.4)): flame(c,x,1170,s*2.0,t+x)
        c.save(); c.translate(540,1185); turk(c,0,(-170,-400)); c.restore()
        for k in range(11): x=60+k*96; flame(c,x,1190+(k%2)*20,2.3+.9*(k%3)+.3*sin(t*7+k*2),t*1.1+k)
        for k in range(12): f=(t*.5+k*.083)%1; circ(c,100+(k*157)%880,1100-800*f,7,'#ffc93c',0,1-f)
        tag(c,'1854',540,280,t/.3,120,NAVY)
    else:
        q=t-b; c.set_source_rgba(*hexc('#cfe3e2')); c.paint(); rect(c,0,1130,W,H,WOOD,8); rect(c,170,520,740,520,NAVY,8); rect(c,205,555,670,450,'#2f9aa8',5); poly(c,[(110,1130),(970,1130),(900,1040),(180,1040)],'#8b959c',1,8)
        for r in range(2): [rect(c,235+k*78+r*-14,1056+r*36,58,22,CREAM,3) for k in range(8)]
        k=ease((q-1.1)/.6); c.save(); c.rectangle(209,559,662,442); c.clip()
        for i in range(3):
            c.save(); c.translate(0,470*(1-ease((q-1.1-i*.2)/.6))); person(c,330+i*210,1010,1.05,[RED,GOLD,'#5a3d7a'][i],0,None,0,1,.4+.4*sin(q*7+i*2)); c.restore()
        if k<1: gear(c,460,780,95,q*2); gear(c,620,780,80,-q*2.3,CREAM)
        c.restore(); piece(c,960,1260,2,CREAM,'king'); piece(c,120,1260,2,'#55707a','rook')
        tag(c,'"MECHANICAL TURK"',540,330,q/.3,78,NAVY) if t<st[2] else tag(c,'STILL HUMANS INSIDE',540,330,(t-st[2])/.3,76)
L=lambda *a:[(x,x) if isinstance(x,str) else x for x in a]
SCENES=[dict(draw=s0,lines=L('This robot beat people at chess.',('In seventeen seventy!','In 1770!')),hold=.4),
dict(draw=s1,lines=L('An inventor in Vienna wants to amaze the empress.','So he builds a wooden man who can play chess.')),
dict(draw=s2,lines=L('First, he opens the doors, one by one.','The audience sees only gears and wheels.')),
dict(draw=s3,lines=L('Then the wooden arm starts to move.','And it wins most of its games.'),hold=.4),
dict(draw=s4,lines=L('The machine tours Europe, and later America.')),
dict(draw=s5,lines=L(('In eighteen oh nine, it plays Napoleon.','In 1809, it plays Napoleon.'),'The story goes that he tried to cheat.','So the machine swept all the pieces off the board!'),hold=.3),
dict(draw=s6,lines=L('So how did it work?','There was a man inside. A real chess master!'),hold=.3),
dict(draw=s7,lines=L('It was like a vending machine, with a person inside handing out the snacks.'),hold=.2),
dict(draw=s8,lines=L('When a door opened, he slid out of sight on a moving seat.','And magnets under the pieces showed him every move.')),
dict(draw=s9,lines=L(('The machine burned in eighteen fifty-four.','The machine burned in 1854.'),'But Amazon later named an online service after it.','Because there too, real people do the work behind the screen.'),hold=.7)]
_w=lambda d:np.sin(np.linspace(0,pi,int(d*SR)))**2
def sfx(x):
    s=[q['starts'] for q in x]; th=lambda d,lo,hi,k:noise(d,lo,hi,k)*np.exp(-np.linspace(0,8,int(d*SR)))
    return [(1,s[1][1]+.9,noise(.9,400,3000,1)*_w(.9),.16),(2,.5,th(.3,80,700,2),.4),(2,s[2][1]+.2,th(.3,80,700,3),.4),(3,1.65,th(.15,200,1800,4),.5),(3,s[3][1]+.65,th(.3,100,1300,5),.55),(5,s[5][2]+.7,noise(.6,300,3000,6)*_w(.6),.25),(7,2.7,th(.25,100,900,7),.4),(8,1.6,noise(.6,100,700,8)*_w(.6),.3),(9,.1,noise(2.2,100,1500,9)*_w(2.2),.2)]+[(5,s[5][2]+1.2+k*.1,th(.12,300,2200,30+k),.35) for k in range(6)]
QUIET=[]
