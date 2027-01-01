# The 1904 Olympic marathon, St. Louis, 30 August 1904: heat, dust, one water stop, a car ride and rat poison.
from lib import *
META=dict(title='The Weirdest Olympic Race Ever')
DUST,DIRT,DIRT2,FIELD,FIELD2='#e6c38f','#c99a63','#a97b4a','#b9b45f','#8f9a4c'
SH=[RED,'#2b6cb0','#ffffff',GOLD,'#4a9a7a','#8a5a9a']
def land(c,t,y=1010,top='#9fd0cf',off=0,trees=1):
    sky(c,top,'#fbe3b4',True,t); c.new_path(); c.move_to(0,H)
    [c.line_to(x,y-90-50*sin((x+off*.3)/170)-25*sin((x+off*.3)/67)) for x in range(0,W+30,30)]; c.line_to(W+30,H); c.close_path(); shape(c,FIELD2,7)
    if trees:
        for k in range(5): x=(k*290-off*.6)%1450-180; rect(c,x-11,y-110,22,120,WOOD2,5); puff(c,x,y-160,66,NAVY); puff(c,x,y-160,58,'#5f9a52')
    rect(c,-20,y,W+40,H,DIRT,8)
    for k in range(18): ell(c,((k*173-off)%1200)-60,y+50+(k*97)%420,26,8,DIRT2,0)
def crowd(c,y,t,n=9,s=.72,cheer=1):
    for k in range(n): person(c,60+k*(960/(n-1)),y-14*abs(sin(t*7+k*1.9))*cheer,s,['#7a2e4d','#3f5548','#3b3f55','#b98a3c','#55707a'][k%5],0,['cap',None][k%2],0,1,(.5+.5*sin(t*8+k))*cheer)
def finish_gate(c,x,y,h=640,w=0):
    rect(c,x-14,y-h,28,h,WOOD,7); 
def flags(c,y,t):
    stroke(c,[(k*40-20,y+34*sin((k*40)/1080*pi)) for k in range(29)],NAVY,6)
    for k in range(12): x=40+k*91; yy=y+34*sin(x/1080*pi); poly(c,[(x-30,yy),(x+30,yy),(x+5*sin(t*6+k),yy+62)],[RED,CREAM,'#2b6cb0'][k%3],1,5)
def hicks(c,x,y,s,t,helpers=1):
    "exhausted winner held up by two helpers"
    for d in(-1,1):
        if helpers: jog(c,x+d*118*s,y,s,'#55707a' if d<0 else '#7a5a3a',t*7+d,.45,NAVY,1,.05,1,'flat')
    jog(c,x,y+6,s*1.02,'#ffffff',t*5,.35,'#ffffff',0,.22+.05*sin(t*5),1,None,1)
    if helpers:
        for d in(-1,1): stroke(c,[(x+d*118*s,y-205*s),(x+d*60*s,y-165*s),(x+d*22*s,y-172*s)],NAVY,33*s); stroke(c,[(x+d*118*s,y-205*s),(x+d*60*s,y-165*s),(x+d*22*s,y-172*s)],'#55707a' if d<0 else '#7a5a3a',20*s)
def s0(c,t,T,st):
    b=st[1]; sky(c,t=t); flags(c,430,t); rect(c,-20,800,W+40,H,'#c98b5a',7); crowd(c,900,t,9,.7); rect(c,-20,900,W+40,90,CREAM,8); rect(c,-20,985,W+40,H,DIRT,8)
    if t<b: hicks(c,330+190*t/b,1290,1.45,t); tag(c,'THE WINNER?!',540,300,(t-.3)/.3,96)
    else:
        u=t-b; x=-350+1150*ease(u/1.9); [puff(c,x-330-k*110,1290-20*k,60+k*12,DUST,.75) for k in range(4)]
        jog(c,x-62,1290-65,1.25,RED,0,0,'#ffffff',0,0,1,None,2,wave=1); old_car(c,x,1310+4*sin(t*20),1.45,'#3f7d53',t,1.5); tag(c,'BY CAR!',540,300,(u-.3)/.3,112)
def s1(c,t,T,st):
    b=st[1]
    land(c,t,960,trees=1); rect(c,-20,900,W+40,60,CREAM,8); [rect(c,x,600,24,330,WOOD,7) for x in(300,760)]; rect(c,270,560,544,130,CREAM,9); text(c,'ST. LOUIS',542,655,86,RED)
    go=max(0,t-b); 
    for r in range(3):
        for k in range(4): jog(c,(70+k*190+r*60)+go*210*(1+.12*((k*3+r)%4)),1120+r*105,.85,SH[(k+r*2)%6],t*13+k*1.7+r,1 if t>b else .12,'#ffffff',0,.1,1,'flat' if (k+r)%4==1 else None,0,hair=['#4a2f22','#2b1d18','#b5793f'][(k+r)%3])
    if t<b: tag(c,'1904 OLYMPICS',540,300,t/.3,92,NAVY)
    else:
        u=t-b; k=ease((u-.9)/.9); rrect(c,160,400,76,430,38,CREAM,9); circ(c,198,850,66,RED,9); rect(c,180,790-330*k,36,340*k+40,RED,0); tag(c,'32 RUNNERS' if u<1.3 else '32°C / 90°F',540,300,u/.3 if u<1.3 else (u-1.3)/.3,96,NAVY if u<1.3 else RED)
def s2(c,t,T,st):
    b=st[1]
    if t<b:
        c.set_source_rgba(*hexc(FIELD)); c.paint(); [ell(c,(k*197)%1080,(k*331)%1920,40,18,FIELD2,0) for k in range(34)]
        P=[(540+330*sin(q/30*pi*3.2),1290-q/30*860) for q in range(31)]; stroke(c,P,NAVY,92); stroke(c,P,DUST,74)
        for k in range(6): z=((t*.16+k*.13)%1)*30; i=min(29,int(z)); x=P[i][0]+(P[i+1][0]-P[i][0])*(z-i); y=P[i][1]+(P[i+1][1]-P[i][1])*(z-i); circ(c,x,y-10*abs(sin(t*12+k)),24,SH[k],6)
        k=pop((t-.8)/.35); x,y=P[15]; c.save(); c.translate(x,y-60); c.scale(k+.001,k+.001); rect(c,-75,-40,150,100,'#aeb6ba',8); ell(c,0,-40,75,22,SEA2,7); [rect(c,d*66-9,-190,18,150,WOOD,6) for d in(-1,1)]; poly(c,[(-110,-180),(110,-180),(0,-270)],RED,1,8); c.restore()
        tag(c,'1 WATER STOP',540,290,(t-.8)/.3,92)
    else:
        u=t-b; sky(c,'#f2b66a','#fbe3b4',True,t); rect(c,-20,960,W+40,H,DUST,8); off=u*230; [ell(c,(k*211-off)%1300-100,1020+(k*83)%260,70,12,'#d3a86c',0) for k in range(12)]
        for k in range(2): x=(k*700+250-off*.5)%1400-150; stroke(c,[(x,965),(x,720)],NAVY,72); stroke(c,[(x,965),(x,720)],'#5f9a52',56); stroke(c,[(x,870),(x+80,860),(x+80,780)],NAVY,54); stroke(c,[(x,870),(x+80,860),(x+80,780)],'#5f9a52',38)
        rect(c,-20,1130,W+40,140,ROAD_,8); [stroke(c,[((k*200-off*1.6)%1400-150,1200),((k*200-off*1.6)%1400-60,1200)],'#ffffff',9) for k in range(7)]
        x=1180-250*u; rect(c,x-60,870,120,260,RED,9); rrect(c,x-40,900,80,70,12,CREAM,6); stroke(c,[(x+60,930),(x+100,960),(x+92,1060),(x+62,1040)],NAVY,12); rect(c,x-90,700,180,90,CREAM,8); text(c,'GAS',x,768,64,RED); rect(c,x-8,790,16,80,NAVY,0)
        car_side(c,330,1235+3*sin(t*14),1.0,'#2b6cb0',t,1,1,1); tag(c,'ONLY ONE!',540,290,(u-.5)/.3,96,NAVY)
ROAD_='#59626b'
def s3(c,t,T,st):
    b=st[1]
    if t<b:
        land(c,t,960,'#d9c9a0',t*260); old_car(c,800,1180+4*sin(t*18),1.1,'#7a2e4d',t,1.5); person(c,742,1040,.62,'#3b3f55',0,'cap')
        for k in range(3): jog(c,150+k*165,1290-k*30,1.05,SH[k],t*12+k*2,1,'#ffffff',0,.14,1,None,1)
        for k in range(10): f=(t*.55+k*.1)%1; puff(c,640-740*f,1130-90*f+(k%3)*50,50+110*f,DUST if k%2 else '#d8b27a',.9*(1-f*.55))
        tag(c,'DUST EVERYWHERE',540,290,(t-.3)/.3,82,NAVY)
    else:
        u=t-b; land(c,t,960,off=u*330)
        for k in range(12): x=(k*120-u*330)%1440-180; stroke(c,[(x,975),(x+8*sin(t*3+k),800)],'#5f7d35',14); [stroke(c,[(x,900-q*45),(x+d*46,870-q*45)],'#7f9a45',11) for q in(0,1) for d in(-1,1)]
        jog(c,690+20*sin(t*2),1270,1.35,GOLD,t*19,1.15,'#ffffff',0,.22,1,None,1,skin='#8a5a3c',hair='#1f1512')
        x,y=300+35*sin(t*2.6),1275-26*abs(sin(t*10)); c.save(); c.translate(x,y); c.rotate(.09*sin(t*20)); D='#a9744a'
        for q,ph in((-95,0),(-70,2.6),(75,1.2),(100,3.8)): z=42*sin(t*20+ph); stroke(c,[(q,-70),(q+z,-4)],NAVY,32); stroke(c,[(q,-70),(q+z,-4)],D,20)
        stroke(c,[(-115,-120),(-180,-170+18*sin(t*22))],NAVY,30); stroke(c,[(-115,-120),(-180,-170+18*sin(t*22))],D,18); rrect(c,-130,-145,260,90,42,D,8); circ(c,135,-165,56,D,8); rrect(c,150,-178,92,48,20,D,7); circ(c,238,-166,13,NAVY); poly(c,[(96,-205),(70,-262),(128,-218)],'#6b3f22',1,7); circ(c,150,-182,8,NAVY); poly(c,[(165,-132),(225,-132),(195,-100+8*sin(t*18))],'#8a2f2f',1,5); c.restore()
        tag(c,'WRONG WAY!',540,290,(u-.3)/.3,100)
def s4(c,t,T,st):
    b,d=st[1],st[2]
    if t<b:
        land(c,t,960,off=t*260); jog(c,520,1290,1.65,'#f4ead2',t*13,1,'#55483c',1,.1,1,'flat',0,skin='#d79a6b',hair='#2b1d18',shoe='#6b3720')
        k=pop((t-.5)/.35); c.save(); c.translate(250,700); c.scale(k+.001,k+.001); c.rotate(.06*sin(t*5)); rect(c,-130,-85,260,170,CREAM,9); stroke(c,[(-126,-80),(0,20),(126,-80)],NAVY,8); circ(c,0,22,28,RED,6); c.restore()
        tag(c,'FÉLIX CARVAJAL',540,290,(t-.3)/.3,86,NAVY)
    elif t<d:
        u=t-b; land(c,t,960,trees=0); rect(c,680,620,80,420,WOOD2,9); puff(c,720,560,250,NAVY); puff(c,720,560,238,'#5f9a52'); [circ(c,530+(k*97)%390,440+(k*71)%270,24,RED if k%3 else '#8a8a3a',6) for k in range(11)]
        k=ease((u-1.55)/.5)
        if k<.05:
            jog(c,420,1290,1.45,'#f4ead2',0,.0,'#55483c',1,0,1,'flat',0 if u<1.1 else 1,skin='#d79a6b',hair='#2b1d18',shoe='#6b3720'); ax=440+ (470-440)*1; circ(c,505,905+12*sin(t*16),34,RED,7); circ(c,486,892+12*sin(t*16),15,'#fff3dc',0)
        else:
            c.save(); c.translate(420+150*k,1290-40*k); c.rotate(-1.45*k); jog(c,0,0,1.35,'#f4ead2',0,0,'#55483c',1,0,1,'flat',1,skin='#d79a6b',hair='#2b1d18',shoe='#6b3720'); c.restore()
            for q in range(3): f=((u-1.9)*.6+q/3)%1; text(c,'Z',210+150*f+25*sin(t*3+q),1130-330*f,60+60*f,CREAM,NAVY,12) if u>1.9 else None
        for q in range(5): circ(c,640+q*75,1085+(q%2)*40,22,'#8a8a3a',6)
        tag(c,'APPLE BREAK' if k<.05 else 'NAP TIME',540,290,u/.3 if k<.05 else (u-1.6)/.3,96,NAVY)
    else:
        u=t-d; sky(c,t=t); flags(c,430,t); rect(c,-20,900,W+40,H,'#c98b5a',8); crowd(c,1000,t,9,.7); rect(c,-20,1000,W+40,H,DIRT,8); jog(c,300+230*u,1300,1.6,'#f4ead2',t*13,1,'#55483c',1,.1,1,'flat',0,skin='#d79a6b',hair='#2b1d18',shoe='#6b3720',wave=1); tag(c,'STILL 4TH!',540,300,u/.25,110,'#3f7d53')
def s5(c,t,T,st):
    b=st[1]; brk=b+.75
    land(c,t,960,off=300*min(t,brk) if t>1 else 300); fx=540; u=t-b
    if t<1.5:
        jog(c,330-60*t,1290,1.5,RED,t*6,.25,'#ffffff',0,.25,1,None,1); old_car(c,1250-330*ease(t/1.3)*1.6,1200,1.3,'#3f7d53',t,1)
    elif t<brk+.5:
        jog(c,540-60,1290-58,1.15,RED,t,0,'#ffffff',0,0,1,None,2,wave=1); old_car(c,540,1310+(5*sin(t*20) if t<brk else 0),1.35,'#3f7d53',min(t,brk),1); person(c,540+20,1130,.62,'#3b3f55',0,'cap') if 0 else None
    else:
        v=t-brk-.5; old_car(c,540,1310,1.35,'#3f7d53',brk,1); jog(c,600+330*v,1330,1.45,RED,t*14,1,'#ffffff',0,.14,1,None,0)
    if t>brk: [puff(c,745+30*sin(k+t),1040-260*((t*.8+k*.25)%1),40+50*((t*.8+k*.25)%1),'#5b6166',.85*(1-(t*.8+k*.25)%1)) for k in range(5)]
    tag(c,'FRED LORZ' if t<1.5 else 'FREE RIDE!' if t<brk else 'BROKEN!',540,290,t/.3 if t<1.5 else (t-1.5)/.3 if t<brk else (t-brk)/.25,100,NAVY if t<1.5 else RED)
def s6(c,t,T,st):
    b,d=st[1],st[2]; sky(c,t=t); flags(c,430,t); rect(c,-20,880,W+40,H,'#c98b5a',8); crowd(c,980,t,9,.72,1 if t<b else 0); rect(c,-20,980,W+40,H,DIRT,8)
    if t<b:
        x=-80+640*ease(t/(b-.3)); xl=590; rect(c,xl-10,760,20,540,WOOD,6)
        if x<520: stroke(c,[(xl,1080),(xl+6*sin(t*9),1110),(xl,1140)],RED,16)
        else: stroke(c,[(x+50,1100),(x-60,1130+14*sin(t*12)),(x-170,1100+20*sin(t*12+1))],RED,16)
        jog(c,x,1300,1.55,RED,t*13,1,'#ffffff',0,.1,1,None,2,wave=1); tag(c,'1ST PLACE!',540,300,(t-1)/.3,110,'#3f7d53')
    else:
        u=t-b; jog(c,540,1310,1.75,RED,0,0,'#ffffff',0,0,1,'wreath' if t<d else None,1 if t<d else 2)
        for k,y in((-1,1310),(1,1310)):
            x=540+k*330; person(c,x,y,1.35,'#3b3f55',0,'adm' if k<0 else 'cap',0,1,0,1); g=ease((u-.2)/.3); q=8*sin(t*12); stroke(c,[(x-k*55,y-250),(x-k*(55+110*g),y-285+q)],NAVY,42); stroke(c,[(x-k*55,y-250),(x-k*(55+110*g),y-285+q)],'#3b3f55',27); circ(c,x-k*(62+110*g),y-286+q,17,'#f3c49b',6)
        if t<d: [text(c,'?!',300+k*480,800-20*abs(sin(t*6+k)),130,GOLD,NAVY,16) for k in(0,1)]; tag(c,'CAUGHT!',540,300,u/.25,110)
        else: [text(c,'HA',330+k*200,790-40*abs(sin(t*7+k)),90,GOLD,NAVY,14) for k in range(3)]; tag(c,'"IT WAS A JOKE"',540,300,(t-d)/.25,92,NAVY)
def s7(c,t,T,st):
    b,d=st[1],st[2]
    if t<b: land(c,t,960,off=t*130); jog(c,540,1300,1.75,'#ffffff',t*7,.6,'#ffffff',0,.2+.07*sin(t*4),1,None,1); [circ(c,440+k*50,760+((t*200+k*60)%140),10,'#8ecbd0',4) for k in range(5)]; tag(c,'THOMAS HICKS',540,290,t/.3,92,NAVY)
    else:
        u=t-b; c.set_source_rgba(*hexc('#e6cfa2')); c.paint(); [rect(c,k*120,0,54,1060,'#dfc491',0) for k in range(9)]; rect(c,-20,1050,W+40,H,WOOD,9)
        dd=(d-b); k1,k2,k3=pop(u/.3),pop((u-.55)/.3),pop((u-1.15)/.3)
        c.save(); c.translate(230,1060); c.scale(k1+.001,k1+.001); c.rotate(.04*sin(t*5)); poly(c,[(-70,0),(70,0),(50,-70),(-50,-70)],'#8ecbd0',1,8); ell(c,0,-140,72,92,'#ffffff',9); c.restore()
        c.save(); c.translate(510,1060); c.scale(k2+.001,k2+.001); rrect(c,-75,-270,150,270,26,'#8a4b2a',9); rect(c,-28,-370,56,105,'#8a4b2a',8); rect(c,-34,-405,68,42,GOLD,7); rect(c,-75,-200,150,110,CREAM,7); text(c,'BRANDY',0,-130,33,NAVY); c.restore()
        gl=1+.05*sin(t*8); c.save(); c.translate(810,1060); c.scale((k3+.001)*gl,(k3+.001)*gl); rrect(c,-85,-230,170,230,30,'#7aa86a',9); rect(c,-40,-290,80,64,NAVY,6); circ(c,0,-125,46,'#ffffff',6); rect(c,-24,-95,48,34,'#ffffff',5); [circ(c,q*18,-128,12,NAVY) for q in(-1,1)]; c.restore()
        if t>d:
            v=t-d; x=1150-470*ease(v/1.0); y=1290; c.save(); c.translate(x,y); c.scale(-1.25,1.25); G='#8b8f99'; stroke(c,[(-120,-30),(-190,-60+12*sin(t*7)),(-250,-20)],NAVY,18); stroke(c,[(-120,-30),(-190,-60+12*sin(t*7)),(-250,-20)],'#d9a0a0',9)
            c.new_path(); c.move_to(-130,0); c.curve_to(-150,-130,0,-150,70,-90); c.line_to(150,-30); c.curve_to(150,-5,120,0,100,0); c.close_path(); shape(c,G,8); circ(c,50,-100,30,'#d9a0a0',7); circ(c,92,-58,8,NAVY); circ(c,152,-26,11,'#d9a0a0',5); [stroke(c,[(130,-24),(175,-50+q*22)],NAVY,4) for q in range(3)]; c.restore()
            [stroke(c,[(x-120,1050+30*q),(x-170,1030+30*q)],NAVY,9) for q in(0,1,2)]; tag(c,'RAT POISON!',540,300,v/.25,104)
        else: tag(c,'"MEDICINE"',540,300,u/.3,92,NAVY)
def s8(c,t,T,st):
    b=st[1]
    if t<b:
        sky(c,t=t); flags(c,430,t); rect(c,-20,880,W+40,H,'#c98b5a',8); crowd(c,980,t,9,.72,.4); rect(c,-20,980,W+40,H,DIRT,8); hicks(c,390+90*t,1300,1.45,t)
        m=ease(t/1.6); rrect(c,250,560,580,150,24,NAVY,8); text(c,f'{int(3*m)}:{int(28*m):02d}:{int(53*m):02d}',540,670,104,'#ffc93c'); tag(c,'SLOWEST WIN EVER',540,300,(t-.6)/.3,82)
    else:
        u=t-b; c.set_source_rgba(*hexc(DUST)); c.paint(); out=ease((u-.5)/1.1)
        for k in range(32):
            x,y=150+(k%8)*111,560+(k//8)*205; gone=(k*13)%32>=14; f=out if gone else 0
            if f>=.99: stroke(c,[(x-24,y-95),(x+24,y-45)],RED,12); stroke(c,[(x+24,y-95),(x-24,y-45)],RED,12); continue
            c.save(); c.translate(x,y+20*f); c.rotate(1.4*f); jog(c,0,0,.5*(1-.5*f),SH[k%6],t*11+k,1-f,'#ffffff',0,.1,1,None,1 if gone else 0); c.restore()
        tag(c,f'{32-int(18*out+.01)} OF 32',540,290,u/.3,110,NAVY)
def s9(c,t,T,st):
    b,d=st[1],st[2]
    if t<b:
        c.set_source_rgba(*hexc('#cfe0d8')); c.paint(); rect(c,-20,1180,W+40,H,'#8a6a4a',8); jog(c,540,1310,2.1,RED,0,0,'#ffffff',0,0,1,None,1)
        k=(t-1.5)/.2
        if k>0: c.save(); c.translate(540,830); c.rotate(-.18); z=2.2-1.2*ease(k); c.scale(z,z); rect(c,-370,-100,740,200,CREAM,16); rect(c,-350,-80,700,160,RED,0); text(c,'BANNED',0,54,150,'#ffffff'); c.restore()
        tag(c,'FRED LORZ',540,300,t/.3,92,NAVY)
    else:
        u=t-b; sky(c,t=t); off=u*240 if t<d else (d-b)*240
        for k in range(8): x=(k*190-off*.5)%1520-200; h=250+(k*67)%150; rect(c,x,930-h,170,h+20,['#b5543c','#c97b5a','#8f5b45'][k%3],7); [rect(c,x+24+q*72,930-h+40+r*90,40,54,'#ffe3a8',5) for q in(0,1) for r in range(3)]
        flags(c,430,t); crowd(c,1020,t,9,.7); rect(c,-20,1020,W+40,H,'#8b8f92',8)
        if t<d: jog(c,500,1310,1.7,'#2b6cb0',t*14,1,'#ffffff',0,.12,1,None,0); tag(c,'BOSTON, 1905',540,290,u/.3,92,NAVY)
        else:
            v=t-d; jog(c,500,1310,1.7,'#2b6cb0',t*9,.25,'#ffffff',0,0,1,'wreath',2,wave=1); k=pop((v-.25)/.3); c.save(); c.translate(850,830); c.scale(k+.001,k+.001); circ(c,0,0,138,'#ffffff',8); old_car(c,0,50,.42,'#3f7d53',0); c.new_path(); c.arc(0,0,128,0,2*pi); col(c,RED); c.set_line_width(22); c.stroke(); stroke(c,[(-88,-88),(88,88)],RED,22); c.restore()
            tag(c,'NO CAR!',540,290,v/.25,116,'#3f7d53')
L=lambda *a:[(x,x) if isinstance(x,str) else x for x in a]
SCENES=[dict(draw=s0,lines=L('This Olympic winner could barely stand.','And the first man to finish had taken a car!'),hold=.3),
dict(draw=s1,lines=L(('It is nineteen oh four: the Olympic marathon in Saint Louis.','It is 1904: the Olympic marathon in St. Louis.'),('Thirty-two runners start, in burning heat.','32 runners start, in burning heat.'))),
dict(draw=s2,lines=L('There is one official water stop.','Like a desert road trip with one gas station.')),
dict(draw=s3,lines=L('Cars cover the runners in dust.','One man is chased off the course by a dog.')),
dict(draw=s4,lines=L(('Feelix Carvahall from Cuba runs in street shoes.','Félix Carvajal from Cuba runs in street shoes.'),'He eats bad apples, gets cramps, and takes a nap.','He still finishes fourth!'),hold=.2),
dict(draw=s5,lines=L('Fred Lorz quits after nine miles and hops in a car.','The car breaks down, so he runs the last part.')),
dict(draw=s6,lines=L('He crosses the line first!','But he gets caught.','He says it was a joke.'),hold=.2),
dict(draw=s7,lines=L('The real winner is Thomas Hicks.',('Helpers gave him egg white, brandy, and strick-nine.','Helpers gave him egg white, brandy, and strychnine.'),'Today, we know that as rat poison.'),hold=.2),
dict(draw=s8,lines=L('It is still the slowest win in Olympic marathon history.',('And only fourteen of thirty-two runners made it.','And only 14 of 32 runners made it.'))),
dict(draw=s9,lines=L('And Fred Lorz? He was banned for life.','But the ban was lifted, and the next year he won the Boston Marathon.','This time, without a car.'),hold=.5)]
_w=lambda d:np.sin(np.linspace(0,pi,int(d*SR)))**2
def sfx(x):
    s=[q['starts'] for q in x]; th=lambda d,lo,hi,k:noise(d,lo,hi,k)*np.exp(-np.linspace(0,7,int(d*SR)))
    return [(0,s[0][1],noise(1.8,60,500,1)*_w(1.8),.2),(3,.1,noise(2,100,700,2)*_w(2),.14),(5,s[5][1]+.75,th(.5,60,1200,3),.6),(6,.9,noise(1.6,500,3500,4)*_w(1.6),.1),(9,1.5,th(.3,50,800,5),.7)]
QUIET=[]
