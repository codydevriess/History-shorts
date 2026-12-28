# Example episode. Each scene: draw(c,t,T,st): c=cairo context, t=seconds, T=scene length, st=start time of each spoken line.
from lib import *
META=dict(title='This Warship Sank After 20 Minutes 🚢')
def s0(c,t,T,st):  # haak
    sink=ease((t-st[1]-.5)/1.8); cam(c,1.02+.03*t/T); sky(c,t=t); city(c,1010); waves(c,1000,t,SEA2,ph=1)
    c.save(); c.translate(470+20*t,1050+520*sink); c.rotate(.02*sin(t*2)-.30*sink); side(c,t); c.restore()
    waves(c,1060,t,SEA,16,.93); waves(c,1190,t*.8,DEEP,18,1,2,300)
    tag(c,'20 MINUTES',540,360,(t-st[1]-.7)/.3,92)
def s1(c,t,T,st):  # koning
    sky(c,'#e9a15b','#f9e2b5',False,t); city(c,1000); rect(c,0,1000,W,H,'#6d5a4b',0)
    for k in range(9): c.move_to(k*150-100,H); c.line_to(300+k*60,1000); col(c,'#5b4a3d'); c.set_line_width(6); c.stroke()
    k=pop((t-st[1]+.0)/.45); person(c,320,1240+30*(1-k),1.75,'#7a2e4d',0,'crown',0,1,ease((t-st[1]-.5)/.4))
    kk=ease((t-st[1]-1.1)/.5)
    if kk>0:
        c.save(); c.translate(735,640); c.scale(kk,kk); circ(c,0,0,255,CREAM,8); circ(c,-190,270,34,CREAM,7); circ(c,-255,345,18,CREAM,6)
        c.translate(-8,145); c.scale(.46,.46); side(c,t); c.restore()
    tag(c,'SWEDEN, 1628',540,300,t/.3,76,NAVY)
def s2(c,t,T,st):  # gewicht bovenin
    sky(c,t=t); waves(c,960,t,SEA2,ph=1); b=st[1]
    c.save(); c.translate(540,1000); c.scale(1.12,1.12); cross(c,t,heel=.05*sin(t*1.8)*(1 if t<b else 1.8)); c.restore()
    waves(c,1000,t,SEA,12,.5); waves(c,1210,t,DEEP,14,1,1)
    n=int(64*ease((t-.4)/1.3)); 
    if t<b: tag(c,f'{n} CANNONS',540,300,t/.3,84,NAVY)
    k=(t-b-.3)/.3
    tag(c,'TOO HEAVY',540,300,k,92)
    if k>0:
        for x in(200,880):
            c.save(); c.translate(x,690+16*sin(t*7)); poly(c,[(-26,-120),(26,-120),(26,0),(62,0),(0,75),(-62,0),(-26,0)],RED); c.restore()
def s3(c,t,T,st):  # kast op skateboard
    c.set_source_rgba(*hexc('#f4c9a0')); c.paint(); rect(c,0,1180,W,H,'#b5653f',0)
    for k in range(7): rect(c,k*170-20,0,80,1180,'#f0bd8e',0)
    b=st[1]; f=ease((t-b-.75)/.55)**1.6; wob=.035*sin(t*6)*(1-f)
    slide=170*f
    c.save(); c.translate(470-slide,1150); rect(c,-190,-46,380,24,'#2f9aa8'); [circ(c,x,0,27,NAVY) for x in(-125,125)]; [circ(c,x,0,10,CREAM) for x in(-125,125)]
    c.restore()
    c.save(); c.translate(600-150*f,1104+44*f); c.rotate(wob+1.50*f); c.translate(-270+0,0)
    rect(c,0,-640,270,640,WOOD,9); 
    for r in range(3):
        rect(c,24,-616+r*200,222,178,'#5a2f1c',5)
        for q in range(3): circ(c,62+q*74,-616+r*200+138,33 if r==0 else 25,[CREAM,GOLD,'#8ecbd0'][(q+r)%3],5)
    c.restore()
    hx=-520+ 610*ease((t-b-.15)/.55)-500*ease((t-b-1.3)/.4)
    c.save(); c.translate(hx,640); rect(c,-400,-55,420,110,'#2b6cb0',8)
    c.new_path(); c.move_to(20,-48); c.line_to(120,-48); c.curve_to(150,-48,150,-22,125,-20); c.line_to(225,-20); c.curve_to(250,-18,250,14,225,16); c.line_to(120,20); c.curve_to(130,60,90,62,20,50); c.close_path(); col(c,'#f3c49b'); c.fill_preserve(); col(c,NAVY); c.set_line_width(7); c.stroke(); c.restore()
    if f>.95:
        k=min(1,(t-b-1.3)/.35)
        for q in range(8): a=q*pi/4+.3; circ(c,740+cos(a)*150*k,1110+sin(a)*90*k,22*(1-k)+1,CREAM)
        tag(c,'BAM!',780,560,k,120)
def s4(c,t,T,st):  # test
    g=ease((t-st[1])/1); stop=ease((t-st[2]-2.0)/.5); ph=(t-st[1])*3.1
    r=sin(ph)*g*(1-stop); heel=.0+ .23*sin(ph-.5)*g*min(1,.45+(t-st[1])*.16)*(1-stop)
    sky(c,t=t); city(c,960); waves(c,960,t,SEA2,ph=1)
    c.save(); c.translate(540,1010); c.scale(1.12,1.12); cross(c,t,run=r,heel=heel); c.restore()
    waves(c,1010,t,SEA,12+16*g*(1-stop),.5); waves(c,1215,t,DEEP,16,1,1)
    rect(c,0,1010,235,900,'#6d5a4b',7); person(c,118,1010,1.05,'#3b3f73',0,'adm',0,1,ease((t-st[2]-1.6)/.25),1 if t>st[2] else 0)
    tag(c,'THE TEST',540,290,t/.3,84,NAVY) if t<st[1]+.2 else tag(c,'30 MEN',540,290,(t-st[1]-.2)/.3,84,NAVY) if t<st[2]+1.7 else tag(c,'STOP!',540,290,(t-st[2]-1.7)/.25,110)
def s5(c,t,T,st):  # vertrek
    x=t/T; sky(c,t=t*3)
    c.save(); c.translate(-520*x,0); city(c,1000); c.restore(); waves(c,1000,t,SEA2,ph=1)
    c.save(); c.translate(400+190*x,1060+6*sin(t*2)); c.rotate(.025*sin(t*1.7)); side(c,t); c.restore(); waves(c,1070,t*1.6,SEA,16,.93); waves(c,1200,t*2,DEEP,18,1,2,300)
    tag(c,f'{int(1300*ease((t-st[1])/ (T-st[1]-.5)))} METERS',540,280,(t-st[1]+.1)/.3,88,NAVY)
def s6(c,t,T,st):  # windvlaag en water
    a=ease((t-.5)/1.0); heel=.17*a+.30*ease((t-st[1])/1.4)+.02*sin(t*4); w=ease((t-st[1]-.8)/2.6)
    sky(c,'#5c7f8c','#c9c3a8',False,t*6); waves(c,960,t,SEA2,18,ph=1)
    c.save(); c.translate(520,1000+95*w); c.scale(1.12,1.12); cross(c,t,heel=heel,water=w*.75); c.restore()
    waves(c,1000,t,SEA,16,.55); waves(c,1230,t,DEEP,18,1,1)
    for k in range(7):
        x=((t*1500+k*370)%1900)-500; y=300+k*88; c.move_to(x,y); c.curve_to(x+120,y-30,x+220,y+30,x+360,y); col(c,CREAM,.75*min(1,t/.4)); c.set_line_width(11); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    tag(c,'GUST OF WIND',540,270,(t-.2)/.3,84,NAVY) if t<st[1] else tag(c,'WATER GETS IN',540,270,(t-st[1]-.6)/.3,92)
def under(c,t):
    g=cairo.LinearGradient(0,0,0,H); g.add_color_stop_rgba(0,*hexc(SEA)); g.add_color_stop_rgba(1,*hexc('#0a2a38')); c.set_source(g); c.paint()
    for k in range(4): poly(c,[(120+k*260,0),(230+k*260,0),(60+k*300,1300),(-120+k*300,1300)],'#ffffff',.05,0)
    c.move_to(0,H); [c.line_to(x,1230+22*sin(x/130)+10*sin(x/47)) for x in range(0,W+30,30)]; c.line_to(W+30,H); c.close_path(); col(c,'#3d4a45'); c.fill()
def s7(c,t,T,st):  # stil moment
    under(c,t); y=ease(t/2.6)
    c.save(); c.translate(540,420+760*y); c.scale(.8,.8); c.rotate(-.13+.06*y); side(c,t*.3); c.restore()
    c.move_to(0,H); [c.line_to(x,1262+22*sin(x/110)) for x in range(0,W+30,30)]; c.line_to(W+30,H); c.close_path(); col(c,'#2f3a37'); c.fill()
    for k in range(9): circ(c,250+k*70+12*sin(t*3+k),1000-((t*130+k*117)%900),6+k%3*4,'#bfe6ea',0,.5)
def s8(c,t,T,st):  # berging
    b=st[1]; up=ease((t-1.0)/2.2); under(c,t); 
    sy=560-0*up; c.save(); c.rectangle(0,0,W,sy); c.clip(); sky(c,t=t); c.restore()
    c.save(); c.translate(540,1190-590*up); c.scale(.8,.8); side(c,t,False,True)
    for x in(-300,-100,100,300): c.move_to(x,95); c.line_to(x,110)
    c.restore()
    for x in(150,930):
        c.move_to(x,sy); c.line_to(x+(60 if x<500 else -60),1190-590*up+60); col(c,NAVY); c.set_line_width(10); c.stroke()
    c.move_to(210,1190-590*up+60); c.curve_to(400,1190-590*up+130,680,1190-590*up+130,870,1190-590*up+60); c.stroke()
    waves(c,sy+20,t,SEA,10,.55)
    for x in(150,930): rect(c,x-130,sy-60,260,85,GOLD); rect(c,x-30,sy-150,60,90,RED)
    tag(c,'1961',540,250,(t-.3)/.3,120,NAVY) if t<b else tag(c,'333 YEARS LATER',540,250,(t-b)/.3,84)
def s9(c,t,T,st):  # museum
    c.set_source_rgba(*hexc('#22313f')); c.paint(); rect(c,0,1130,W,H,'#3a4c5c',0)
    for x in(250,540,830): poly(c,[(x-30,0),(x+30,0),(x+230,1130),(x-230,1130)],'#ffe9b8',.10,0)
    c.save(); c.translate(540,1030); c.scale(1.02,1.02); side(c,t,False,True); c.restore(); rect(c,230,1120,620,34,GOLD)
    for k in range(8):
        x=-120+k*165+ (40*t if k%2 else -26*t); person(c,x%1240-60,1290+(k%2)*40,.8,[RED,'#2f9aa8',GOLD,'#7a2e4d'][k%4],t*6+k,None,.45)
    tag(c,'VASA MUSEUM',540,250,t/.3,84,NAVY) if t<st[-1] else tag(c,'STILL FAMOUS!',540,250,(t-st[-1])/.3,84)
L=lambda *a:[(x,x) if isinstance(x,str) else x for x in a]
SCENES=[dict(draw=s0,lines=L('This was one of the most powerful warships in the world.','It sank after about twenty minutes.'),hold=.3),
dict(draw=s1,lines=L(('Sweden, sixteen twenty-eight.','Sweden, 1628.'),('The king wants to impress everyone with a gigantic warship: the Vahsa.','The king wants to impress everyone with a gigantic warship: the Vasa.'))),
dict(draw=s2,lines=L(('It gets sixty-four cannons.','It gets 64 cannons.'),'But that puts way too much weight up high.')),
dict(draw=s3,lines=L('Think of a packed cabinet on a skateboard.','One little push, and over it goes.'),hold=.45),
dict(draw=s4,lines=L('And they even tested it.','Thirty men ran back and forth across the deck.','The ship rocked so badly that they had to stop the test.'),hold=.2),
dict(draw=s5,lines=L(('The Vahsa set sail anyway.','The Vasa set sail anyway.'),('After thirteen hundred meters, it all went wrong.','After 1300 meters, it all went wrong.'))),
dict(draw=s6,lines=L('A gust of wind pushed the ship over.','Water poured in through the open hatches for the cannons.')),
dict(draw=s7,lines=L('The ship sank, and about thirty people died.'),hold=.5),
dict(draw=s8,lines=L(('Only in nineteen sixty-one was the Vahsa lifted out of the water.','Only in 1961 was the Vasa lifted out of the water.'),('Three hundred and thirty-three years later!','333 years later!'))),
dict(draw=s9,lines=L('Today, the ship stands in a museum in Stockholm.','A failure as a warship, but world famous as a museum piece.'),hold=.6)]

_w=lambda d:np.sin(np.linspace(0,pi,int(d*SR)))**2
def sfx(x):  # (scene index, seconds into the scene, samples, volume)
    s=[q['starts'] for q in x]
    return [(0,s[0][1]+.5,noise(1.6,200,1800,1)*_w(1.6),.18),(3,s[3][1]+1.25,noise(.4,40,900,2)*np.exp(-np.linspace(0,8,int(.4*SR))),.7),(6,.1,noise(2.6,300,1400,3)*_w(2.6),.22),(6,s[6][1]+.4,noise(3,150,1200,4)*_w(3),.16),(8,1,noise(2.2,300,2500,5)*_w(2.2),.1)]
QUIET=[7]  # scenes without music (deaths, serious moments)
