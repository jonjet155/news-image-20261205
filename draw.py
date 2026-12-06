#!/usr/bin/env python3
"""Saturday 5 December 2026 - The World in One Day. Original flat vector art in code."""
from PIL import Image, ImageDraw, ImageFont
import math, os

W = H = 1024
CREAM=(247,241,227); NAVY=(16,36,62); INK=(28,34,44); RED=(198,40,40)
CORAL=(232,106,78); MUSTARD=(222,164,38); TEAL=(18,130,130); WHITE=(255,255,252)
GREY=(92,98,108); LINE=(196,186,166); OLIVE=(126,150,92); SEA=(186,216,226)
PINK=(252,232,228); SKY=(168,205,226); SAND=(238,214,160); DARK=(24,32,48)
FD="/usr/share/fonts/truetype/dejavu/"
def F(name,size): return ImageFont.truetype(FD+name, int(round(size)))
def sans(s,b=False): return F("DejaVuSans-Bold.ttf" if b else "DejaVuSans.ttf",s)
def serif(s,b=False): return F("DejaVuSerif-Bold.ttf" if b else "DejaVuSerif.ttf",s)

img=Image.new("RGB",(W,H),CREAM); d=ImageDraw.Draw(img,"RGBA")
overflows=[]
def tw(t,f): return d.textlength(t,font=f)
def wrap(t,f,maxw,maxlines,label):
    words=t.split(); lines=[]; cur=""
    for wd in words:
        trial=(cur+" "+wd).strip()
        if tw(trial,f)<=maxw or not cur: cur=trial
        else: lines.append(cur); cur=wd
    if cur: lines.append(cur)
    if len(lines)>maxlines:
        overflows.append(label); print(f"OVERFLOW {label}: {len(lines)} lines > {maxlines}: {t!r}")
    return lines
def text(x,y,t,f,fill=INK,anchor=None):
    d.text((x,y),t,font=f,fill=fill,anchor=anchor)
def block(x,y,t,f,maxw,maxlines,lh,label,fill=INK):
    lines=wrap(t,f,maxw,maxlines,label)
    for i,ln in enumerate(lines): text(x,y+i*lh,ln,f,fill)
    return y+len(lines)*lh
def card(x,y,w,h,fill=WHITE,outline=LINE,r=7):
    d.rounded_rectangle([x,y,x+w,y+h],r,fill=fill,outline=outline,width=1)
PILL={"CONFIRMED":(24,122,72),"OFFICIAL":(30,90,168),"REPORTED":(176,116,16),"CLAIM":RED}
def pill(right,y,label,small=False):
    f=sans(8 if small else 8.5,True); w=tw(label,f)+14; h=15 if small else 17
    d.rounded_rectangle([right-w,y,right,y+h],h//2,fill=PILL[label])
    text(right-w/2,y+h/2,label,f,WHITE,anchor="mm"); return w
def badge(x,y,label,fill=RED):
    f=sans(9,True); w=tw(label,f)+14
    d.rounded_rectangle([x,y,x+w,y+18],4,fill=fill)
    text(x+w/2,y+9,label,f,WHITE,anchor="mm")
def num_circle(cx,cy,r,n):
    d.ellipse([cx-r,cy-r,cx+r,cy+r],fill=RED,outline=WHITE,width=2)
    text(cx,cy,str(n),sans(12 if r>12 else 10,True),WHITE,anchor="mm")

# ---------- scenes (flat, original) ----------
def clip_scene(x,y,w,h,bg):
    d.rounded_rectangle([x,y,x+w,y+h],7,fill=bg)
    d.rectangle([x,y+h-8,x+w,y+h],fill=bg)
def hero_scene(i,x,y,w,h):
    if i==1:
        clip_scene(x,y,w,h,(20,34,66))
        for sx,sy in [(40,10),(90,18),(150,8),(230,14),(290,9)]:
            d.ellipse([x+sx,y+sy,x+sx+3,y+sy+3],fill=(255,240,180))
        for bx,bh in [(18,26),(48,36),(82,22),(112,32),(150,24),(196,34),(238,24),(272,30)]:
            d.rectangle([x+bx,y+h-bh,x+bx+26,y+h],fill=(10,18,36))
            for wy in range(y+h-bh+5,y+h-4,8):
                d.rectangle([x+bx+5,wy,x+bx+9,wy+4],fill=MUSTARD)
                d.rectangle([x+bx+15,wy,x+bx+19,wy+4],fill=(240,220,150))
        d.line([x+268,y+4,x+196,y+30],fill=CORAL,width=3)
        d.polygon([(x+188,y+34),(x+202,y+24),(x+206,y+36)],fill=(255,190,90))
        d.ellipse([x+176,y+30,x+200,y+46],fill=(255,140,60))
        d.rectangle([x,y+h-7,x+w,y+h],fill=(44,96,130))
        badge(x+34,y+6,"12 KILLED")
    elif i==2:
        clip_scene(x,y,w,h,(250,222,170))
        d.ellipse([x+w-52,y+5,x+w-24,y+33],fill=MUSTARD)
        d.polygon([(x,y+h),(x+70,y+12),(x+140,y+h)],fill=(196,140,88))
        d.polygon([(x+90,y+h),(x+175,y+6),(x+260,y+h)],fill=(170,112,70))
        d.polygon([(x+200,y+h),(x+275,y+16),(x+w,y+h)],fill=(205,152,96))
        d.rectangle([x,y+h-12,x+w,y+h],fill=SAND)
        for tx in (60,120,205):
            d.polygon([(x+tx,y+h-26),(x+tx+18,y+h-42),(x+tx+36,y+h-26)],fill=TEAL)
            d.rectangle([x+tx+14,y+h-26,x+tx+22,y+h-12],fill=DARK)
        d.line([x+255,y+h-12,x+255,y+h-44],fill=DARK,width=3)
        d.line([x+242,y+h-44,x+268,y+h-44],fill=DARK,width=3)
        badge(x+34,y+6,"8 HOSTAGES DEAD")
    else:
        clip_scene(x,y,w,h,SKY)
        d.rectangle([x,y+h-14,x+w,y+h],fill=(110,150,90))
        d.rectangle([x+36,y+16,x+52,y+h-8],fill=(150,120,92))
        d.rectangle([x+w-52,y+16,x+w-36,y+h-8],fill=(150,120,92))
        d.rectangle([x+30,y+8,x+w-30,y+24],fill=NAVY)
        text(x+w/2,y+16,"FORT HOOD · TEXAS",sans(11,True),WHITE,anchor="mm")
        d.line([x+w/2,y+24,x+w/2,y+h-10],fill=DARK,width=3)
        fx=x+w/2+2
        for k in range(4): d.rectangle([fx,y+26+k*4,fx+34,y+30+k*4],fill=RED if k%2==0 else WHITE)
        d.rectangle([fx,y+26,fx+15,y+34],fill=NAVY)
        badge(x+34,y+28,"FIRST SINCE 1961",NAVY)

def small_scene(i,x,y,w,h):
    bgs={4:(150,180,200),5:(250,224,180),6:(190,220,240),7:(170,210,228),8:(252,240,210),
         9:(200,222,200),10:(16,24,52),11:(210,228,210),12:(86,160,86),13:(210,214,220)}
    clip_scene(x,y,w,h,bgs[i]); g=y+h
    if i==4:
        for tx in (28,82,136):
            d.polygon([(x+tx,g-6),(x+tx+20,g-22),(x+tx+40,g-6)],fill=(240,240,235),outline=GREY)
        d.ellipse([x+10,g-9,x+90,g-1],fill=(90,150,190)); d.ellipse([x+105,g-8,x+180,g-1],fill=(90,150,190))
        for rx in range(14,w-8,22): d.line([x+rx,y+3,x+rx-5,y+13],fill=(70,120,170),width=2)
    elif i==5:
        d.rectangle([x,g-8,x+w,g],fill=SAND)
        for hx in (24,66,150): d.rectangle([x+hx,g-20,x+hx+26,g-8],fill=(190,140,90)); d.polygon([(x+hx-3,g-20),(x+hx+13,g-28),(x+hx+29,g-20)],fill=(140,95,60))
        cx,cy=x+105,y+10
        d.line([cx-16,cy,cx+16,cy],fill=DARK,width=3); d.rectangle([cx-6,cy-4,cx+6,cy+5],fill=DARK)
        for px in (cx-16,cx+16): d.ellipse([px-7,cy-3,px+7,cy+1],outline=DARK,width=2)
    elif i==6:
        d.line([x+30,g-4,x+118,y+7],fill=(240,240,240),width=3)
        d.polygon([(x+118,y+3),(x+132,y+10),(x+116,y+14)],fill=RED)
        d.line([x+160,g-4,x+126,y+12],fill=CORAL,width=3)
        d.ellipse([x+116,y+4,x+140,y+24],fill=(255,170,70))
        d.rectangle([x,g-6,x+w,g],fill=SAND)
    elif i==7:
        d.rectangle([x,g-10,x+w,g],fill=(70,140,180))
        d.polygon([(x+35,g-10),(x+48,g-20),(x+150,g-20),(x+162,g-10)],fill=(60,64,72))
        d.rectangle([x+70,g-28,x+128,g-20],fill=RED); d.rectangle([x+136,g-34,x+150,g-20],fill=WHITE)
        d.polygon([(x+92,g-20),(x+100,g-36),(x+108,g-20)],fill=(255,140,50))
    elif i==8:
        for k,c in enumerate([RED,TEAL,MUSTARD,CORAL]):
            dx=x+30+k*42; d.rectangle([dx,g-22,dx+30,g-4],fill=c); d.ellipse([dx,g-26,dx+30,g-18],fill=WHITE,outline=c)
        d.ellipse([x+88,y+2,x+100,y+14],fill=NAVY)
    elif i==9:
        d.rectangle([x,g-8,x+w,g],fill=(120,124,130))
        for k,c in enumerate([WHITE,NAVY,RED]):
            cx=x+22+k*58; d.rounded_rectangle([cx,g-19,cx+46,g-9],4,fill=c)
            d.rectangle([cx+9,g-25,cx+36,g-18],fill=c)
            for wx in (cx+9,cx+34): d.ellipse([wx,g-13,wx+9,g-4],fill=DARK)
        for sx,sy in [(60,6),(120,10),(160,4)]: d.ellipse([x+sx,y+sy,x+sx+7,y+sy+7],fill=GREY)
    elif i==10:
        for sx,sy in [(20,6),(60,16),(150,5),(175,18),(95,4)]:
            d.ellipse([x+sx,y+sy,x+sx+3,y+sy+3],fill=WHITE)
        d.polygon([(x+128,y+8),(x+152,y+4),(x+164,y+16),(x+150,y+27),(x+130,y+24)],fill=(170,150,130))
        d.rectangle([x+52,y+13,x+78,y+21],fill=MUSTARD)
        d.rectangle([x+30,y+10,x+50,y+15],fill=(90,140,200)); d.rectangle([x+80,y+10,x+100,y+15],fill=(90,140,200))
        d.line([x+100,y+17,x+128,y+16],fill=WHITE,width=2)
    elif i==11:
        d.rectangle([x,g-7,x+w,g],fill=(120,124,130))
        d.rounded_rectangle([x+18,g-26,x+104,g-8],4,fill=MUSTARD)
        for wx in range(x+26,x+92,16): d.rectangle([wx,g-23,wx+11,g-15],fill=SKY)
        for wx in (x+30,x+82): d.ellipse([wx,g-13,wx+11,g-2],fill=DARK)
        d.rounded_rectangle([x+122,g-19,x+172,g-8],4,fill=WHITE,outline=GREY)
        d.rectangle([x+134,g-25,x+158,g-18],fill=WHITE,outline=GREY)
        for wx in (x+130,x+154): d.ellipse([wx,g-13,wx+10,g-3],fill=DARK)
    elif i==12:
        for k in range(6): d.rectangle([x+k*w//6,y,x+(k+1)*w//6,g],fill=(96,172,96) if k%2 else (80,156,80))
        d.line([x+w/2,y,x+w/2,g],fill=WHITE,width=2); d.ellipse([x+w/2-13,y+7,x+w/2+13,g-7],outline=WHITE,width=2)
        d.rectangle([x+w-26,y+7,x+w-4,g-7],outline=WHITE,width=2)
        d.ellipse([x+52,g-15,x+65,g-2],fill=WHITE,outline=DARK)
    elif i==13:
        d.rectangle([x,g-10,x+w,g],fill=(90,94,102))
        for rx in range(8,w,26): d.rectangle([x+rx,g-6,x+rx+14,g-4],fill=WHITE)
        d.polygon([(x+34,g-12),(x+80,g-20),(x+128,g-18),(x+158,g-11)],fill=(30,60,160))
        d.rectangle([x+78,g-26,x+104,g-19],fill=(30,60,160)); d.rectangle([x+30,g-24,x+40,g-12],fill=RED)
        for wx in (x+52,x+128): d.ellipse([wx,g-19,wx+17,g-2],fill=DARK); d.ellipse([wx+5,g-14,wx+12,g-7],fill=GREY)

# ---------- masthead ----------
d.rectangle([0,0,W,104],fill=NAVY); d.rectangle([0,104,W,108],fill=MUSTARD)
text(18,8,"THE WORLD IN ONE DAY · EVERY STORY HAPPENED OR WAS FIRST REPORTED SAT 5 DEC 2026 · TIMES UTC",
     sans(11.5,True),(244,196,92))
text(18,26,"Saturday 5 December 2026",serif(46,True),WHITE)
text(18,80,"Russian strikes kill 12 in Ukraine · Pakistan mine siege ends · Fort Hood gunman executed",
     serif(14.5),(238,230,210))
d.rounded_rectangle([838,8,1006,96],7,outline=MUSTARD,width=2)
text(922,14,"34 stories",sans(20,True),WHITE,anchor="ma")
text(922,46,"6 continents + space",sans(11), (238,230,210),anchor="ma")
text(922,64,"12 fields · all dated 5 Dec",sans(11),(238,230,210),anchor="ma")

# ---------- big numbers ----------
text(18,118,"Saturday",sans(13,True),NAVY); text(18,134,"in numbers",sans(13,True),NAVY)
nums=[("12","killed by Russian strikes in Ukraine",RED),("8","hostages killed at a Pakistan mine",RED),
      ("35","civilians killed by drones in Sudan",RED),("570","meningitis cases in Gaza since Oct",TEAL),
      ("1961","last US military execution",NAVY)]
bx=128
for n,lab,c in nums:
    card(bx,112,170,36); d.rectangle([bx,112,bx+5,148],fill=c)
    nf=sans(22,True) if len(n)<=2 else sans(19,True)
    text(bx+11,118,n,nf,c)
    block(bx+11+tw(n,nf)+7,116,lab,sans(9.5),170-18-tw(n,nf)-7,2,11.5,f"num {n}",INK)
    bx+=178

# ---------- timeline ----------
text(18,158,"The day in UTC",sans(11,True),NAVY)
tl=[(3+59/60,"03:59 Tianwen-2 asteroid",TEAL,1),(8,"08:00 Gambia polls open",MUSTARD,-1),
    (12.5,"12:30 Chelsea 3-0 Liverpool",TEAL,1),(14,"14:00 Hadjar F1 pole",RED,-1),
    (17,"17:00 Gambia polls close",MUSTARD,1),(19+17/60,"19:17 Hasan executed",RED,-1)]
x0,x1,ty=150,1000,167
d.line([x0,ty,x1,ty],fill=LINE,width=2)
for hr,lab,c,side in tl:
    px=x0+(x1-x0)*hr/24
    d.ellipse([px-5,ty-5,px+5,ty+5],fill=c,outline=WHITE,width=1)
    ly=ty-16 if side>0 else ty+7
    text(min(max(px,225),935),ly,lab,sans(9.5,True),INK,anchor="ma")

# ---------- hero ----------
hero=[
 (1,"Ukraine · War","Russian strikes kill at least 12 across Ukraine",
  "Missiles hit Kyiv; the Kaniv dam on the Dnipro is shut to traffic.",
  "Kyiv lacks Patriot missiles.","Reuters · Al Jazeera","CONFIRMED",RED),
 (2,"Pakistan · Attack","Pakistan mine siege ends: 8 hostages dead",
  "Troops killed all 7 gunmen; the 8 dead hostages include 3 foreigners.",
  "A big foreign mine is shut.","BBC · Reuters","CONFIRMED",CORAL),
 (3,"United States · Justice","Firing squad executes Fort Hood gunman",
  "Nidal Hasan killed 13 people at the Texas base in 2009.",
  "Army's first since 1961.","Military Times · CBS","CONFIRMED",NAVY)]
for idx,(n,tag,head,deck,why,src,st,acc) in enumerate(hero):
    x=18+idx*333; y=188; w=323; h=192; card(x,y,w,h)
    hero_scene(n,x+1,y+1,w-2,54); num_circle(x+17,y+17,13,n); pill(x+w-8,y+8,st)
    yy=y+60; text(x+12,yy,tag.upper(),sans(9.5,True),acc); yy+=15
    yy=block(x+12,yy,head,serif(19,True),w-24,2,22,f"hero{n} head",NAVY)
    yy=block(x+12,yy+2,deck,sans(11.5),w-24,3,14,f"hero{n} deck",INK)
    d.line([x+12,yy+4,x+w-12,yy+4],fill=LINE,width=1)
    text(x+12,yy+8,"Why it matters",sans(9,True),RED)
    block(x+12+tw("Why it matters",sans(9,True))+8,yy+6,why,sans(10),w-24-tw("Why it matters",sans(9,True))-8,1,12,f"hero{n} why",INK)
    text(x+12,y+h-20,src,sans(9),GREY); pill(x+w-10,y+h-22,st,small=True)

# ---------- small panels ----------
small=[
 (4,"Gaza · Aid","Storms flood Gaza tent camps","WHO: 570 meningitis cases since October.","REPORTED","CAMPS FLOODED"),
 (5,"Sudan · War","Drone strikes kill 35 civilians","Wedding guests among the dead in Kordofan.","CONFIRMED","35 KILLED"),
 (6,"Saudi Arabia · Yemen","Saudis down Houthi missile","It was aimed at Riyadh; a drone was also downed.","OFFICIAL","INTERCEPTED"),
 (7,"Iran · Gulf","Iran says 5 tankers exploded","No ship named; unconfirmed.","CLAIM","IRAN'S CLAIM"),
 (8,"The Gambia · Vote","Gambia votes with marbles","Barrow seeks a third term vs six rivals.","CONFIRMED","MARBLE VOTE"),
 (9,"Venezuela · Politics","Stones thrown at Machado's convoy","Venezuela's opposition leader was unhurt.","CONFIRMED","CONVOY HIT"),
 (10,"China · Space","Tianwen-2 collects asteroid samples","Probe touched Kamo'oalewa, 03:59 UTC.","OFFICIAL","FIRST SAMPLES"),
 (11,"Uganda · Roads","Bus and taxi collide, killing 10","Six more badly hurt in Kassanda district.","CONFIRMED","10 KILLED"),
 (12,"England · Football","Chelsea beat Liverpool 3-0","Liverpool had a man sent off at Stamford Bridge.","CONFIRMED","CHE 3-0 LIV"),
 (13,"Abu Dhabi · F1","Hadjar takes first F1 pole","Red Bull's Hadjar starts the Abu Dhabi finale first.","CONFIRMED","P1 POLE")]
srcs={4:"WHO · AP",5:"Reuters · AP",6:"Saudi SPA",7:"Iran state TV",8:"BBC · AP",9:"Reuters",
      10:"CNSA · Xinhua",11:"AP · Daily Monitor",12:"BBC Sport",13:"F1 · Reuters"}
for idx,(n,tag,head,deck,st,bdg) in enumerate(small):
    x=18+(idx%5)*199; y=386+(idx//5)*128; w=190; h=122; card(x,y,w,h)
    small_scene(n,x+1,y+1,w-2,28); num_circle(x+14,y+14,11,n)
    f=sans(7.5,True); bw=tw(bdg,f)+12
    d.rounded_rectangle([x+w-6-bw,y+5,x+w-6,y+20],3,fill=NAVY)
    text(x+w-6-bw/2,y+12.5,bdg,f,WHITE,anchor="mm")
    yy=y+32; text(x+9,yy,tag.upper(),sans(8.5,True),TEAL); yy+=13
    yy=block(x+9,yy,head,serif(14.5,True),w-18,2,17,f"small{n} head",NAVY)
    block(x+9,yy+1,deck,sans(10.5),w-18,3,12.5,f"small{n} deck",INK)
    text(x+9,y+h-16,srcs[n],sans(8.5),GREY); pill(x+w-8,y+h-19,st,small=True)

# ---------- map ----------
mx,my,mw,mh=18,642,330,249; card(mx,my,mw,mh)
text(mx+12,my+8,"Where it happened",sans(13,True),NAVY)
text(mx+12+tw("Where it happened",sans(13,True))+10,my+11,"pins = story numbers",sans(9.5),GREY)
px0,py0,pw,ph=mx+10,my+30,310,168
d.rectangle([px0,py0,px0+pw,py0+ph],fill=SEA,outline=LINE)
def proj(lon,lat):
    return (px0+(lon+172)/354*pw, py0+(78-lat)/140*ph)
CONT=[
 [(-168,66),(-140,70),(-125,71),(-110,68),(-95,69),(-85,66),(-80,73),(-75,72),(-65,62),(-55,52),(-65,45),(-70,42),(-74,40),(-76,35),(-80,32),(-81,26),(-84,30),(-89,30),(-94,29),(-97,26),(-97,22),(-94,18),(-90,21),(-87,21),(-88,16),(-83,9),(-79,9),(-83,15),(-90,14),(-95,16),(-105,20),(-110,24),(-114,29),(-117,33),(-122,37),(-124,46),(-130,54),(-145,60),(-158,58),(-165,60)],
 [(-58,64),(-52,60),(-44,60),(-32,68),(-22,70),(-25,76),(-40,80),(-55,76),(-58,70)],
 [(-79,9),(-72,12),(-64,10),(-52,5),(-50,0),(-44,-3),(-35,-8),(-39,-13),(-40,-22),(-48,-26),(-52,-33),(-58,-39),(-65,-41),(-65,-45),(-67,-50),(-68,-55),(-71,-54),(-74,-50),(-73,-44),(-73,-37),(-71,-30),(-70,-20),(-70,-18),(-75,-15),(-79,-8),(-80,-4),(-80,1),(-77,4)],
 [(-6,35),(0,36),(10,37),(11,34),(20,32),(30,31),(32,31),(34,28),(35,24),(38,22),(40,15),(43,12),(48,11),(51,12),(48,5),(42,-2),(40,-10),(39,-18),(36,-22),(33,-26),(28,-33),(20,-35),(17,-32),(15,-27),(12,-18),(13,-12),(9,-1),(9,4),(4,6),(-2,5),(-8,5),(-13,8),(-17,15),(-16,21),(-15,27),(-10,31)],
 [(-9,43),(-9,37),(-2,37),(0,39),(3,42),(7,44),(12,44),(14,42),(18,40),(19,42),(23,40),(23,37),(26,38),(28,41),(30,46),(28,55),(30,60),(28,66),(25,71),(18,69),(12,65),(5,61),(5,58),(8,57),(8,54),(3,52),(0,51),(-2,50),(-5,48),(-2,44)],
 [(-5,50),(-3,53),(-5,55),(-3,58),(-1,57),(1,52),(1,51)],
 [(28,48),(30,55),(35,60),(40,65),(50,68),(65,69),(80,73),(100,77),(120,73),(140,72),(160,70),(178,66),(170,60),(158,52),(142,50),(140,40),(135,35),(129,33),(122,31),(120,26),(110,20),(108,12),(104,2),(100,6),(98,10),(94,17),(92,22),(88,22),(85,19),(80,15),(77,8),(73,18),(68,23),(66,25),(61,25),(57,27),(52,28),(48,30),(44,29),(42,36),(36,36),(30,36),(28,41)],
 [(35,28),(38,22),(40,15),(43,12),(48,14),(55,17),(59,22),(55,24),(50,24),(48,30),(44,29),(42,36),(36,36),(34,31)],
 [(129,33),(133,34),(137,35),(140,36),(141,40),(142,44),(140,44),(139,38),(135,34),(131,32)],
 [(113,-22),(114,-28),(115,-34),(118,-35),(124,-33),(130,-32),(134,-33),(136,-35),(140,-38),(145,-38),(150,-37),(153,-32),(153,-27),(151,-24),(149,-20),(146,-19),(143,-15),(142,-11),(141,-13),(142,-17),(136,-15),(136,-12),(132,-11),(130,-13),(126,-14),(122,-17),(118,-20)],
 [(167,-45),(172,-41),(174,-39),(176,-38),(178,-38),(175,-41),(173,-43),(169,-46)],
 [(95,5),(102,-2),(106,-6),(112,-7),(119,-8),(126,-8),(132,-4),(138,-3),(145,-5),(150,-9),(142,-8),(133,-7),(120,-10),(108,-8),(100,0)],
]
for poly in CONT:
    pts=[proj(lon,lat) for lon,lat in poly]
    d.polygon(pts,fill=OLIVE,outline=(70,95,55))
pins=[(1,30.5,50.4),(2,61.7,29.1),(3,-97.8,31.1),(4,34.4,31.5),(5,30,13),(6,45,24),
      (7,56.8,26.8),(8,-15.5,13.4),(9,-66.9,10.5),(10,116,40),(11,32.5,0.3),(12,-0.1,51.5),(13,54.4,24.4)]
shift={2:(12,-10),4:(-7,-6),5:(-4,6),6:(-7,7),7:(8,-1),11:(3,4),13:(0,8)}
for n,lon,lat in pins:
    cx,cy=proj(lon,lat); dx,dy=shift.get(n,(0,0)); cx+=dx; cy+=dy
    d.ellipse([cx-8,cy-8,cx+8,cy+8],fill=RED,outline=WHITE,width=2)
    text(cx,cy,str(n),sans(8 if n<10 else 7,True),WHITE,anchor="mm")
legend=["1 Kyiv · 2 Reko Diq · 3 Texas · 4 Gaza · 5 Sudan",
        "6 Saudi · 7 Hormuz · 8 Gambia · 9 Venezuela · 10 China",
        "11 Uganda · 12 London · 13 Abu Dhabi"]
for i,ln in enumerate(legend): text(mx+12,my+203+i*14,ln,sans(9.5),INK)

# ---------- also on ----------
ax,ay,aw,ah=356,642,650,249; card(ax,ay,aw,ah,fill=NAVY,outline=NAVY)
text(ax+14,ay+9,"Also on Saturday 5 December",sans(13,True),WHITE)
text(ax+14+tw("Also on Saturday 5 December",sans(13,True))+12,ay+11,"21 more · 14-34",sans(11,True),MUSTARD)
also=[("Bolivia","Diesel strike in 6th day","Al Jazeera"),("Zambia","$40 HIV drug, 2 jabs a year","BBC"),
 ("Qatar","MI6 chief warns on AI, Russia","Reuters"),("Hormuz","Tanker hit, 3 hurt","Times of Israel"),
 ("Iran","US jet downed own F-16 — claim","Reuters"),("Russia","Claims 92 drones downed","MoD"),
 ("Lebanon","Hezbollah vows protests","Reuters"),("Qatar","Guterres: Gaza fate 'punishment'","AP"),
 ("Israel","Ties Gaza exit to disarming","AP"),("Belgium","De Wever calls coalition talks","Reuters"),
 ("Tech","AI labs find crypto weak spots","AP"),("India","SpiceJet grounds scheduled flights","PTI"),
 ("Vatican","Pope's concert for the poor","CWR"),("Crypto","Bitcoin at 2024 low","FX Leaders"),
 ("US","Waltz named press secretary","AP"),("US","Mangione 'certainly not a hero'","NPR"),
 ("US","Thousands march for slain chef","AP"),("Myanmar","Monks rally against ICJ case","AP"),
 ("Nauru","HIV tests for Fiji travellers","ABC"),("Afghanistan","Kunar landslide kills 3","Xinhua"),
 ("Fr. Guiana","Human-zoo dead reburied","AP")]
for i,(lead,body,src) in enumerate(also):
    cx=ax+14+(i//11)*326; cy=ay+36+(i%11)*19.5
    text(cx,cy,str(14+i),sans(10.5,True),MUSTARD)
    lx=cx+24; text(lx,cy,lead+":",sans(11,True),WHITE)
    bx2=lx+tw(lead+":",sans(11,True))+5
    full=f"{body} ({src})"
    if bx2+tw(full,sans(11))>cx+318:
        overflows.append(f"also{14+i}"); print(f"OVERFLOW also{14+i}: {full!r} w={bx2+tw(full,sans(11))-cx:.0f}")
    text(bx2,cy,body+" ",sans(11),(238,230,210))
    text(bx2+tw(body+" ",sans(11)),cy,f"({src})",sans(10),(170,180,198))

# ---------- date check ----------
card(18,897,988,40,fill=PINK,outline=RED)
text(30,908,"Date check · not 5 Dec:",sans(11,True),RED)
dc="Fujian tunnel fire 4 Dec · US F-16 crash 4 Dec · Nigeria Plateau 3-4 Dec · Sydney heat 4 Dec · Greek cyberattack 4 Dec · Mauritania boat 1 Dec — left out."
block(30+tw("Date check · not 5 Dec:",sans(11,True))+10,910,dc,sans(9.5),
      988-24-tw("Date check · not 5 Dec:",sans(11,True))-10,2,13,"datecheck",INK)

# ---------- footer ----------
d.rectangle([0,943,W,H],fill=NAVY)
lx=18
for lab,desc in [("CONFIRMED","2+ outlets"),("OFFICIAL","gov't/army"),("REPORTED","one outlet"),("CLAIM","unverified")]:
    w=pill(lx+tw(lab,sans(8.5,True))+14,952,lab)
    text(lx+w+6,954,desc,sans(11),(238,230,210)); lx+=w+6+tw(desc,sans(11))+26
text(18,976,"A record, not a forecast: compiled 6 Dec from 5 Dec reports. All drawings original vector art in code, not photographs. Sources on each card.",
     sans(11),(238,230,210))
text(18,996,"34 stories · 13 mapped · 21 also on · every story dated Saturday 5 December 2026 (UTC).",sans(11),MUSTARD)

out=os.path.join(os.path.dirname(os.path.abspath(__file__)),"entry.png")
img.save(out,optimize=True)
print("saved",out,img.size,os.path.getsize(out),"bytes; overflows:",overflows)
