# The Leaning Tower of Pisa: a century-long break saved it from collapse.
from lib import *
META=dict(title='Why the Tower of Pisa Never Fell Over')
MARB,MARB2,SHADE,GRASS,CLAY,CLAY2,SAND,WET='#f7efe0','#e2d5c0','#b9a78f','#7fa65a','#b98a5e','#9a6d45','#d9b77e','#7f8f86'
def stroke(c,pts,h,w,a=1):
    c.new_path(); c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; col(c,h,a); c.set_line_width(w); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
def shape(c,h,line=7): col(c,h); c.fill_preserve(); col(c,NAVY); c.set_line_width(line); c.stroke()
def ell(c,x,y,rx,ry,h,line=7,a=1):
    c.save(); c.translate(x,y); c.scale(rx,ry); c.new_path(); c.arc(0,0,1,0,2*pi); c.restore(); col(c,h,a)
    if line: c.fill_preserve(); col(c,NAVY); c.set_line_width(line); c.stroke()
    else: c.fill()
def floor_(c,i,w,h):
    rect(c,-w/2,-h,w,h,MARB,6); rect(c,w*.24,-h+3,w*.26-3,h-6,MARB2,0)
    n=5; aw=w/(n+.6)
    for k in range(n):
        x=-w/2+aw*.3+k*aw+aw*.14; ww=aw*.72; top=-h*.72
        c.new_path(); c.move_to(x,-h*.1); c.line_to(x,top+ww/2); c.arc(x+ww/2,top+ww/2,ww/2,pi,2*pi); c.line_to(x+ww,-h*.1); c.close_path(); col(c,SHADE if i else MARB2); c.fill_preserve(); col(c,NAVY); c.set_line_width(4); c.stroke()
    rect(c,-w/2-9,-h-7,w+18,14,CREAM,5)
def tower(c,n=8,lean=.0,bend=0,s=1,base=True):
    "oorsprong = midden van de voet; n verdiepingen (mag gebroken), lean in rad naar rechts, bend = terugbuigen per verdieping"
    c.save(); c.scale(s,s); c.rotate(lean)
    if base: rect(c,-128,-4,256,52,SHADE,7)
    for i in range(int(math.ceil(n))):
        f=min(1,n-i); h=112 if i==0 else 78; w=212 if i==0 else 196
        if i==7: w,h=142,80
        if f<1: c.save(); c.rectangle(-300,-h*f-(8 if f>.98 else 0),600,h*f+20); c.clip(); floor_(c,i,w,h); c.restore(); (stroke(c,[(-w/2-4,-h*f),(w/2+4,-h*f)],NAVY,16),stroke(c,[(-w/2-2,-h*f),(w/2+2,-h*f)],SHADE,7)); break
        floor_(c,i,w,h); c.translate(0,-h); c.rotate(-bend)
    if n>=8: stroke(c,[(0,-6),(0,-70)],NAVY,7); poly(c,[(3,-70),(58,-58),(3,-42)],RED,1,4)
    c.restore()
def cypress(c,x,y,s,t=0):
    c.save(); c.translate(x,y); c.rotate(.02*sin(t*1.4+x)); c.scale(s,s); rect(c,-9,-30,18,32,WOOD2,4); c.new_path(); c.move_to(0,-300); c.curve_to(52,-190,52,-60,0,-24); c.curve_to(-52,-60,-52,-190,0,-300); c.close_path(); shape(c,'#4a7c59',6); c.restore()
def land(c,t,y=1130,top='#8ecbd0',bot='#f9e2b5',trees=True):
    sky(c,top,bot,True,t); c.new_path(); c.move_to(0,y); c.curve_to(200,y-150,420,y-60,560,y-90); c.curve_to(760,y-150,900,y-90,1080,y-130); c.line_to(1080,y+4); c.line_to(0,y+4); c.close_path(); col(c,'#a9bf7c'); c.fill()
    rect(c,-20,y,W+40,H,GRASS,0)
    if trees: [cypress(c,x,y+10,s,t) for x,s in((70,.8),(160,.62),(985,.75))]
def ground(c,y,t=0,dens=0):
    "doorsnede: gras, zand, zachte klei"
    rect(c,-20,y,W+40,34,GRASS,6); rect(c,-20,y+34,W+40,H,CLAY,0)
    for k in range(36): ell(c,(k*197+30)%1080,y+80+((k*131)%700)*(1-.12*dens),14+k%3*6,7+k%2*3,CLAY2,0,.7)
    for k in range(16): x=(k*271)%1080; yy=y+100+(k*89)%560; ell(c,x,yy+6*sin(t*2+k)*(1-dens),9,13,'#8ecbd0',4,1-dens*.85)
def builder(c,x,y,s,coat,ph=0,run=0,arm=0,sad=0): person(c,x,y,s,coat,ph,'cap',run,1,arm,sad)
def s0(c,t,T,st):
    b=st[1]; land(c,t); f=ease((t-.5)/.9)*(1-ease((t-b+.1)/.6)); a=.09+.42*f+.012*sin(t*3)
    c.save(); c.translate(430,1150); tower(c,8,a,.006,1.12); c.restore(); rect(c,-20,1150,W+40,H,GRASS,0); ell(c,430,1158,190,20,'#6b9148',0)
    run=1 if t<b+.2 else 0
    for k in range(3): x=690+k*95+min(t,b)*22; person(c,x,1290+k%2*20,.72,[RED,'#2b6cb0',GOLD][k],t*15*run+k,None,run,1,1 if run else .3,run)
    tag(c,'SHOULD HAVE FALLEN',540,320,(t-.3)/.3,80) if t<b else tag(c,'SAVED BY A BREAK',540,320,(t-b)/.3,84,'#3f7d53')
def s1(c,t,T,st):
    b,d=st[1],st[2]
    if t<d:
        rect(c,0,0,W,H,'#8ecbd0',0); sky(c,t=t); y=900; ground(c,y,t); g=ease((t-b+.2)/.5); n=.02+3*ease(t/(d-.4))
        c.save(); c.translate(540,y); tower(c,n,.0,0,1.25); c.restore()
        for s in(-1,1):
            stroke(c,[(540+s*215,y),(540+s*215,430)],WOOD2,16); [stroke(c,[(540+s*215-28,yy),(540+s*215+28,yy)],WOOD,12) for yy in range(480,880,90)]
        builder(c,215,y,.85,'#c98b3f',t*7,.5,.5+.5*sin(t*7)); builder(c,870,y,.85,'#2f9aa8',t*7+2,.5,.5+.5*sin(t*7+1))
        ly=450+30*sin(t*2); stroke(c,[(540,340),(540,ly)],NAVY,6); rect(c,495,ly,90,50,MARB,6); stroke(c,[(300,340),(780,340)],WOOD2,18)
        tag(c,'PISA, 1173',540,270,t/.3,84,NAVY) if t<b else tag(c,'SOFT, WET GROUND',540,1190,(t-b)/.3,80)
    else:
        u=t-d; c.set_source_rgba(*hexc('#f3d9c4')); c.paint(); [rect(c,k*180-30,0,90,1200,'#efcfb6',0) for k in range(7)]; rect(c,-20,1230,W+40,H,'#a5674a',8)
        p=ease((u-.1)/.7); dip=60*p; tilt=.13*ease((u-.7)/1.2)+.012*sin(u*4)
        rect(c,70,1120,940,120,WOOD,8); [rect(c,x,1230,50,70,WOOD2,7) for x in(100,930)]
        c.new_path(); c.move_to(90,1125); c.line_to(90,960); c.curve_to(90,925,330,925,390,935); c.curve_to(450,940+dip*1.6,660,950+dip*2.1,720,935); c.curve_to(800,925,990,925,990,960); c.line_to(990,1125); c.close_path(); shape(c,'#ffffff',9)
        for k in range(6): stroke(c,[(130+k*160,1000),(130+k*160,1090)],'#8ecbd0',14)
        c.save(); c.translate(550,958+dip*1.05); c.rotate(tilt)
        for k in range(8):
            y=-(k+1)*62; q=ease((u*1.0+.35-k*.05)/.3); rect(c,-140+((k*53)%40-20),y-600*(1-q),280,58,[RED,'#2b6cb0',GOLD,'#4a7c59','#7a2e4d'][k%5],7); rect(c,-140+((k*53)%40-20)+226,y+8-600*(1-q),40,42,CREAM,4)
        c.restore(); tag(c,'BOOKS ON A MATTRESS',540,310,u/.3,74,NAVY)
def s2(c,t,T,st):
    b=st[1]; y=950; day=(t*1.1)%1 if t>b else .3
    sky(c,'#8ecbd0' if t<b else '#e9a15b','#f9e2b5',False,t*(1 if t<b else 5))
    if t>b: a=((t-b)*.6%1)*pi; circ(c,540-520*cos(a),760-430*sin(a),60,'#ffe9b8',6)
    else: circ(c,850,430,75,'#fff1cf')
    ground(c,y,t); c.save(); c.translate(500,y+8); tower(c,3.35,-.035*ease(t/1.2),0,1.25); c.restore()
    if t<b:
        for k in range(2): builder(c,780+k*120+ease((t-.9)/1.8)*260,y,.95,['#c98b3f','#2f9aa8'][k],t*9,.8*ease((t-.9)/.3),0,1)
        c.save(); c.translate(230,y); stroke(c,[(0,0),(0,-190)],WOOD2,16); rect(c,-120,-300,240,120,CREAM,7); text(c,'CLOSED',0,-220,54,RED); c.restore(); tag(c,'1178: WORK STOPS',540,270,t/.3,84)
    else:
        u=ease((t-b)/(T-b-.3)); yr=int(1178+94*u)
        for k in range(int(9*u)+1): 
            x=170+k*92; h=(50+(k*37)%60); stroke(c,[(x,y),(x+8*sin(t*2+k),y-h)],'#4a7c59',9); ell(c,x+8*sin(t*2+k),y-h,18,18,[RED,GOLD,CREAM][k%3],4)
        for k in range(2): f=(t*.35+k*.5)%1; x=-60+1200*f; yy=620+k*90+20*sin(t*6); stroke(c,[(x-30,yy-14*sin(t*11)),(x,yy),(x+30,yy-14*sin(t*11))],NAVY,8)
        tag(c,f'{yr}',540,270,(t-b)/.25,120,NAVY)
def s3(c,t,T,st):
    b=st[1]; y=640; k=ease((t-.4)/(b-.4)); rect(c,0,0,W,y,'#8ecbd0',0); sky(c,t=t); ground(c,y,t,k)
    c.save(); c.translate(540,y+30*k); tower(c,3.35,-.03,0,.84); c.restore()
    c.new_path(); c.move_to(330,y+100); c.line_to(750,y+100); c.curve_to(900,y+330,800,y+560,540,y+580); c.curve_to(280,y+560,180,y+330,330,y+100); c.close_path(); col(c,'#7d5433',.55*k); c.fill()
    for j in range(15):
        a=j%5; r=j//5; x0=300+a*120; y0=y+150+r*140; x=x0+(j%2)*24; yy=y0-r*28*k+18*k; ell(c,x,yy,44,30-7*k,[SAND,'#a97a50',WET][j%3],5)
    for j in range(6):
        f=(t*.8+j/6)%1; s=-1 if j%2 else 1; circ(c,540+s*(210+210*f),y+200+(j//2)*130-20*f,14*(1-f)+4,'#8ecbd0',4,1-f*.7)
    if t<b:
        for x in(400,540,680): d=18*sin(t*6); c.save(); c.translate(x,y+90+d); poly(c,[(-16,-50),(16,-50),(16,0),(38,0),(0,44),(-38,0),(-16,0)],RED,1,6); c.restore()
        tag(c,'SQUEEZED FIRM',540,300,(t-1)/.3,88,NAVY)
    else:
        u=t-b; tag(c,'WITHOUT THE BREAK:',540,300,u/.3,72,NAVY); q=pop((u-.3)/.3)
        if q>0:
            c.save(); c.translate(540,970); c.scale(q,q); rect(c,-330,-250,660,520,CREAM,9); c.save(); c.rectangle(-324,-244,648,508); c.clip(); f=ease((u-.9)/.9)**1.5; rect(c,-330,170,660,100,GRASS,6)
            c.save(); c.translate(-90,175); tower(c,8,.12+1.38*f,0,.6,True); c.restore(); rect(c,-330,195,660,100,GRASS,0)
            if f>.93:
                for j in range(7): g=min(1,(u-1.7)/.5); circ(c,-40+j*55,165-50*g*(1+j%2),max(.1,36*(1-.6*g)),SHADE,0,1-.7*g)
            c.restore(); c.restore()
def s4(c,t,T,st):
    b=st[1]; y=1130; land(c,t,y); r=ease((t-.3)/(b-.2)); n=3.35+3.65*r; l=-.05+ .05*r+.11*ease((t-b-.1)/1.2)
    c.save(); c.translate(500,y+20); tower(c,min(7,n),l,0,1.06); c.restore(); rect(c,-20,y+20,W+40,H,GRASS,0)
    builder(c,190,y+130,1.0,'#c98b3f',t*7,.4 if t<b else 0,.5+.5*sin(t*7) if t<b else 1,1 if t>b else 0); builder(c,870,y+130,1.0,'#7a2e4d',t*7+2,.4 if t<b else 0,.5+.5*sin(t*7+2) if t<b else 1,1 if t>b else 0)
    tag(c,'1272: BACK TO WORK',540,300,t/.3,78,NAVY) if t<b else tag(c,'THE OTHER WAY!',540,300,(t-b)/.3,88)
    if t>b:
        q=pop((t-b-.2)/.3); c.save(); c.translate(855,560+0*q); c.scale(q*1.0+.001,q+.001); c.translate(12*sin(t*6),0); poly(c,[(-90,-26),(20,-26),(20,-62),(100,0),(20,62),(20,26),(-90,26)],RED); c.restore()
def s5(c,t,T,st):
    b=st[1]; y=1130; land(c,t,y); be=.021*ease((t-.5)/1.6); banana=ease((t-b-.3)/.4)
    c.save(); c.translate(390,y+20); tower(c,8,.16,be,1.06); c.restore(); rect(c,-20,y+20,W+40,H,GRASS,0)
    if t<b:
        c.new_path(); c.move_to(700,500); c.curve_to(700,380,620,350,565,350); col(c,RED); c.set_line_width(20); c.stroke(); poly(c,[(575,300),(575,400),(495,350)],RED,1,6)
        builder(c,820,y+120,1.1,'#2f9aa8',0,0,.6+.4*sin(t*6)); tag(c,'BUILD IT BENT',540,270,(t-.2)/.3,88,NAVY)
    else:
        c.save(); c.translate(800+260*(1-banana),760+10*sin(t*3)); c.rotate(.12+.04*sin(t*3)); c.scale(1.35,1.35)
        c.new_path(); c.move_to(-30,250); c.curve_to(60,130,70,-90,-40,-230); c.line_to(-12,-246); c.curve_to(150,-120,150,140,10,268); c.close_path(); shape(c,'#ffd23c',9)
        c.new_path(); c.move_to(2,240); c.curve_to(100,120,105,-90,-18,-225); col(c,'#d9a51f'); c.set_line_width(7); c.stroke(); poly(c,[(-44,-228),(-10,-250),(-34,-292),(-58,-280)],WOOD2,1,6); poly(c,[(-32,248),(12,268),(-14,284),(-36,268)],WOOD2,1,5); c.restore()
        tag(c,'LIKE A BANANA',540,270,(t-b-.2)/.3,92)
def s6(c,t,T,st):
    b=st[1]; y=1000; sky(c,'#9fb7bd','#e8d3a8',False,t); ground(c,y,t); l=.17+.05*ease((t-b)/.8)+(.004*sin(t*40) if t<b else 0)
    c.save(); c.translate(500,y+10); tower(c,8,l,.012,.84); c.restore()
    p=ease((t-.4)/(b-.5))
    for k,x in enumerate((330,430,560,660)):
        d=70+190*min(1,p*1.3); stroke(c,[(x,y+40),(x+(x-495)*.25,y+40+d)],NAVY,26); stroke(c,[(x,y+40),(x+(x-495)*.25,y+40+d)],'#aeb6ba',14); ell(c,x+(x-495)*.25,y+50+d,58*p,34*p+.1,'#aeb6ba',6) if p>.05 else None
    c.save(); c.translate(870,y); rect(c,-85,-170,170,120,SUN,8); c.save(); c.translate(0,-110); c.rotate(t*3); circ(c,0,0,42,CREAM,6); stroke(c,[(-34,0),(34,0)],NAVY,7); c.restore(); [circ(c,q,-25,25,NAVY) for q in(-50,50)]; c.restore()
    c.new_path(); c.move_to(800,y-70); c.curve_to(740,y+10,720,y+60,660,y+40); col(c,NAVY); c.set_line_width(20); c.stroke()
    builder(c,170,y,.95,'#55707a',t*6,.3 if t<b else 0,.5+.5*sin(t*8) if t<b else 1,1 if t>b else 0)
    tag(c,'1934: CEMENT!',540,270,t/.3,88,NAVY) if t<b else tag(c,'EVEN WORSE',540,270,(t-b)/.25,104)
def s7(c,t,T,st):
    b=st[1]; y=1130; land(c,t,y,'#7f9fb0','#f0d0a8'); l=.20
    c.save(); c.translate(360,y+20); tower(c,8,l+.004*sin(t*3),.012,1.06); c.restore(); rect(c,-20,y+20,W+40,H,GRASS,0)
    if t<b:
        for k in range(8): rect(c,60+k*128,y+60,26,130,[RED,CREAM][k%2],5)
        rect(c,40,y+85,960,44,RED,6); [poly(c,[(60+k*120,y+88),(110+k*120,y+88),(90+k*120,y+126),(40+k*120,y+126)],CREAM,1,0) for k in range(8)]
        k=max(.001,pop((t-.3)/.3)); c.save(); c.translate(800,890); c.rotate(.05*sin(t*4)); c.scale(k,k); rect(c,-150,-75,300,150,CREAM,9); text(c,'CLOSED',0,24,70,RED); c.restore()
        tag(c,'1990',540,270,t/.3,120,NAVY)
    else:
        u=ease((t-b-.1)/.8); x,yy,a=360,1150,l
        for i in range(7): h=(112 if i==0 else 78)*1.06; x+=sin(a)*h; yy-=cos(a)*h; a-=.012
        x+=104*cos(a); yy+=104*sin(a); x0=360+113; ye=yy+(1140-yy)*u
        stroke(c,[(x,yy),(x,ye)],CREAM,9); poly(c,[(x-14,ye-34),(x+14,ye-34),(x,ye)],GOLD,1,5)
        v=ease((t-b-.9)/.4)
        if v>0: stroke(c,[(x0,1175),(x0+(x-x0)*v,1175)],RED,18); [stroke(c,[(q,1150),(q,1200)],RED,14) for q in(x0,x0+(x-x0)*v)]
        tag(c,'4.5 METERS OFF',540,270,(t-b-.2)/.3,92); person(c,850,y+130,1.15,'#2b6cb0',0,None,0,1,.6+.3*sin(t*5),1)
def s8(c,t,T,st):
    b=st[1]; y=960; rect(c,0,0,W,y,'#8ecbd0',0); sky(c,t=t); ground(c,y,t,1); g=ease((t-b)/1.6); l=.17-.05*g
    ell(c,400,y+232,140-40*g,34-22*g,CLAY2,6)
    c.save(); c.translate(500,y+10); c.rotate(0); tower(c,8,l,.012,.78); c.restore()
    c.save(); c.translate(120,y-60); c.rotate(.85); rect(c,-60,-34,150,68,GOLD,8); rect(c,90,-13,315,26,'#8b959c',6); 
    for k in range(8): q=(k*39-t*80)%305; stroke(c,[(92+q,-12),(100+q,12)],NAVY,5)
    c.restore(); stroke(c,[(70,y-6),(110,y-60),(150,y-6)],NAVY,16)
    for k in range(6): f=(t*1.1+k/6)%1; x=350-210*f; yy=y+190-240*f; circ(c,x,yy-50*sin(f*pi)*0,13,CLAY2,4)
    poly(c,[(20,y),(230-0,y),(150,y-46-22*min(1,t/T)),(90,y-60-30*min(1,t/T))],CLAY2,1,6)
    builder(c,900,y,.9,'#2b6cb0',0,0,.4+.4*sin(t*4)); 
    if t<b: text(c,'HIGH SIDE',255,y+330,54,'#ffffff',NAVY,12); text(c,'LOW SIDE',760,y+330,54,'#ffffff',NAVY,12); tag(c,'LESS SOIL HERE',540,270,(t-.4)/.3,84,NAVY)
    else:
        c.save(); c.translate(400,y+110+14*sin(t*6)); poly(c,[(-22,-70),(22,-70),(22,0),(56,0),(0,66),(-56,0),(-22,0)],RED); c.restore()
        tag(c,'40 CM STRAIGHTER',540,270,(t-b-.2)/.3,84)
def s9(c,t,T,st):
    b=st[1]; y=1130; land(c,t,y)
    if t<b:
        c.save(); c.translate(400,y+20); tower(c,8,.125,.012,1.06); c.restore(); rect(c,-20,y+20,W+40,H,GRASS,0); ell(c,400,y+28,190,18,'#6b9148',0)
        for k in range(4): x=600+k*110-((t*30)%110)*0+10*sin(t*3+k); person(c,x,y+140+(k%2)*24,.85,[RED,'#2b6cb0',GOLD,'#7a2e4d'][k],t*6+k,None,.3,1,.5+.5*sin(t*6+k))
        for k in range(12): f=(t*.4+k*.137)%1; c.save(); c.translate((k*197)%1000+40,300+850*f); c.rotate(t*3+k); rect(c,-10,-6,20,12,[RED,GOLD,CREAM][k%3],0); c.restore()
        tag(c,'OPEN SINCE 2001',540,270,t/.3,84,NAVY)
    else:
        u=t-b; q=1-ease((u-1.9)/.4); l=.125*(1-ease(u/.5))*1 if q==1 else .125*(1-q)
        c.save(); c.translate(540,y+20); tower(c,8,l,.012*(1-(1 if u>.5 and q==1 else 0)),1.06); c.restore(); rect(c,-20,y+20,W+40,H,GRASS,0); ell(c,540,y+28,190,18,'#6b9148',0)
        for k,(x,co) in enumerate(((160,RED),(300,'#2b6cb0'),(800,GOLD),(930,'#7a2e4d'))):
            back=u>1.9; person(c,x+(-1 if x<540 else 1)*18*u*(0 if back else 1),y+150+(k%2)*20,.95,co,t*8,None,0 if back else .4,1,1 if back else 0,0 if back else 1)
        tag(c,'THE STRAIGHT TOWER?',540,270,u/.3,76,NAVY) if u<1.9 else tag(c,'NAH.',540,270,(u-1.9)/.25,120)
L=lambda *a:[(x,x) if isinstance(x,str) else x for x in a]
SCENES=[dict(draw=s0,lines=L('This tower should have collapsed centuries ago.','A very long break saved it.'),hold=.4),
dict(draw=s1,lines=L(('Peeza, Italy, eleven seventy-three. Builders start a bell tower.','Pisa, Italy, 1173. Builders start a bell tower.'),'But the ground is soft and wet.','It is like stacking books on a mattress.'),hold=.5),
dict(draw=s2,lines=L('Then it starts to tilt, and the work stops.','For almost a hundred years! Probably because of wars.')),
dict(draw=s3,lines=L('Meanwhile, the weight slowly squeezed the ground firmer.','Engineers say that without the break, it would have fallen over.'),hold=.2),
dict(draw=s4,lines=L('Then the builders came back and added more floors.','Now it leaned the other way.')),
dict(draw=s5,lines=L('So they tried to bend the higher floors back.','That is why the tower is slightly curved, like a banana.')),
dict(draw=s6,lines=L(('In nineteen thirty-four, workers pumped cement into the base.','In 1934, workers pumped cement into the base.'),'That made the lean even worse.'),hold=.2),
dict(draw=s7,lines=L(('By nineteen ninety, the tower had to close.','By 1990, the tower had to close.'),('The top hung about four and a half meters too far over.','The top hung about 4.5 meters too far over.'))),
dict(draw=s8,lines=L('Engineers slowly took away soil under the high side.',('The tower sank back by about forty centimeters.','The tower sank back by about 40 centimeters.'))),
dict(draw=s9,lines=L('Today you can climb it again, and it still leans.',('Because honestly, who would visit the Straight Tower of Peeza?','Because honestly, who would visit the Straight Tower of Pisa?')),hold=.6)]
_w=lambda d:np.sin(np.linspace(0,pi,int(d*SR)))**2
def sfx(x):
    s=[q['starts'] for q in x]; th=lambda d,lo,hi,k:noise(d,lo,hi,k)*np.exp(-np.linspace(0,7,int(d*SR)))
    return [(0,.5,noise(1.3,60,400,1)*_w(1.3),.4),(1,s[1][2]+.7,noise(1,80,500,2)*_w(1),.25),(3,s[3][1]+1.7,th(.6,40,700,3),.65),(4,s[4][1]+.1,noise(1.2,60,400,4)*_w(1.2),.35),(6,.4,noise(2.6,80,600,5)*_w(2.6),.22),(6,s[6][1],noise(.9,50,350,6)*_w(.9),.4),(8,.3,noise(3.5,200,1500,7)*_w(3.5),.12)]
QUIET=[]
