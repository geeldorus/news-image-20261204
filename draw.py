#!/usr/bin/env python3
"""Code-drawn front page for Friday 4 December 2026 (1024x1024)."""
from PIL import Image, ImageDraw, ImageFont
import math, textwrap

W = H = 1024
PAPER = (247, 242, 231); INK = (24, 28, 38); RED = (178, 34, 42)
NAVY = (23, 52, 92); TEAL = (0, 110, 105); GOLD = (196, 132, 22)
GREY = (92, 96, 104); LINE = (196, 188, 172); WHITE = (255, 255, 255)
REGION = {"AMERICAS": (38, 92, 160), "EUROPE": (92, 62, 150),
          "RUSSIA-UKRAINE": (178, 34, 42), "MIDDLE EAST": (196, 110, 20),
          "ASIA": (0, 128, 110), "OCEANIA": (20, 140, 170),
          "AFRICA": (150, 105, 25), "GLOBAL": (70, 70, 80)}
GRADE = {"OFFICIAL": (20, 110, 60), "CONFIRMED": (23, 80, 140),
         "REPORTED": (170, 105, 15), "CLAIM": (178, 34, 42)}
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
BOLD = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"

def font(path, size):
    return ImageFont.truetype(path, size)

def wrap(draw, text, fnt, width):
    words, lines, cur = text.split(), [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur: lines.append(cur)
            cur = word
    if cur: lines.append(cur)
    return lines

def text_block(draw, xy, text, fnt, fill, width, leading, max_lines=3):
    x, y = xy
    for line in wrap(draw, text, fnt, width)[:max_lines]:
        draw.text((x, y), line, font=fnt, fill=fill); y += leading
    return y

# n, region, grade, source, headline, body, scene, lon, lat
BIG = [
 (1,"MIDDLE EAST","CLAIM","Reuters","Iran says 3 tankers hit Hormuz mines",
  "Guards: 3 oil tankers exploded and burned since Thu night, 2 more turned back. No ships named; Reuters could not verify.","tanker",56.5,26.5),
 (2,"RUSSIA-UKRAINE","OFFICIAL","Kyiv mayor / Ukrinform","Kyiv mourns 13; 71 more drones launched",
  "Flags at half-mast for civilians killed 2-3 Dec. Ukraine says 44 of 71 Russian drones were downed or suppressed.","mourning",30.5,50.4),
 (3,"ASIA","OFFICIAL","Reserve Bank of India","India surprises with 50bp hike to 6.00%",
  "Repo rate up from 5.50% as Oct inflation hit 6.09%, above the 6% ceiling; stance stays calibrated tightening.","bank",72.9,19.1),
 (4,"ASIA","CONFIRMED","Reuters / BBC","Abby Choi killers jailed for life",
  "Hong Kong jury convicts her ex-husband and two former in-laws of the 2023 murder after a 51-day trial.","court",114.2,22.3),
 (5,"GLOBAL","CONFIRMED","Reuters / AP","Bitcoin sinks near $50,600, 2-year low",
  "Down about 15% in two days on AI-encryption fears; ether fell to $1,551, a 20-month low.","bitcoin",-74,40.7),
 (6,"ASIA","CONFIRMED","Reuters","Asian shares reverse: Nikkei -2.7%, Kospi -5%",
  "Tokyo briefly topped 62,000 then closed at 59,944.73; tech led losses as Nvidia fallout spread.","stocks",139.7,35.7),
 (7,"RUSSIA-UKRAINE","OFFICIAL","Reuters / AP","Five dead at Sarov nuclear research centre",
  "Fire at a non-nuclear production site, disclosed Fri. Officials: no fissile material hit, radiation normal.","plant",43.3,54.9),
 (8,"EUROPE","CONFIRMED","Reuters","'Fake transcript' row: envoys summoned",
  "UK envoy in Moscow calls the alleged Burnham-Macron call record fabricated; France summons Russian deputy envoy.","phone",37.6,55.8),
 (9,"ASIA","OFFICIAL","KCNA via Reuters","Kim Jong Un home by train from China",
  "Dawn border crossing ends first North Korean state visit to China in over four decades, Pyongyang says.","train",124.4,40.1),
 (10,"ASIA","CONFIRMED","Reuters","Sara Duterte testifies in impeachment trial",
  "Philippine VP denies hiding P817.87m in unexplained wealth, blames missing documents for asset errors.","podium",121.0,14.6),
 (11,"OCEANIA","CONFIRMED","Reuters","Sydney's first big summer heatwave: 39C",
  "Western suburbs over 40C, total fire bans across greater Sydney; Morawa in WA reached 44.9C.","heat",151.2,-33.9),
 (12,"MIDDLE EAST","OFFICIAL","Formula1.com","Abu Dhabi finale: Verstappen fastest in FP1",
  "1:26.381 at Yas Marina, Leclerc +0.254s, Hamilton +0.292s, ahead of Sunday's title decider.","f1",54.6,24.5),
]

# n, region, grade, source, text, lon, lat
BRIEFS = [
 (13,"AMERICAS","CONFIRMED","AP / Reuters","Nvidia's Huang, grilled by senators, admits chips were smuggled to China, denies knowing sales.",-77,38.9),
 (14,"AMERICAS","OFFICIAL","AP / White House","Trump signs 63 pardons and commutations, incl. 9 Clean Air Act cases.",-77,38.9),
 (15,"AMERICAS","OFFICIAL","Reuters","Trump signs permitting overhaul: 60-day reviews, 150-day suit window; touts Keystone XL.",-77,38.9),
 (16,"AMERICAS","CONFIRMED","Reuters / AP","Kushner sues author and Simon & Schuster over 'Princes and Thieves', seeks hundreds of millions.",-80.1,26.7),
 (17,"AMERICAS","OFFICIAL","US House","Rep. Al Green files impeachment articles over unauthorised Iran war.",-77,38.9),
 (18,"AMERICAS","CONFIRMED","AP","Ex-adviser John Bolton due for sentencing 14:30 UTC; prosecutors seek 5 years.",-76.9,39.0),
 (19,"AMERICAS","CONFIRMED","AP","Venezuela's Gonzalez returns from 2+ years exiled in Spain to crowds demanding elections.",-66.9,10.6),
 (20,"AMERICAS","REPORTED","Reuters","Mercosur leaders meet in Montevideo; Argentina takes rotating presidency.",-56.2,-34.9),
 (21,"RUSSIA-UKRAINE","REPORTED","Suspilne / Kyiv","Ukraine says overnight strikes hit Sverdlov explosives plant and Temryuk port.",44.4,56.3),
 (22,"EUROPE","CONFIRMED","Reuters satellite analysis","Russia expands 5 bases near Finland; new Karelia garrison clears 116 football fields of forest.",34.3,61.8),
 (23,"EUROPE","CONFIRMED","Reuters / BNetzA","German power averages EUR490.98/MWh Fri, peaks EUR741.95 amid cold, low wind.",13.4,52.5),
 (24,"EUROPE","REPORTED","Reuters","ECB research chief urges Europe to shift resources 'at scale' to AI and deep tech.",8.7,50.1),
 (25,"MIDDLE EAST","REPORTED","Al Jazeera","Saudi-led coalition says it intercepted a Houthi cruise missile toward Riyadh, 2nd day running.",46.7,24.6),
 (26,"ASIA","OFFICIAL","Reuters / police","Papua unrest toll rises to 62 dead, 69 hurt, 11,111 displaced, Indonesian police say.",140.7,-2.5),
 (27,"ASIA","CONFIRMED","Reuters / Yonhap","Seoul court cuts ex-president Yoon's drone-case sentence from 30 to 23 years.",127.0,37.6),
 (28,"OCEANIA","OFFICIAL","Reuters / Woolworths","Woolworths discloses breach of database holding ~14m customer records; no card data.",151.2,-33.9),
 (29,"MIDDLE EAST","REPORTED","Xinhua / Reuters","Eisenkot says bloc ready to form Israeli government before 6 Dec deadline.",35.2,31.8),
 (30,"MIDDLE EAST","REPORTED","Xinhua","Hezbollah supporters clash with security forces in Beirut 'Friday of anger' protests.",35.5,33.9),
 (31,"AFRICA","CONFIRMED","Premium Times","Obasanjo backs Obi-Kwankwaso for Nigeria 2027, urges Tinubu and Atiku to quit race.",3.4,7.1),
 (32,"ASIA","REPORTED","Plan International","Nepal floods at 100 days: 63 schools disrupted, 14,500+ children's schooling hit.",85.3,27.9),
 (33,"OCEANIA","OFFICIAL","NSW Government","NSW pledges to end public native-forest logging by July 2030, protect 1.5m+ hectares.",151.2,-33.9),
 (34,"GLOBAL","CONFIRMED","Reuters","Europe slips: STOXX 600 -0.25% after 6 gains; ASML -4.4% on AI-spend worries.",4.9,52.4),
 (35,"GLOBAL","REPORTED","WSJ via Reuters","OpenAI annualised revenue ~$50bn, flat for 2 months and ~20% under target, report says.",-122.4,37.8),
 (36,"GLOBAL","CONFIRMED","Reuters","Gold falls 1.1% to $3,689/oz; dollar at 21-month high ahead of Fed decision.",-0.1,51.5),
 (37,"EUROPE","CONFIRMED","Chess.com","World chess title Game 9 in Geneva: challenger Sindarov leads champion Gukesh 5-3.",6.1,46.2),
]

def scene(d, kind, x, y, w, h):
    """Small code-drawn scene, not an icon: sky, ground, subject."""
    skies = {"tanker":(190,220,235),"mourning":(70,80,105),"bank":(215,232,245),
             "court":(232,224,205),"bitcoin":(38,42,66),"stocks":(200,225,240),
             "plant":(215,205,200),"phone":(225,220,235),"train":(245,220,190),
             "podium":(220,235,225),"heat":(255,214,150),"f1":(190,225,245)}
    d.rectangle([x,y,x+w,y+h], fill=skies.get(kind,(220,220,220)))
    d.rectangle([x,y+h-9,x+w,y+h], fill=(120,125,115))
    cx, cy = x+w//2, y+h//2
    if kind == "tanker":
        d.rectangle([x,y+h-16,x+w,y+h], fill=(35,95,140))
        for i in range(5): d.arc([x+4+i*22,y+h-19,x+24+i*22,y+h-8],0,180,fill=WHITE,width=2)
        d.polygon([(x+14,cy+8),(x+86,cy+8),(x+78,cy+18),(x+22,cy+18)], fill=(60,60,70))
        d.rectangle([x+24,cy-2,x+70,cy+8], fill=(150,60,45))
        d.rectangle([x+72,cy-12,x+82,cy+8], fill=WHITE)
        d.polygon([(cx,cy-22),(cx+7,cy-8),(cx-7,cy-8)], fill=(240,120,30))
        d.ellipse([x+88,cy+12,x+98,cy+22], fill=INK)
        for a in range(0,360,45):
            d.line([x+93,cy+17,x+93+8*math.cos(math.radians(a)),cy+17+8*math.sin(math.radians(a))],fill=INK,width=2)
    elif kind == "mourning":
        for bx,bh in [(8,30),(26,42),(70,36),(86,26)]:
            d.rectangle([x+bx,y+h-9-bh,x+bx+14,y+h-9], fill=(45,52,72))
            for wy in range(3): d.rectangle([x+bx+3,y+h-14-bh+wy*10,x+bx+7,y+h-10-bh+wy*10],fill=(250,220,140))
        d.line([cx,y+6,cx,y+h-9], fill=WHITE, width=2)
        d.rectangle([cx,y+7,cx+22,y+16], fill=(90,140,200))
        d.rectangle([cx,y+16,cx+22,y+20], fill=(240,210,90))
        d.ellipse([cx-4,y+24,cx+4,y+32], fill=(255,180,60))
    elif kind == "bank":
        d.polygon([(x+12,cy-14),(cx,cy-26),(x+w-12,cy-14)], fill=NAVY)
        for i in range(4): d.rectangle([x+18+i*22,cy-12,x+26+i*22,cy+16], fill=WHITE, outline=GREY)
        d.rectangle([x+10,cy+16,x+w-10,cy+21], fill=NAVY)
        for i,r in enumerate([7,9,11]):
            d.ellipse([x+14+i*16,y+6,x+14+i*16+2*r,y+6+2*r], fill=(240,195,70), outline=GOLD)
        d.text((x+18,y+8), "%", font=font(BOLD,12), fill=INK)
    elif kind == "court":
        d.polygon([(x+10,cy-16),(cx,cy-28),(x+w-10,cy-16)], fill=(120,90,55))
        for i in range(4): d.rectangle([x+16+i*24,cy-14,x+24+i*24,cy+18], fill=WHITE, outline=GREY)
        d.line([cx,cy-24,cx,cy+2], fill=INK, width=2)
        d.line([cx-20,cy-18,cx+20,cy-18], fill=INK, width=2)
        for sx in (-20,20):
            d.line([cx+sx,cy-18,cx+sx-8,cy-4],fill=INK); d.line([cx+sx,cy-18,cx+sx+8,cy-4],fill=INK)
            d.arc([cx+sx-9,cy-8,cx+sx+9,cy+4],0,180,fill=GOLD,width=3)
    elif kind == "bitcoin":
        pts=[(x+8,y+14),(x+28,y+10),(x+46,y+18),(x+64,y+16),(x+80,y+34),(x+96,y+44)]
        d.line(pts, fill=(255,90,80), width=3)
        for px,py in pts: d.ellipse([px-3,py-3,px+3,py+3], fill=WHITE)
        d.ellipse([x+12,cy+2,x+44,cy+34], fill=(247,147,26), outline=WHITE, width=2)
        d.text((x+21,cy+7), "B", font=font(BOLD,20), fill=WHITE)
        d.polygon([(x+88,y+40),(x+96,y+50),(x+80,y+50)], fill=(255,90,80))
    elif kind == "stocks":
        for i,bh in enumerate([34,26,40,20,30]):
            d.rectangle([x+8+i*20,y+h-9-bh,x+24+i*20,y+h-9], fill=(70,105,145))
            for wy in range(0,bh-6,9): d.rectangle([x+12+i*20,y+h-15-wy,x+16+i*20,y+h-11-wy],fill=(250,235,170))
        d.line([(x+8,y+12),(x+38,y+8),(x+62,y+20),(x+96,y+38)], fill=RED, width=3)
        d.polygon([(x+96,y+38),(x+86,y+36),(x+92,y+28)], fill=RED)
    elif kind == "plant":
        d.rectangle([x+16,cy+2,x+58,y+h-9], fill=(130,130,135))
        d.polygon([(x+62,y+h-9),(x+70,cy-24),(x+84,cy-24),(x+92,y+h-9)], fill=(165,165,170))
        d.ellipse([x+66,cy-34,x+90,cy-20], fill=(235,235,235))
        d.ellipse([x+76,cy-40,x+98,cy-26], fill=(220,220,220))
        d.polygon([(x+30,cy+2),(x+38,cy-16),(x+46,cy+2)], fill=(240,120,30))
        d.polygon([(x+34,cy+2),(x+38,cy-8),(x+42,cy+2)], fill=(250,200,60))
    elif kind == "phone":
        d.rounded_rectangle([x+16,y+8,x+46,y+h-12],5,fill=INK)
        d.rectangle([x+20,y+14,x+42,y+h-20], fill=(240,240,245))
        for i in range(4): d.line([x+23,y+20+i*8,x+39,y+20+i*8],fill=GREY,width=2)
        d.line([x+14,y+6,x+48,y+h-10], fill=RED, width=4)
        d.line([x+48,y+6,x+14,y+h-10], fill=RED, width=4)
        d.text((x+56,cy-14), "FAKE?", font=font(BOLD,15), fill=RED)
        d.text((x+56,cy+4), "envoy row", font=font(SANS,10), fill=INK)
    elif kind == "train":
        d.rectangle([x,y+h-14,x+w,y+h-11], fill=INK)
        for i in range(0,w,14): d.line([x+i,y+h-11,x+i+6,y+h-5],fill=GREY,width=2)
        d.rounded_rectangle([x+12,cy-8,x+84,cy+14],6,fill=(40,90,60))
        for i in range(4): d.rectangle([x+18+i*16,cy-3,x+29+i*16,cy+6],fill=(250,235,180))
        d.rectangle([x+84,cy-2,x+96,cy+14], fill=(30,70,45))
        d.ellipse([x+86,y+8,x+104,y+24], fill=(255,190,80))
    elif kind == "podium":
        d.rectangle([x+30,cy+6,x+74,y+h-9], fill=(110,75,45))
        d.polygon([(x+26,cy+6),(x+78,cy+6),(x+70,cy+14),(x+34,cy+14)], fill=(140,95,55))
        d.ellipse([cx-9,cy-24,cx+9,cy-6], fill=(235,195,160))
        d.polygon([(cx-13,cy+6),(cx+13,cy+6),(cx+7,cy-8),(cx-7,cy-8)], fill=NAVY)
        d.line([cx+10,cy+4,cx+20,cy-14], fill=INK, width=2)
        d.ellipse([cx+17,cy-19,cx+25,cy-11], fill=INK)
        for i in range(3): d.ellipse([x+10+i*38,y+h-16,x+24+i*38,y+h-4],fill=(60,60,70))
    elif kind == "heat":
        d.ellipse([x+66,y+6,x+98,y+38], fill=(255,165,40), outline=(230,120,20), width=2)
        for a in range(0,360,30):
            d.line([x+82+19*math.cos(math.radians(a)),y+22+19*math.sin(math.radians(a)),
                    x+82+25*math.cos(math.radians(a)),y+22+25*math.sin(math.radians(a))],fill=(230,120,20),width=2)
        for bx,bh in [(8,26),(24,38),(42,30)]:
            d.rectangle([x+bx,y+h-9-bh,x+bx+13,y+h-9], fill=(90,110,130))
        d.rounded_rectangle([x+8,y+8,x+20,y+40],6,fill=WHITE,outline=RED)
        d.rectangle([x+12,y+16,x+16,y+36], fill=RED)
        d.text((x+26,y+44), "39C", font=font(BOLD,13), fill=RED)
    elif kind == "f1":
        d.rectangle([x,y+h-20,x+w,y+h-9], fill=(55,55,60))
        for i in range(6): d.rectangle([x+4+i*18,y+h-16,x+14+i*18,y+h-13],fill=WHITE)
        d.polygon([(x+12,cy+12),(x+38,cy+4),(x+62,cy+2),(x+92,cy+10),(x+94,cy+16),(x+14,cy+16)], fill=RED)
        d.polygon([(x+42,cy+4),(x+52,cy-8),(x+64,cy-8),(x+68,cy+3)], fill=INK)
        d.rectangle([x+8,cy-4,x+16,cy+10], fill=INK)
        for wx in (28,76):
            d.ellipse([x+wx,cy+10,x+wx+16,cy+26], fill=INK); d.ellipse([x+wx+5,cy+15,x+wx+11,cy+21], fill=GREY)
        for i in range(4): d.rectangle([x+8+i*12,y+6,x+14+i*12,y+12],fill=INK if i%2 else WHITE)

LAND = [
 [(-168,66),(-140,70),(-125,72),(-110,68),(-95,70),(-85,66),(-80,73),(-70,62),(-60,52),(-65,45),(-70,42),(-74,39),(-76,35),(-80,32),(-81,26),(-84,30),(-89,29),(-94,29),(-97,26),(-97,22),(-94,18),(-90,21),(-87,21),(-88,16),(-83,9),(-79,9),(-77,7),(-80,8),(-86,13),(-92,15),(-97,16),(-102,18),(-105,20),(-110,24),(-114,29),(-117,33),(-122,37),(-124,46),(-130,55),(-150,60),(-165,60)],
 [(-77,7),(-72,12),(-64,10),(-52,5),(-44,-3),(-35,-8),(-39,-15),(-40,-22),(-48,-28),(-52,-33),(-58,-39),(-62,-41),(-65,-45),(-68,-50),(-68,-55),(-71,-54),(-74,-50),(-73,-44),(-72,-37),(-70,-30),(-70,-20),(-75,-15),(-79,-8),(-80,-4),(-77,4)],
 [(-17,15),(-10,31),(0,36),(10,37),(20,32),(30,31),(33,27),(35,24),(38,20),(40,15),(43,12),(48,11),(51,12),(48,5),(42,-2),(40,-10),(36,-20),(33,-26),(28,-33),(20,-35),(17,-32),(15,-27),(13,-18),(12,-10),(9,-1),(9,4),(4,6),(-3,5),(-8,5),(-13,8),(-17,12)],
 [(-9,43),(-2,49),(0,51),(5,53),(8,55),(8,57),(12,56),(18,56),(21,60),(25,60),(30,60),(28,66),(32,70),(45,68),(60,69),(75,72),(90,75),(105,77),(120,73),(135,72),(150,70),(165,69),(178,66),(170,60),(158,52),(142,50),(141,45),(135,35),(129,33),(122,31),(120,25),(110,20),(108,12),(104,8),(100,6),(98,10),(94,17),(91,22),(88,22),(85,19),(80,15),(77,8),(72,20),(66,25),(61,25),(57,27),(52,26),(50,29),(48,30),(43,12),(39,21),(35,29),(36,36),(30,36),(27,37),(22,37),(19,40),(15,38),(12,44),(7,44),(3,43),(-2,37),(-9,37),(-9,43)],
 [(113,-22),(114,-28),(115,-34),(118,-35),(124,-33),(130,-32),(136,-35),(140,-38),(145,-38),(150,-37),(153,-32),(153,-27),(151,-24),(149,-20),(146,-19),(143,-15),(142,-11),(141,-17),(140,-18),(136,-15),(136,-12),(132,-11),(130,-13),(126,-14),(122,-17),(118,-20),(114,-22)],
]

def draw_map(d, x, y, w, h, stories):
    d.rectangle([x,y,x+w,y+h], fill=(205,226,238), outline=LINE)
    def proj(lon, lat):
        return (x + (lon+180)/360*w, y + (82-lat)/140*h)
    for poly in LAND:
        d.polygon([proj(lon,lat) for lon,lat in poly], fill=(238,230,205), outline=(150,145,125))
    for n, region, lon, lat in stories:
        px, py = proj(lon, lat)
        px += ((n*7) % 13) - 6; py += ((n*5) % 9) - 4
        px = max(x+7, min(x+w-7, px)); py = max(y+7, min(y+h-7, py))
        r = 7 if n <= 12 else 6
        d.ellipse([px-r,py-r,px+r,py+r], fill=REGION[region], outline=WHITE, width=1)
        fnt = font(BOLD, 8 if n < 10 else 7)
        tw = d.textlength(str(n), font=fnt)
        d.text((px-tw/2, py-5), str(n), font=fnt, fill=WHITE)

def chip(d, x, y, label, colour):
    fnt = font(BOLD, 8); tw = d.textlength(label, font=fnt)
    d.rounded_rectangle([x,y,x+tw+8,y+12],3,fill=colour)
    d.text((x+4,y+1), label, font=fnt, fill=WHITE)
    return x+tw+12

def main():
    img = Image.new("RGB", (W,H), PAPER); d = ImageDraw.Draw(img)
    d.rectangle([0,0,W,6], fill=RED)
    # Masthead
    d.text((18,12), "THE WORLD IN ONE DAY", font=font(SERIF,40), fill=INK)
    d.text((640,16), "FRIDAY", font=font(BOLD,15), fill=RED)
    d.text((640,34), "4 DECEMBER 2026", font=font(SERIF,24), fill=INK)
    d.text((18,58), "37 dated stories  -  12 illustrated  -  25 briefs  -  8 regions  -  map pins = story numbers  -  UTC timeline  -  date-check audit",
           font=font(BOLD,12), fill=NAVY)
    d.line([18,78,1006,78], fill=INK, width=3); d.line([18,82,1006,82], fill=RED, width=1)
    # Number strip
    numbers = [("3","tankers claimed hit\nin Hormuz (Iran)"),("6.00%","India repo rate\nafter 50bp hike"),
               ("$50,586","bitcoin, lowest\nsince Aug 2024"),("71","Russian drones\nlaunched at Ukraine"),
               ("39C","Sydney heatwave;\n44.9C at Morawa"),("14m","Woolworths records\nin disclosed breach")]
    nx = 18
    for value, label in numbers:
        d.text((nx,88), value, font=font(SERIF,21), fill=RED)
        for i, part in enumerate(label.split("\n")):
            d.text((nx,112+i*11), part, font=font(SANS,9), fill=GREY)
        nx += 166
        if nx < 1000: d.line([nx-10,90,nx-10,132], fill=LINE)
    # Map + region counts
    stories = [(b[0],b[1],b[7],b[8]) for b in BIG] + [(b[0],b[1],b[5],b[6]) for b in BRIEFS]
    draw_map(d, 18, 140, 720, 128, stories)
    d.text((748,140), "WHERE IT HAPPENED", font=font(BOLD,12), fill=INK)
    counts = {}
    for _, region, _, _ in stories: counts[region] = counts.get(region,0)+1
    ry = 160
    for region in ["AMERICAS","EUROPE","RUSSIA-UKRAINE","MIDDLE EAST","ASIA","OCEANIA","AFRICA","GLOBAL"]:
        d.ellipse([748,ry+2,758,ry+12], fill=REGION[region])
        d.text((764,ry), f"{region}  {counts.get(region,0)}", font=font(BOLD,10), fill=INK); ry += 13
    # Big stories: 3 x 4
    top = 274; colw = 329; rowh = 108
    for i, (n, region, grade, source, head, body, kind, lon, lat) in enumerate(BIG):
        x = 18 + (i%3)*colw; y = top + (i//3)*rowh
        d.line([x,y,x+colw-10,y], fill=LINE)
        scene(d, kind, x, y+6, 104, 62)
        d.ellipse([x+2,y+8,x+20,y+26], fill=REGION[region], outline=WHITE)
        d.text((x+11-d.textlength(str(n),font=font(BOLD,10))/2, y+11), str(n), font=font(BOLD,10), fill=WHITE)
        hx = x+112
        hy = text_block(d, (hx,y+4), head, font(BOLD,14), INK, colw-122, 16, 3)
        text_block(d, (x,y+72), body, font(SANS,10.5) if False else font(SANS,11), (45,48,55), colw-12, 13, 2)
        cx = chip(d, hx, y+56, grade, GRADE[grade])
        d.text((cx,y+57), source, font=font(SANS,9), fill=GREY)
    # Briefs: 3 columns
    by = top + 4*rowh + 4
    d.rectangle([18,by,1006,by+18], fill=NAVY)
    d.text((24,by+2), "THE DAY IN BRIEF  -  25 MORE DATED STORIES (13-37)", font=font(BOLD,12), fill=WHITE)
    by += 22
    per_col = 9
    for i, (n, region, grade, source, txt, lon, lat) in enumerate(BRIEFS):
        x = 18 + (i//per_col)*colw; y = by + (i%per_col)*20
        d.ellipse([x,y+1,x+16,y+17], fill=REGION[region])
        d.text((x+8-d.textlength(str(n),font=font(BOLD,8))/2, y+4), str(n), font=font(BOLD,8), fill=WHITE)
        line = f"{txt} [{grade} - {source}]"
        lines = wrap(d, line, font(SANS,10), colw-34)[:2]
        for j, part in enumerate(lines):
            d.text((x+20,y+j*10), part, font=font(SANS,10), fill=(40,43,50))
    # Timeline
    ty = by + 9*20 + 4
    d.text((18,ty), "UTC TIMELINE", font=font(BOLD,11), fill=RED)
    d.line([118,ty+8,1006,ty+8], fill=INK, width=2)
    events = [("01:03","Sydney heat"),("02:16","Duterte testifies"),("04:00","Abby Choi verdict"),
              ("04:30","India hike"),("05:59","71 drones"),("06:01","Sarov disclosed"),
              ("09:25","Hormuz claim"),("09:30","F1 FP1"),("14:00","Chess G9"),("14:30","Bolton due")]
    for i,(when,label) in enumerate(events):
        ex = 128 + i*92
        d.ellipse([ex,ty+4,ex+8,ty+12], fill=RED)
        d.text((ex-8,ty+15), when, font=font(BOLD,9), fill=INK)
        d.text((ex-8,ty+26), label, font=font(SANS,8), fill=GREY)
    # Footer: HOW SURE + DATE CHECK
    fy = ty + 42
    d.line([18,fy,1006,fy], fill=INK, width=2)
    d.text((18,fy+5), "HOW SURE:", font=font(BOLD,10), fill=INK)
    legend = [("OFFICIAL","authority/court/company said it"),("CONFIRMED","wire/major outlets verified"),
              ("REPORTED","credible report, details thin"),("CLAIM","one side's word, unverified")]
    lx = 88
    for grade, meaning in legend:
        lx = chip(d, lx, fy+5, grade, GRADE[grade])
        d.text((lx,fy+6), meaning, font=font(SANS,9), fill=GREY)
        lx += d.textlength(meaning, font=font(SANS,9)) + 14
    d.text((18,fy+24), "DATE CHECK - excluded as not 4 Dec: Gaza 500-troop plan (3 Dec) - UN Horn of Africa $2.8bn appeal (2 Dec) - Indonesia $200bn rare earths (3 Dec) -",
           font=font(BOLD,10), fill=RED)
    d.text((18,fy+38), "COP31 collapse (22 Nov) - EU Commission outage (3 Dec) - Supreme Court AR-15 argument (2 Dec) - Chiefs 17-10 Rams & Klay Thompson record (3 Dec US).",
           font=font(BOLD,10), fill=RED)
    img.save("entry.png", optimize=True)
    print("wrote entry.png", img.size)

if __name__ == "__main__":
    main()
