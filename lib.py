# Drawing library: flat cartoon style. Canvas 1080x1920. Reuse and extend.
from engine import *
from math import sin,cos,pi
NAVY,SEA,SEA2,DEEP='#14202e','#1f7a8c','#2f9aa8','#0f4c5c'
SKY,SUN,WOOD,WOOD2,GOLD,RED,CREAM='#f6d9a8','#f28f3b','#8a4b2a','#6b3720','#f2b632','#c8443a','#fff3dc'
def col(c,h,a=1): c.set_source_rgba(*hexc(h,a))
def poly(c,p,h,a=1,line=6):
    c.move_to(*p[0]); [c.line_to(*q) for q in p[1:]]; c.close_path(); col(c,h,a)
    if line: c.fill_preserve(); col(c,NAVY); c.set_line_width(line); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
    else: c.fill()
def circ(c,x,y,r,h,line=0,a=1):
    c.new_sub_path(); c.arc(x,y,r,0,2*pi); col(c,h,a)
    if line: c.fill_preserve(); col(c,NAVY); c.set_line_width(line); c.stroke()
    else: c.fill()
def rect(c,x,y,w,h,f,line=6): poly(c,[(x,y),(x+w,y),(x+w,y+h),(x,y+h)],f,1,line)
def sky(c,top='#8ecbd0',bot=SKY,sun=True,t=0):
    g=cairo.LinearGradient(0,0,0,1200); g.add_color_stop_rgba(0,*hexc(top)); g.add_color_stop_rgba(1,*hexc(bot)); c.set_source(g); c.paint()
    if sun: circ(c,850,330,105,'#ffe9b8',0,.5); circ(c,850,330,80,'#fff1cf')
    for x,y,s in((150,330,1),(620,220,.7),(980,560,.8)):
        x=(x+t*14)%1300-100
        for dx,r in((-60,34),(0,50),(58,36)): circ(c,x+dx*s,y,r*s,CREAM,0,.75)
def waves(c,y,t,h,amp=14,a=1,ph=0,L=210):
    c.move_to(0,H); [c.line_to(x,y+amp*sin(x*2*pi/L+t*2+ph)) for x in range(0,W+20,18)]; c.line_to(W+20,H); c.close_path(); col(c,h,a); c.fill()
def city(c,y):
    for x,w,h,r in((0,130,170,1),(130,100,240,0),(230,150,190,1),(380,90,150,1),(860,120,200,1),(980,110,150,1)):
        rect(c,x,y-h,w,h+40,'#d9956b' if r else '#c97b5a',0)
        if r: poly(c,[(x-8,y-h),(x+w/2,y-h-60),(x+w+8,y-h)],'#8c4a3d',1,0)
        else: poly(c,[(x,y-h),(x+w/2,y-h-150),(x+w,y-h)],'#55707a',1,0)
        for k in range(2): rect(c,x+w*(.22+.4*k),y-h+45,18,30,'#ffe3a8',0)
def sail(c,x,y,w,h,b=0):
    c.move_to(x-w/2,y); c.line_to(x+w/2,y); c.curve_to(x+w/2+40+b,y+h*.4,x+w/2+34+b,y+h*.8,x+w/2+12,y+h); c.line_to(x-w/2+12,y+h); c.curve_to(x-w/2+40+b,y+h*.7,x-w/2+34+b,y+h*.3,x-w/2,y); c.close_path()
    col(c,CREAM); c.fill_preserve(); col(c,NAVY); c.set_line_width(6); c.stroke()
def side(c,t=0,flag=True,ghost=False):
    "zijaanzicht, oorsprong = waterlijn midden, ~800 breed"
    for x,top in((-190,-640),(20,-760),(215,-620)):
        rect(c,x-9,top,18,-top-120,WOOD2,5)
        if flag: poly(c,[(x+9,top),(x+95,top+16+8*sin(t*7+x)),(x+9,top+44)],'#2b6cb0',1,4)
    if not ghost:
        for x,y,w,h in((-190,-560,140,120),(-190,-420,170,170),(20,-680,150,140),(20,-520,200,250),(215,-550,140,120),(215,-410,170,170)): sail(c,x,y,w,h,8*sin(t*2+x))
    c.move_to(-400,-330); c.line_to(-270,-310); c.line_to(-250,-215); c.line_to(-120,-190); c.line_to(210,-180); c.line_to(235,-225); c.line_to(330,-235); c.line_to(470,-300); c.line_to(385,-150); c.curve_to(370,-40,320,60,250,90); c.line_to(-290,90); c.curve_to(-350,40,-360,-100,-400,-330); c.close_path()
    col(c,WOOD); c.fill_preserve(); col(c,NAVY); c.set_line_width(8); c.stroke()
    for y in(-150,-65):
        c.move_to(-365,y-22); c.line_to(372,y-22); col(c,GOLD); c.set_line_width(8); c.stroke()
        for k in range(8):
            x=-300+k*82; rect(c,x-19,y,38,34,NAVY,0); rect(c,x-22,y-16,44,14,RED,3); circ(c,x,y+18,10,'#b98a3c')
    for k in range(3): rect(c,-372+k*34,-285,22,36,'#ffe3a8',4)
def cross(c,t,guns=True,water=0,run=None,heel=0,stones=True,labels=0,shift=0):
    "doorsnede van voren, oorsprong = waterlijn"
    c.save(); c.rotate(heel)
    rect(c,-10,-800,20,560,WOOD2,5)
    for y,w,h in((-770,250,150),(-590,370,230)):
        rect(c,-w/2-20,y-9,w+40,16,WOOD2,4)
        c.move_to(-w/2,y+6); c.line_to(w/2,y+6); c.curve_to(w/2+16,y+h*.5,w/2+20,y+h*.8,w/2+14,y+h); c.curve_to(0,y+h-40,0,y+h-40,-w/2-14,y+h); c.curve_to(-w/2-20,y+h*.8,-w/2-16,y+h*.5,-w/2,y+6); col(c,CREAM); c.fill_preserve(); col(c,NAVY); c.set_line_width(5); c.stroke()
    def hull():
        c.move_to(-170,-290); c.curve_to(-190,-180,-215,-90,-205,0); c.curve_to(-190,95,-90,135,-14,160); c.line_to(14,160); c.curve_to(90,135,190,95,205,0); c.curve_to(215,-90,190,-180,170,-290); c.close_path()
    hull(); col(c,'#d8a26e'); c.fill()
    if water>0:
        c.save(); hull(); c.clip(); c.rotate(-heel); c.rectangle(-500,190-water*430,1000,900); col(c,SEA2,.9); c.fill(); c.restore()
    for y in(-240,-150,-55): rect(c,-192,y,384,13,WOOD2,0)
    for y in(-150,-55):
        for s in(-1,1):
            e=203 if y==-55 else 192
            if guns:
                rect(c,min(s*(e-95),s*(e+42)),y-46,137,26,'#b98a3c',5); circ(c,s*(e-80),y-14,15,WOOD2,4); circ(c,s*(e-35),y-14,15,WOOD2,4)
    if stones:
        for k in range(5): circ(c,-72+k*36,100-(k%2)*8,19,'#8b959c',4)
    hull(); col(c,WOOD); c.set_line_width(24); c.stroke(); hull(); col(c,NAVY); c.set_line_width(5); c.stroke()
    for y in(-196,-101):
        for s in(-1,1):
            e=192 if y==-196 else 205
            rect(c,s*e-14,y-2,28,34,'#d8a26e',0)
            if guns: rect(c,min(s*(e-30),s*(e+42)),y+0,72,26,'#b98a3c',5)
    if run is not None:
        for k in range(8):
            x=run*62+(-91+k*26); person(c,x,-286,.42,['#2b6cb0',RED,GOLD,'#4a7c59'][k%4],t*14+k,'cap',run_=1)
    c.restore()
def person(c,x,y,s,coat,ph=0,hat=None,run_=0,face=1,arm=0,sad=0):
    "voeten op y"
    c.save(); c.translate(x,y); c.scale(s,s); sw=28*sin(ph)*run_
    for d in(-1,1):
        c.move_to(d*20,-90); c.line_to(d*20+d*sw,0); col(c,NAVY); c.set_line_width(24); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    c.move_to(-46,-80); c.curve_to(-52,-190,-34,-225,0,-225); c.curve_to(34,-225,52,-190,46,-80); c.close_path(); col(c,coat); c.fill_preserve(); col(c,NAVY); c.set_line_width(7); c.stroke()
    for d in(-1,1):
        c.move_to(d*40,-190); a=arm if d>0 else 0; c.line_to(d*(78),-190+70*(1-2*a)+sw*d*.6); col(c,NAVY); c.set_line_width(32); c.stroke_preserve(); col(c,coat); c.set_line_width(20); c.stroke()
    circ(c,0,-275,58,'#f3c49b',7)
    for d in(-1,1): circ(c,d*20,-280,7,NAVY)
    c.set_line_width(6); col(c,NAVY); c.new_sub_path()
    (c.arc(0,-235,16,pi+.4,2*pi-.4) if sad else c.arc(0,-262,18,.4,pi-.4)); c.stroke()
    if hat=='crown': poly(c,[(-50,-318),(-58,-385),(-28,-352),(0,-398),(28,-352),(58,-385),(50,-318)],GOLD,1,7); poly(c,[(-24,-240),(24,-240),(0,-196)],'#c98b3f',1,5)
    if hat=='cap': poly(c,[(-58,-300),(-40,-345),(40,-345),(58,-300)],CREAM,1,6)
    if hat=='adm': poly(c,[(-86,-308),(-40,-345),(0,-378),(40,-345),(86,-308)],NAVY,1,5); circ(c,0,-335,11,GOLD)
    c.restore()
def tag(c,s,x,y,k,size=64,bg=RED,fg='#ffffff'):
    if k<=0: return
    c.save(); c.translate(x,y); c.scale(pop(k),pop(k)); c.select_font_face(FONT,0,cairo.FONT_WEIGHT_BOLD); c.set_font_size(size); w=c.text_extents(s)[4]
    rect(c,-w/2-34,-size*.78,w+68,size*1.5,bg,7); text(c,s,0,size*.3,size,fg); c.restore()
def cam(c,z,x=540,y=800): c.translate(x,y); c.scale(z,z); c.translate(-x,-y)

