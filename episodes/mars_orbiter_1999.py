# Mars Climate Orbiter, lost 23 September 1999 after a mix-up of pound-force and newtons.
from lib import *
META=dict(title='NASA Lost a Mars Spacecraft Over a Unit Mix-Up')
MARS,MARS2,SP='#c8643a','#a84d2c','#0f1730'
def space(c,t,sp=10,top='#0b1126',bot='#26305a'):
    g=cairo.LinearGradient(0,0,0,H); g.add_color_stop_rgba(0,*hexc(top)); g.add_color_stop_rgba(1,*hexc(bot)); c.set_source(g); c.paint()
    for k in range(70): circ(c,(k*197-t*sp*(1+k%3))%1100-10,(k*331)%1920,2+k%3,'#fff1cf',0,.45+.4*sin(t*2+k))
def mars(c,x,y,r,t=0,air=1):
    if air: circ(c,x,y,r*1.10,'#f0a878',0,.16); circ(c,x,y,r*1.05,'#f0a878',0,.20)
    circ(c,x,y,r,MARS); c.save(); c.new_path(); c.arc(x,y,r,0,2*pi); c.clip()
    for dx,dy,a,b in((-.45,-.25,.30,.10),(.35,-.45,.34,.09),(.1,.15,.42,.12),(-.5,.45,.3,.09),(.5,.5,.25,.08)): ell(c,x+dx*r,y+dy*r,a*r,b*r,MARS2,0)
    for dx,dy,q in((-.2,-.55,.07),(.55,.02,.09),(-.1,.55,.08),(-.65,.05,.06)): circ(c,x+dx*r,y+dy*r,q*r,'#8f3f24',max(3,r*.012))
    ell(c,x,y-r*.98,r*.42,r*.13,CREAM,0); c.restore(); c.new_path(); c.arc(x,y,r,0,2*pi); col(c,NAVY); c.set_line_width(8); c.stroke()
def earth(c,x,y,r):
    circ(c,x,y,r*1.07,'#8ecbd0',0,.25); circ(c,x,y,r,'#2b6cb0'); c.save(); c.new_path(); c.arc(x,y,r,0,2*pi); c.clip()
    for dx,dy,a,b in((-.35,-.35,.4,.28),(-.2,.35,.22,.35),(.5,-.2,.3,.42),(.55,.5,.2,.14)): ell(c,x+dx*r,y+dy*r,a*r,b*r,'#5fa56a',0)
    ell(c,x,y-.95*r,.5*r,.16*r,'#ffffff',0); c.restore(); c.new_path(); c.arc(x,y,r,0,2*pi); col(c,NAVY); c.set_line_width(7); c.stroke()
def probe(c,x,y,s,rot=0,jet=0,t=0,face=0):
    "invented cartoon spacecraft: one big wing on the right, dish on the left; face 0 calm, 1 worried"
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s)
    if jet:
        for d in(-1,1) if jet==2 else(1,): poly(c,[(d*40-20,112),(d*40+20,112),(d*40+6*sin(t*40),112+95+25*sin(t*31))],'#ffc93c',.95,0); poly(c,[(d*40-10,112),(d*40+10,112),(d*40,160)],'#ffffff',.95,0)
    rect(c,90,-14,60,28,'#8b959c',7)
    for k in range(3):
        rect(c,150+k*112,-78,108,156,'#2b4f8f',8); stroke(c,[(204+k*112,-74),(204+k*112,74)],'#7fa6d8',4); [stroke(c,[(154+k*112,q),(254+k*112,q)],'#7fa6d8',4) for q in(-26,26)]
    stroke(c,[(-60,-60),(-118,-118)],NAVY,15); c.save(); c.translate(-135,-135); c.rotate(-pi/4); ell(c,0,0,82,30,'#ffffff',8); stroke(c,[(0,-6),(0,-52)],NAVY,7); circ(c,0,-56,10,RED,4); c.restore()
    rrect(c,-95,-95,190,200,20,GOLD,9); rect(c,-95,40,190,18,'#d99a1f',0); rect(c,-55,104,110,16,'#8b959c',6)
    for d in(-1,1): circ(c,d*34,-22,20,'#ffffff',5); circ(c,d*34+5,-20+(5 if face else 0),8,NAVY)
    c.new_path(); (c.arc(0,34,18,pi+.4,2*pi-.4) if face else c.arc(0,8,20,.4,pi-.4)); col(c,NAVY); c.set_line_width(7); c.stroke(); c.restore()
def s0(c,t,T,st):
    b=st[1]; cam(c,1+.04*t/T); space(c,t,40); mars(c,760,1230,520)
    f=ease((t-.9)/1.9); x,y=250+340*f,520+330*f; h=max(0,(t-1.5)/1.0)
    if h>0:
        for k in range(8): z=k/8; circ(c,x-60-z*300+10*sin(t*20+k),y-60-z*290+10*sin(t*17+k*2),95*(1-z)*min(1,h)+10,['#ffe27a','#f28f3b',RED][min(2,int(z*3))],0,.75*(1-z)*min(1,h))
    if t<b+.8: probe(c,x,y,.85-.25*f,.25+.5*f+.06*sin(t*22)*min(1,h),0,t,1 if t>1 else 0)
    else:
        u=min(1,(t-b-.8)/.5); [circ(c,590+cos(k*.79)*300*u,850+sin(k*.79)*260*u,30*(1-u)+2,['#ffe27a','#f28f3b'][k%2]) for k in range(8)]
        for k in range(5): a=k*1.3; circ(c,590+cos(a)*130*u,850+sin(a)*110*u-40*u,60*(1-.3*u),'#8b959c',0,.6*(1-.4*u))
    tag(c,'DESTROYED' if t<b else 'BY A UNIT MIX-UP',540,300,(t-.5)/.3 if t<b else (t-b)/.3,104 if t<b else 84)
def s1(c,t,T,st):
    b=st[1]; space(c,t,14); 
    if t<b:
        mars(c,540,960,330,t); a=-2.6+t*.8; x,y=440+290*cos(a),800+330*sin(a); probe(c,x,y,.5,.2,0,t)
        k=pop((t-1.9)/.35)
        if k>0:
            c.save(); c.translate(540,960); c.scale(k,k); rrect(c,-245,-120,490,240,40,CREAM,9); circ(c,-130,-20,46,GOLD,7); [stroke(c,[(-130+62*cos(q*pi/4+t),-20+62*sin(q*pi/4+t)),(-130+80*cos(q*pi/4+t),-20+80*sin(q*pi/4+t))],GOLD,9) for q in range(8)]
            puff(c,20,0,42,'#b98a3c',1,0); [stroke(c,[(120+10*q,-40+q*30),(205-12*q+8*sin(t*5+q),-40+q*30)],'#2b6cb0',11) for q in range(3)]; c.restore()
        tag(c,'SEPTEMBER 1999',540,300,t/.3,84,'#2b6cb0')
    else:
        u=t-b; probe(c,400,620+14*sin(u*3),.85,-.05,0,t); n=int(125*ease(u/1.3))
        for k in range(int(40*ease(u/1.5))): r,q=divmod(k,8); x=190+q*100; y=1260-r*46; rrect(c,x-46,y-36,92,42,8,'#5fa56a',6); circ(c,x,y-15,11,CREAM,4)
        tag(c,f'${n} MILLION',540,300,u/.3,98,'#3f7d53')
def s2(c,t,T,st):
    b=st[1]; space(c,t,70); earth(c,110,1180,170); mars(c,940,560,90)
    c.set_dash([6,26]); c.new_path(); c.move_to(240,1060); c.curve_to(420,760,700,900,900,640); col(c,CREAM,.8); c.set_line_width(8); c.stroke(); c.set_dash([])
    j=(t%1.1)<.4; w=.10*sin(t*2*pi/1.1); probe(c,470+22*t,850-16*t,.95,-.12+w,1 if j else 0,t)
    n=1+int(t/1.1)
    if t<b: tag(c,'TINY PUSHES',540,300,(t-.5)/.3,88,'#2b6cb0')
    else:
        tag(c,'EVERY PUSH COUNTS',540,300,(t-b)/.3,80); rrect(c,330,1130,480,140,26,CREAM,8); text(c,'PUSHES:',500,1222,58,'#2b6cb0'); text(c,str(n+40),715,1228,78,RED)
def computer(c,x,y,s,scr,body='#d9d2bd'):
    c.save(); c.translate(x,y); c.scale(s,s); rrect(c,-60,120,120,60,8,'#b5ad95',7); rrect(c,-190,-170,380,300,26,body,9); rrect(c,-158,-140,316,224,16,scr,7); circ(c,150,106,8,'#5fa56a',3); rrect(c,-200,178,400,50,12,body,8); [rect(c,-180+k*40,192,28,16,'#a9a28c',0) for k in range(9)]; c.restore()
def s3(c,t,T,st):
    b,d=st[1],st[2]; c.set_source_rgba(*hexc('#2b4560')); c.paint(); [rect(c,0,k*220,W,8,'#35526f',0) for k in range(6)]; rect(c,-20,1190,W+40,H,'#8a5a3c',9)
    computer(c,280,960,.98,'#1f3b2c'); computer(c,800,960,.98,'#1c2f55') if t>0 else None
    text(c,'100',280,920,104,'#9be08a'); 
    if t>.9: text(c,'POUNDS',280,985,50,'#9be08a')
    if t>b: text(c,'100',800,920,104,'#9ccbf5'); text(c,'NEWTONS',800,985,50,'#9ccbf5')
    f=((t*.9)%1); x=280+520*f; y=720-170*sin(pi*f); c.save(); c.translate(x,y); c.rotate(.15*sin(t*6)); rect(c,-62,-42,124,84,CREAM,7); text(c,'100',0,18,50,NAVY); c.restore()
    if t>d-.05:
        u=t-d; k=pop(u/.3); c.save(); c.translate(540,930); c.scale(k+.001,k+.001); text(c,'≠' if 0 else '',0,0,90,RED); circ(c,0,0,74,RED,9); [stroke(c,[(-36,q),(36,q)],'#ffffff',15) for q in(-16,16)]; stroke(c,[(-26,40),(26,-40)],'#ffffff',13); c.restore(); tag(c,'NOBODY FIXES IT',540,300,u/.3,86)
    else: tag(c,'POUNDS' if t<b else 'NEWTONS = METRIC',540,300,(t-.6)/.3 if t<b else (t-b)/.3,92 if t<b else 80,'#3f7d53' if t<b else '#2b6cb0')
def s4(c,t,T,st):
    b,d=st[1],st[2]; sky(c,t=t); rect(c,-20,1200,W+40,H,'#8fbf73',8); e=880 if t>0 else 0
    rect(c,360,1196,470,H,'#4a3a33',0); waves(c,1330,t,SEA2,8); 
    rect(c,-20,1940,10,10,SEA2,0); poly(c,[(-20,1200),(360,1200),(345,1940),(-20,1940)],'#8a5f3f',1,8); poly(c,[(830,1200),(1100,1200),(1100,1940),(845,1940)],'#8a5f3f',1,8); rect(c,-20,1185,380,40,'#8fbf73',8); rect(c,830,1185,280,40,'#8fbf73',8)
    c.save(); c.rectangle(349,1300,492,700); c.clip(); waves(c,1330,t,SEA2,10); c.restore()
    person(c,950,1185,1.15,RED,0,None,0,1,.5+.4*sin(t*7) if t<b+.4 else .2)
    if t<b:
        k=pop((t-.9)/.3)
        if k>0: c.save(); c.translate(800,660); c.scale(k,k); rrect(c,-210,-75,420,150,40,CREAM,8); poly(c,[(90,70),(150,70),(160,125)],CREAM,1,0); text(c,'IT IS 3 WIDE!',0,20,56,NAVY); c.restore()
        jog(c,170,1185,1.25,'#2b6cb0',0,0,'#3b3f73',1,0,1,None,0); tag(c,'JUMP!',540,300,(t-.4)/.3,104,NAVY)
    else:
        u=t-b; v=t-d
        if v<0:
            jog(c,170,1185,1.25,'#2b6cb0',t*9,.35,'#3b3f73',1,.05,1,None,0); k=ease(u/.5); stroke(c,[(365,1140),(365+150*k,1140)],GOLD,18); stroke(c,[(365,1110),(365,1170)],GOLD,12); stroke(c,[(365+150*k,1110),(365+150*k,1170)],GOLD,12); tag(c,'3 FEET?',540,300,u/.3,110,'#3f7d53')
        else:
            f=min(1,v/.95); x=170+390*f; y=1185-900*f*(1-f)*.62+ (330*f**3); stroke(c,[(365,1140),(825,1140)],RED,18); [stroke(c,[(q,1110),(q,1170)],RED,12) for q in(365,825)]
            if f<1: jog(c,x,y,1.25*(1 if f<.8 else 1),'#2b6cb0',1.2,1,'#3b3f73',1,.1+.5*f,1,None,0 if f<.45 else 1)
            else:
                w=min(1,(v-.95)/.5); [ell(c,560+cos(-.5-k*.3)*190*w,1310+sin(-.5-k*.3)*330*w+220*w*w,16,22,'#8ecbd0',5) for k in range(8)]; 
                circ(c,560,1322+6*sin(t*5),50,'#f3c49b',7); [circ(c,560+q*18,1318+6*sin(t*5),6,NAVY) for q in(-1,1)]; ell(c,560,1342+6*sin(t*5),12,7,'#8a2f2f',4); c.save(); c.rectangle(349,1345,492,600); c.clip(); waves(c,1352,t,SEA2,8); c.restore()
            tag(c,'3 METERS!',540,300,v/.3,110)
def s5(c,t,T,st):
    b=st[1]; space(c,t,10); earth(c,130,1180,120); mars(c,880,620,150)
    f=.9*ease((t-.1)/(T-.9)); P=lambda u,g:(250+(620)*u,1130-(700+0)*u+110*sin(pi*u)*.9+g*190*u**2.2*1.0)
    c.set_dash([24,22]); c.new_path(); [c.line_to(*P(u/40,-.16)) for u in range(41)]; col(c,'#9be08a'); c.set_line_width(10); c.stroke(); c.set_dash([])
    n=int(40*f); 
    if n>0: stroke(c,[P(u/40,.34) for u in range(n+1)],RED,11)
    for k in range(1,9):
        if k/9<f: p=P(k/9,.34); circ(c,*p,13,GOLD,5)
    x,y=P(f,.34); probe(c,x,y,.34,-.6,1 if (t%.6)<.3 else 0,t)
    text(c,'PLAN',520,560,60,'#9be08a',NAVY,12); text(c,'REAL PATH',640,1120,60,'#ff8a7a',NAVY,12) if f>.35 else None
    tag(c,'TINY ERRORS' if t<b else 'NINE MONTHS OF THEM',540,300,t/.3 if t<b else (t-b)/.3,92 if t<b else 76,'#2b6cb0' if t<b else RED)
def s6(c,t,T,st):
    b=st[1]; c.set_source_rgba(*hexc('#33485f')); c.paint(); rrect(c,130,420,820,420,24,'#16233c',10); mars(c,760,640,90,0,0)
    c.set_dash([18,16]); stroke(c,[(190,780),(430,650),(740,530)],'#9be08a',8); c.set_dash([]); stroke(c,[(190,780),(430,670),(560+6*sin(t*3),620+10*sin(t*3))],RED,9); text(c,'?',560,590-8*abs(sin(t*5)),90,GOLD,NAVY,12)
    rect(c,-20,1210,W+40,H,'#5a4636',9)
    for k,(x,h,hr) in enumerate(((230,'#4a9a7a','#4a2f22'),(480,'#d97b3a','#2b1d18'))):
        person(c,x,1290,1.35,h,0,None,0,1,.5+.25*sin(t*5+k) if t<b else .1,1); y=1290-275*1.35; stroke(c,[(x-56,y-34),(x,y-66),(x+56,y-34)],hr,26)
    rect(c,700,1040,260,30,WOOD,7); rect(c,740,1070,24,140,WOOD2,6); rect(c,896,1070,24,140,WOOD2,6); rect(c,750,1000,160,40,'#8b959c',7); rect(c,750,960,160,40,'#aeb6ba',7)
    if t>b:
        u=t-b; f=ease(u/1.0); x=520+310*f; y=880+80*f-170*sin(pi*f); c.save(); c.translate(x,y-8); c.rotate(.8*(1-f)); rect(c,-70,-42,140,84,CREAM,7); text(c,'FORM',0,16,42,NAVY) ; c.restore()
        if u>1.0: k=pop((u-1.0)/.25); c.save(); c.translate(830,950); c.rotate(-.2); c.scale(k,k); rrect(c,-120,-42,240,84,12,'#ffffff',7); text(c,'NOT SENT',0,17,46,RED); c.restore()
        tag(c,'NEVER FILED',540,300,u/.3,92)
    else: tag(c,'SOMETHING IS OFF...',540,300,(t-.3)/.3,80,'#2b6cb0')
def s7(c,t,T,st):
    b=st[1]; space(c,t,18); R=1500; cy=1120+R
    circ(c,540,cy,R+250,'#f0a878',0,.16); circ(c,540,cy,R+150,'#f0a878',0,.22); circ(c,540,cy,R,MARS,9); [ell(c,x,y,a,b_,MARS2,0) for x,y,a,b_ in((200,1260,160,26),(760,1230,200,24),(480,1560,260,40),(900,1660,160,30))]; [ell(c,x,y,46,16,'#8f3f24',6) for x,y in((430,1215),(930,1350),(110,1420))]
    m=lambda km:1120-km*2.55
    c.set_dash([24,20]); stroke(c,[(60,m(226)),(1020,m(226))],'#9be08a',9); c.set_dash([]); text(c,'226 km',190,m(226)-26,66,'#9be08a',NAVY,12)
    k=ease((t-b)/.9)
    h=226-169*k; x=560+150*k
    if t>b:
        c.set_dash([24,20]); stroke(c,[(60,m(57)),(60+960*k,m(57))],'#ff8a7a',9); c.set_dash([]); text(c,'57 km',180,m(57)-26,72,'#ff8a7a',NAVY,12)
        for q in range(7): z=q/7; circ(c,x-90-z*240+8*sin(t*22+q),m(h)-20-z*70*(1-k*.6),62*(1-z)*k+4,['#ffe27a','#f28f3b',RED][min(2,int(z*3))],0,.8*(1-z)*k)
    probe(c,x,m(h)-30,.52,.08+.05*sin(t*25)*k,0,t,1 if t>b else 0)
    tag(c,'THE PLAN' if t<b else 'FAR TOO LOW!',540,300,t/.3 if t<b else (t-b)/.3,98,'#3f7d53' if t<b else RED)
def s8(c,t,T,st):
    b=st[1]; space(c,t,8); f=min(1,t/max(.1,b-.2)); x=90+500*f
    if t<b: 
        probe(c,x,640,.42,.05,0,t,1); [stroke(c,[(x-70-38*q+20*cos(a),590+38*q*.9+20*sin(a)) for a in(2.0,2.4,2.8)],CREAM,7,.8 if (t*3+q)%3>1 else .25) for q in range(1,4)] if f<.8 else None
    mars(c,700,720,330)
    rect(c,-20,1130,W+40,H,'#3a4c5c',9); c.save(); c.translate(260,1110); stroke(c,[(-70,90),(0,-40),(70,90)],NAVY,22); stroke(c,[(-70,90),(0,-40),(70,90)],'#aeb6ba',11); c.rotate(.5+.12*sin(t*1.5)); ell(c,0,-90,170,60,'#ffffff',9); ell(c,0,-106,140,38,'#dfe8ec',5); stroke(c,[(0,-100),(0,-190)],NAVY,9); circ(c,0,-195,14,RED,5); c.restore()
    rrect(c,560,1160,440,140,20,'#16233c',8); live=1-ease((t-b+.5)/.4); stroke(c,[(585+q*10,1230+live*42*sin(q*1.1+t*14)*sin(q*.37)) for q in range(40)],'#9be08a' if live>.3 else '#ff8a7a',7)
    tag(c,'23 SEPTEMBER 1999' if t<b else 'SILENCE',540,290,t/.3 if t<b else (t-b)/.3,76 if t<b else 110,'#2b6cb0')
def s9(c,t,T,st):
    b,d=st[1],st[2]; space(c,t,10,'#14204a','#4a4f86'); mars(c,540,900,300)
    a=-1.9+t*.75; x,y=540+400*cos(a),880+190*sin(a); back=sin(a)<0 and False
    c.save(); c.translate(x,y); c.scale(.5,.5); [rect(c,d_*190-90,-50,180,100,'#2b4f8f',7) for d_ in(-1,1)]; rrect(c,-85,-95,170,190,20,'#c9d0d4',9); ell(c,0,-130,95,34,'#ffffff',8); [circ(c,d_*30,-10,18,'#ffffff',5) for d_ in(-1,1)]; [circ(c,d_*30+4,-8,7,NAVY) for d_ in(-1,1)]; c.new_path(); c.arc(0,20,22,.3,pi-.3); col(c,NAVY); c.set_line_width(8); c.stroke(); c.restore()
    poly(c,[(x-10,y+50),(x+10,y+50),(540+40,900),(540-40,900)],'#9be08a',.28,0)
    if t<d:
        for k in range(3):
            on=t>b+.1+k*.28; X=300+k*240; 
            if t>b: circ(c,X,1270,48,('#3f7d53' if k==2 else RED) if on else '#55607a',7)
            if t>b and on:
                if k<2: [stroke(c,[(X-20,1270-q*20),(X+20,1270+q*20)],'#ffffff',11) for q in(-1,1)]
                else: stroke(c,[(X-22,1270),(X-5,1290),(X+25,1248)],'#ffffff',12)
        tag(c,'2006' if t<b else 'THIRD TRY!',540,300,t/.3 if t<b else (t-b)/.3,120 if t<b else 100,'#2b6cb0' if t<b else '#3f7d53')
    else:
        u=t-d; c.save(); c.translate(540,1230); c.rotate(-.05); k=pop(u/.35); c.scale(k+.001,k+.001); rect(c,-400,-65,800,130,GOLD,9); [stroke(c,[(-380+q*40,-62),(-380+q*40,-62+(50 if q%5==0 else 28))],NAVY,6) for q in range(20)]; text(c,'METERS. ONLY METERS.',0,45,52,NAVY); c.restore()
        tag(c,'CHECK THE UNITS!',540,300,u/.3,86)
L=lambda *a:[(x,x) if isinstance(x,str) else x for x in a]
SCENES=[dict(draw=s0,lines=L('This spacecraft was destroyed at Mars.','Because two teams mixed up their units.'),hold=.35),
dict(draw=s1,lines=L(('Nineteen ninety-nine. NASA is sending the first weather satellite to Mars.','1999. NASA is sending the first weather satellite to Mars.'),('It costs a hundred and twenty-five million dollars.','It costs 125 million dollars.'))),
dict(draw=s2,lines=L('On the way, it fires little thrusters to stay steady.','Computers on Earth add up every push.')),
dict(draw=s3,lines=L('One program reports the push in pounds.','The other program expects newtons, the metric unit.','Nobody fixes it.'),hold=.2),
dict(draw=s4,lines=L('Imagine a friend shouts: the gap is three wide!','You think: three feet.','He meant meters.'),hold=.9),
dict(draw=s5,lines=L('Every error was tiny.','But for nine months, they kept adding up.')),
dict(draw=s6,lines=L('The navigators saw that something was off.','But they never filed the official report.'),hold=.4),
dict(draw=s7,lines=L(('The plan was to pass two hundred and twenty-six kilometers above Mars.','The plan was to pass 226 kilometers above Mars.'),('In reality, it was about fifty-seven.','In reality, it was about 57.')),hold=.4),
dict(draw=s8,lines=L('The spacecraft flew behind Mars,','and was never heard from again.'),hold=.4),
dict(draw=s9,lines=L(('In two thousand six, the same science team finally got a weather instrument to Mars.','In 2006, the same science team finally got a weather instrument to Mars.'),'On their third try.','Hopefully, somebody checked the units.'),hold=.6)]
_w=lambda d:np.sin(np.linspace(0,pi,int(d*SR)))**2
def sfx(x):
    s=[q['starts'] for q in x]; th=lambda d,lo,hi,k:noise(d,lo,hi,k)*np.exp(-np.linspace(0,7,int(d*SR)))
    beep=lambda f,d:np.sin(2*pi*f*np.arange(int(d*SR))/SR)*_w(d)
    return [(0,s[0][1]+.7,th(1.0,40,700,1),.6),(7,s[7][1]+.1,noise(1.6,150,1500,2)*_w(1.6),.16),(4,s[4][2]+.95,noise(.7,500,4500,3)*np.exp(-np.linspace(0,6,int(.7*SR))),.3)]+[(2,.05+k*1.1,noise(.35,900,4500,4+k)*_w(.35),.07) for k in range(4)]+[(8,.1+k*.45,beep(880,.14),.09) for k in range(3)]
QUIET=[]
