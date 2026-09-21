#!/usr/bin/env python3
"""Generate Spark Quest UI mockups 31–100 (1080x1920 pastel phone frames)."""
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path

OUT = Path("/workspace/spark-quest-android/screenshots")
OUT.mkdir(parents=True, exist_ok=True)
W, H = 1080, 1920

PINK=(255,182,193); LAV=(230,230,250); SKY=(176,224,230); YEL=(255,250,205)
PEACH=(255,218,193); MINT=(181,234,215); BG1=(255,240,247); WHITE=(255,255,248)
TEXT=(74,63,85); MUTED=(122,111,138); ACCENT=(255,126,182); PURPLE=(195,166,255)
BLUE=(126,200,227); GOLD=(255,213,106); CORAL=(255,154,162); GREEN=(125,206,160)
PASTELS=[PINK,LAV,SKY,YEL,MINT,PEACH,GOLD,PURPLE,BLUE,CORAL]
LOCKED=(232,224,236)

def font(size, bold=False):
    p=("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold
       else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf")
    try: return ImageFont.truetype(p, size)
    except Exception: return ImageFont.load_default()

def gradient_bg():
    img=Image.new("RGB",(W,H),BG1); d=ImageDraw.Draw(img)
    for y in range(H):
        t=y/H
        r=int(BG1[0]*(1-t)+LAV[0]*t*0.5+SKY[0]*t*0.3)
        g=int(BG1[1]*(1-t)+LAV[1]*t*0.5+SKY[1]*t*0.3)
        b=int(BG1[2]*(1-t)+LAV[2]*t*0.5+SKY[2]*t*0.3)
        d.line([(0,y),(W,y)],fill=(min(255,r),min(255,g),min(255,b)))
    return img,d

def card(d,xy,wh,fill=WHITE):
    x,y=xy; w,h=wh
    d.rounded_rectangle([x,y,x+w,y+h],radius=40,fill=fill)

def button(d,xy,wh,text,color=ACCENT):
    x,y=xy; w,h=wh
    d.rounded_rectangle([x,y,x+w,y+h],radius=28,fill=color)
    f=font(36,True); bb=d.textbbox((0,0),text,font=f)
    tw,th=bb[2]-bb[0],bb[3]-bb[1]
    d.text((x+(w-tw)//2,y+(h-th)//2-2),text,fill=WHITE,font=f)

def chip(d,xy,text,color=LAV):
    f=font(28,True); bb=d.textbbox((0,0),text,font=f)
    tw,th=bb[2]-bb[0],bb[3]-bb[1]
    px,py=28,16; x,y=xy
    d.rounded_rectangle([x,y,x+tw+px*2,y+th+py*2],radius=40,fill=color)
    d.text((x+px,y+py),text,fill=TEXT,font=f)

def top_bar(d,title,score="⭐ 210 pts"):
    d.text((80,120),"← Back",fill=ACCENT,font=font(32,True))
    d.text((W//2,140),title,fill=TEXT,font=font(36,True),anchor="mm")
    chip(d,(W-300,105),score,YEL)

def progress(d,frac=0.4):
    d.rounded_rectangle([80,200,W-80,230],radius=8,fill=LAV)
    d.rounded_rectangle([80,200,80+int((W-160)*frac),230],radius=8,fill=ACCENT)

def field(d,y,text,muted=False):
    d.rounded_rectangle([120,y,W-120,y+100],radius=24,outline=PINK,width=3,fill=(255,255,255))
    d.text((150,y+30),text,fill=MUTED if muted else TEXT,font=font(34))

def monogram(d,cx,cy,letters,fill):
    s=140
    d.rounded_rectangle([cx-s,cy-s,cx+s,cy+s],radius=40,fill=fill)
    d.rounded_rectangle([cx-s,cy-s,cx+s,cy+s],radius=40,outline=WHITE,width=6)
    d.text((cx,cy),letters,fill=TEXT,font=font(90,True),anchor="mm")

def chrome(img):
    dr=ImageDraw.Draw(img)
    dr.text((60,40),"9:41",fill=TEXT,font=font(28,True))
    dr.text((W-200,40),"100%",fill=TEXT,font=font(28))
    return img

def save(img,name):
    chrome(img)
    img.save(OUT/name,"PNG",optimize=True)
    return name

# ---- screen builders ----

def type_q(title, lines, answer, hint=None, feedback=None, qn="Question 1 of 3",
           frac=0.33, score="⭐ 210 pts", muted_field=False):
    img,d=gradient_bg(); top_bar(d,title,score); progress(d,frac)
    card(d,(80,280),(W-160,820))
    d.text((120,320),qn,fill=MUTED,font=font(28))
    y=400
    for line in lines:
        d.text((120,y),line,fill=TEXT,font=font(36,True)); y+=55
    field(d,y+30,answer or "Type your answer", muted=muted_field or not answer)
    y2=y+160
    if hint:
        d.text((120,y2),hint,fill=PURPLE,font=font(28)); y2+=55
    if feedback:
        col=GREEN if any(feedback.startswith(s) for s in ("Nice","Yes","Correct","Match","You")) else CORAL
        d.text((120,y2),feedback,fill=col,font=font(30,True)); y2+=55
    button(d,(120,min(y2+10,980)),(W-240,100),"Check Answer ✓")
    d.text((W//2,1140),"💡 Hint (−5)          ⏭️ Skip (−15)",fill=PURPLE,font=font(28),anchor="mm")
    return img

def logo_q(title, mono, category, answer="", feedback=None, fill=PINK, qn="Question 2 of 4", score="⭐ 210 pts"):
    img,d=gradient_bg(); top_bar(d,title,score); progress(d,0.5)
    card(d,(80,270),(W-160,920))
    d.text((120,310),qn,fill=MUTED,font=font(28))
    d.text((120,370),"Which brand is this?",fill=TEXT,font=font(40,True))
    monogram(d,W//2,600,mono,fill)
    d.text((W//2,780),f"Category: {category}",fill=MUTED,font=font(30),anchor="mm")
    field(d,830,answer or "Type your answer", muted=not answer)
    if feedback:
        col=GREEN if "Nice" in feedback or "🌟" in feedback else CORAL
        d.text((120,960),feedback,fill=col,font=font(30,True))
    button(d,(120,1020),(W-240,100),"Check Answer ✓")
    return img

def travel_q(city, nick, prompt, answer, tip):
    img,d=gradient_bg(); top_bar(d,"Travel Memories"); progress(d,0.45)
    card(d,(80,270),(W-160,880))
    d.text((120,320),f"✈️ {city}",fill=PURPLE,font=font(48,True))
    d.text((120,400),nick,fill=MUTED,font=font(32))
    # wrap prompt if long
    d.text((120,500),prompt,fill=TEXT,font=font(34,True))
    field(d,600,answer)
    d.text((120,740),tip,fill=PURPLE,font=font(28))
    button(d,(120,860),(W-240,100),"Check Answer ✓")
    return img

def world_q(fact_lines, answer, hint):
    img,d=gradient_bg(); top_bar(d,"World Wanderer"); progress(d,0.55)
    card(d,(80,270),(W-160,800))
    d.text((120,320),"Which city?",fill=MUTED,font=font(28))
    y=400
    for line in fact_lines:
        d.text((120,y),line,fill=TEXT,font=font(36,True)); y+=55
    field(d,y+30,answer)
    d.text((120,y+160),hint,fill=PURPLE,font=font(28))
    button(d,(120,y+230),(W-240,100),"Check Answer ✓")
    return img

def capital_q(state, answer, feedback=None):
    return type_q("Capital Quest",[f"What is the capital of",f"{state}?"],answer,
                  hint=f"💡 It starts with '{answer[0]}'…",feedback=feedback,
                  qn="Question 2 of 3",frac=0.66)

def usa_q(city, answer):
    return type_q("USA City Scout",[f"Which state is {city} in?","(abbreviation OK)"],answer,
                  hint="💡 Think about the region.",qn="Question 1 of 3",frac=0.33)

def geo_q(emoji, prompt, answer, hint):
    img,d=gradient_bg(); top_bar(d,"Shape Explorer"); progress(d,0.5)
    card(d,(80,270),(W-160,780))
    d.text((W//2,400),emoji,font=font(110),anchor="mm")
    d.text((120,520),prompt,fill=TEXT,font=font(36,True))
    field(d,620,answer)
    d.text((120,760),hint,fill=PURPLE,font=font(28))
    button(d,(120,860),(W-240,100),"Check Answer ✓")
    return img

def ttt(title, status, board, finished=False, win_btn=False):
    img,d=gradient_bg(); top_bar(d,title)
    d.text((W//2,240),status,fill=TEXT,font=font(34,True),anchor="mm")
    for r in range(3):
        for c in range(3):
            x0=150+c*260; y0=360+r*260
            d.rounded_rectangle([x0,y0,x0+230,y0+230],radius=28,fill=WHITE,outline=LAV,width=4)
            if board[r][c]:
                d.text((x0+115,y0+115),board[r][c],font=font(72),anchor="mm")
    if finished:
        if win_btn: button(d,(140,1200),(W-280,100),"Collect Points!")
        button(d,(140,1330 if win_btn else 1200),(W-280,100),"Play Again",PURPLE)
    return img

def jigsaw(title, order, emoji="🦄", solved=False, empty_at=None):
    img,d=gradient_bg(); top_bar(d,title)
    msg="Puzzle solved! 🌈" if solved else f"Slide the tiles! {emoji}"
    d.text((W//2,230),msg,fill=GREEN if solved else MUTED,font=font(32,True),anchor="mm")
    for i,idx in enumerate(order):
        if empty_at is not None and i==empty_at: continue
        if idx is None: continue
        r,c=i//3,i%3
        x0=180+c*240; y0=340+r*240
        d.rounded_rectangle([x0,y0,x0+220,y0+220],radius=24,fill=PASTELS[idx%len(PASTELS)])
        d.text((x0+110,y0+110),emoji,font=font(56),anchor="mm")
    if solved: button(d,(140,1120),(W-280,110),"Collect Stars!")
    else: d.text((W//2,1120),"💡 Hint (−5)          ⏭️ Skip (−15)",fill=PURPLE,font=font(28),anchor="mm")
    return img

def match_screen(title, pairs, matched=None, selected=None, msg="Tap a state, then its capital!", done=False):
    matched=matched or set()
    img,d=gradient_bg(); top_bar(d,title)
    d.text((W//2,230),msg,fill=MUTED,font=font(30),anchor="mm")
    # shuffle right visually by rotating
    rights=[p[1] for p in pairs]
    rights=rights[1:]+rights[:1]
    for i,(s,_) in enumerate(pairs):
        y=300+i*150
        is_done=s in matched
        is_sel=(selected==s)
        lcol=MINT if is_done else ((255,190,210) if is_sel else PINK)
        d.rounded_rectangle([60,y,500,y+120],radius=20,fill=lcol)
        d.text((280,y+60),s,fill=TEXT,font=font(32,True),anchor="mm")
        # map right label
        rc=rights[i]
        # if original pair matched, show green on matching capital too
        r_done = any(p[1]==rc and p[0] in matched for p in pairs)
        d.rounded_rectangle([580,y,1020,y+120],radius=20,fill=MINT if r_done else SKY)
        d.text((800,y+60),rc,fill=TEXT,font=font(32,True),anchor="mm")
    if done or len(matched)==len(pairs):
        button(d,(140,1000),(W-280,110),"Level Complete! 🎉")
    return img

def level_map(title, start_id, done_count, unlocked_extra=3, score=None):
    img,d=gradient_bg()
    d.text((80,120),"← Back",fill=ACCENT,font=font(32,True))
    d.text((W//2,140),title,fill=TEXT,font=font(44,True),anchor="mm")
    chip(d,(W-300,105),score or f"⭐ {80+done_count*12} pts",YEL)
    labels=["Math Warm-Up","Capital Quest","Logo Detective","USA City Scout",
            "Match Magic","Shape Explorer","Travel Memories","World Wanderer",
            "Puzzle Pieces","Fraction Fun","Decimal Dash","Percent Power"]
    for i in range(12):
        col,row=i%3,i//3
        x=70+col*330; y=260+row*280
        lid=start_id+i
        if i<done_count: bg,label=MINT,"★"
        elif i<done_count+unlocked_extra: bg,label=PINK,str(lid)
        else: bg,label=LOCKED,str(lid)
        d.rounded_rectangle([x,y,x+300,y+240],radius=30,fill=bg)
        d.ellipse([x+110,y+30,x+190,y+110],fill=(255,255,255))
        d.text((x+150,y+70),label,fill=TEXT,font=font(32,True),anchor="mm")
        t=labels[i%len(labels)]; words=t.split()
        d.text((x+150,y+150)," ".join(words[:2]),fill=TEXT,font=font(24),anchor="mm")
        d.text((x+150,y+195)," ".join(words[2:]) or f"#{lid}",fill=TEXT,font=font(24),anchor="mm")
    return img

def logo_gallery(page, brands):
    img,d=gradient_bg()
    d.text((W//2,140),f"Logo Gallery · p{page}",fill=TEXT,font=font(40,True),anchor="mm")
    for i,(m,fill) in enumerate(brands):
        r,c=i//3,i%3
        x0=90+c*320; y0=260+r*360
        d.rounded_rectangle([x0,y0,x0+280,y0+280],radius=40,fill=fill)
        d.text((x0+140,y0+140),m,fill=TEXT,font=font(64,True),anchor="mm")
    return img

def home(name, score, done, level):
    img,d=gradient_bg()
    d.text((W//2,160),"✨ Spark Quest",fill=ACCENT,font=font(56,True),anchor="mm")
    d.text((W//2,250),f"Hi {name}! Ready for an adventure?",fill=TEXT,font=font(34),anchor="mm")
    card(d,(80,320),(W-160,160))
    chip(d,(110,370),f"⭐ {score} pts",YEL)
    chip(d,(400,370),f"✅ {done}/66",MINT)
    chip(d,(680,370),f"📍 Level {level}",SKY)
    button(d,(80,540),(W-160,110),"Continue Adventure ▶",ACCENT)
    button(d,(80,680),(W-160,110),"Level Map 🗺️",PURPLE)
    button(d,(80,820),(W-160,110),"Tic-Tac-Toe vs Spark AI 🤖",BLUE)
    button(d,(80,960),(W-160,110),"Tic-Tac-Toe 2 Players 👯",GOLD)
    return img

def celebrate(title, subtitle, emoji="🌟"):
    img,d=gradient_bg()
    d.text((W//2,360),emoji,font=font(130),anchor="mm")
    card(d,(80,560),(W-160,520))
    d.text((W//2,640),title,fill=TEXT,font=font(48,True),anchor="mm")
    d.text((W//2,740),subtitle,fill=MUTED,font=font(32),anchor="mm")
    button(d,(140,880),(W-280,120),"Continue")
    return img

# ===================== 70 screens: 31–100 =====================

SCREENS = []

def add(name, fn):
    SCREENS.append((name, fn))

# 31–40 math
add("31_fractions_add.png", lambda: type_q("Fraction Fun 2",["What is 2/5 + 1/5?","(as a fraction a/b)"],"3/5","💡 Same denominator — add tops!",qn="Question 1 of 3",frac=0.2))
add("32_fractions_decimal.png", lambda: type_q("Fraction Fun 2",["What is 3/4 as a decimal","rounded to 2 places?"],"0.75","💡 Divide 3 by 4.",qn="Question 2 of 3",frac=0.55))
add("33_decimals_add.png", lambda: type_q("Decimal Dash 2",["2.5 + 3.7 = ?"],"6.2","💡 Line up the decimal points.",qn="Question 1 of 3",frac=0.25))
add("34_ratios.png", lambda: type_q("Ratio Rally 1",["If the ratio is 2:3,","what is 8:? (second number)"],"12","💡 Multiply both parts by 4.",qn="Question 1 of 3",frac=0.3))
add("35_order_ops.png", lambda: type_q("Order of Ops 2",["7 + 2 × 6 = ?"],"19","💡 Multiply before you add!",feedback="Nice work! 🌟",qn="Question 3 of 3",frac=0.9))
add("36_perimeter.png", lambda: type_q("Perimeter Pro 1",["Perimeter of a 5×8","rectangle?"],"26","💡 Perimeter = 2 × (L + W).",qn="Question 2 of 3",frac=0.6))
add("37_word_problem.png", lambda: type_q("Word Problems 1",["Leo has 4 boxes with 9","crayons each. How many","crayons total?"],"36","💡 Multiply boxes × crayons.",qn="Question 1 of 3",frac=0.2))
add("38_percent_50.png", lambda: type_q("Percent Power 2",["What is 50% of 64?"],"32","💡 50% means half!",qn="Question 2 of 3",frac=0.55))
add("39_multiply.png", lambda: type_q("Math Warm-Up 4",["8 × 7 = ?"],"56","💡 Think of 8 groups of 7.",feedback="Nice work! 🌟",qn="Question 2 of 3",frac=0.66))
add("40_divide.png", lambda: type_q("Math Warm-Up 5",["72 ÷ 8 = ?"],"9","💡 How many groups of 8 fit?",qn="Question 1 of 3",frac=0.25))

# 41–50 logos
for name,mono,cat,ans,fill in [
    ("41_logo_google.png","GO","tech","Google",PINK),
    ("42_logo_starbucks.png","ST","food","Starbucks",MINT),
    ("43_logo_lego.png","LE","toys","LEGO",YEL),
    ("44_logo_disney.png","DI","media","Disney",LAV),
    ("45_logo_nike.png","NI","sports","Nike",SKY),
    ("46_logo_target.png","TA","retail","Target",CORAL),
    ("47_logo_spotify.png","SP","media","Spotify",MINT),
    ("48_logo_tesla.png","TE","auto","Tesla",PEACH),
    ("49_logo_netflix.png","NE","media","Netflix",(255,180,190)),
    ("50_logo_duolingo.png","DU","edu","Duolingo",GOLD),
]:
    add(name, lambda m=mono,c=cat,a=ans,f=fill: logo_q("Logo Detective",m,c,a,"Nice work! 🌟",f))

# 51–58 capitals
for name,state,cap,fb in [
    ("51_capital_texas.png","Texas","Austin",None),
    ("52_capital_florida.png","Florida","Tallahassee",None),
    ("53_capital_hawaii.png","Hawaii","Honolulu",None),
    ("54_capital_alaska.png","Alaska","Juneau",None),
    ("55_capital_illinois.png","Illinois","Springfield",None),
    ("56_capital_massachusetts.png","Massachusetts","Boston","Nice work! 🌟"),
    ("57_capital_colorado.png","Colorado","Denver",None),
    ("58_capital_georgia.png","Georgia","Atlanta",None),
]:
    add(name, lambda s=state,c=cap,f=fb: capital_q(s,c,f))

# 59–64 USA
for name,city,st in [
    ("59_usa_chicago.png","Chicago","IL"),
    ("60_usa_miami.png","Miami","FL"),
    ("61_usa_seattle.png","Seattle","WA"),
    ("62_usa_boston.png","Boston","MA"),
    ("63_usa_denver.png","Denver","CO"),
    ("64_usa_phoenix.png","Phoenix","AZ"),
]:
    add(name, lambda c=city,s=st: usa_q(c,s))

# 65–72 world
for name,lines,ans,hint in [
    ("65_world_tokyo.png",["The largest metro area in","the world with over 37","million people."],"Tokyo","💡 It's in Japan."),
    ("66_world_cairo.png",["Near the ancient Pyramids","of Giza, one of the Seven","Wonders."],"Cairo","💡 It's in Egypt."),
    ("67_world_sydney.png",["Famous for its Opera House","and Harbour Bridge."],"Sydney","💡 It's in Australia."),
    ("68_world_dubai.png",["Home to the Burj Khalifa,","the world's tallest building."],"Dubai","💡 It's in the UAE."),
    ("69_world_rome.png",["The Eternal City with the","Colosseum and ancient ruins."],"Rome","💡 It's in Italy."),
    ("70_world_seoul.png",["A high-tech capital with","ancient palaces and K-pop."],"Seoul","💡 It's in South Korea."),
    ("71_world_rio.png",["Famous for Carnival, Christ","the Redeemer, and beaches."],"Rio de Janeiro","💡 It's in Brazil."),
    ("72_world_singapore.png",["A city-state famous for","gardens, cleanliness, and","innovation."],"Singapore","💡 It's a country too!"),
]:
    add(name, lambda L=lines,a=ans,h=hint: world_q(L,a,h))

# 73–88 travel
for name,city,nick,prompt,ans,tip in [
    ("73_travel_london.png","London","The Big Smoke","What country is London in?","UK","💡 Big Ben is the bell's name!"),
    ("74_travel_rome.png","Rome","The Eternal City","What country is Rome in?","Italy","💡 Toss a coin in Trevi Fountain!"),
    ("75_travel_barcelona.png","Barcelona","Ciutat Comtal","What country is Barcelona in?","Spain","💡 Explore Park Güell!"),
    ("76_travel_amsterdam.png","Amsterdam","Venice of the North","What country is Amsterdam in?","Netherlands","💡 More bikes than people!"),
    ("77_travel_berlin.png","Berlin","Grey City, Green Heart","What country is Berlin in?","Germany","💡 See pieces of the Wall!"),
    ("78_travel_vienna.png","Vienna","City of Music","What country is Vienna in?","Austria","💡 Try a Viennese café!"),
    ("79_travel_prague.png","Prague","City of a Hundred Spires","What country is Prague in?","Czech Republic","💡 Walk Charles Bridge at dawn!"),
    ("80_travel_florence.png","Florence","Cradle of the Renaissance","What country is Florence in?","Italy","💡 Climb the Duomo!"),
    ("81_travel_dublin.png","Dublin","Fair City","What country is Dublin in?","Ireland","💡 See the Book of Kells!"),
    ("82_travel_nyc.png","New York","The Big Apple","What country is New York in?","USA","💡 Walk the High Line!"),
]:
    add(name, lambda ci=city,n=nick,p=prompt,a=ans,t=tip: travel_q(ci,n,p,a,t))

add("83_match_mid.png", lambda: match_screen(
    "Match Magic 2",
    [("Texas","Austin"),("Florida","Tallahassee"),("Ohio","Columbus"),("Maine","Augusta")],
    matched={"Texas","Florida"}, selected="Ohio", msg="Match! ✨  Keep going…"
))
add("84_level_map_late.png", lambda: level_map("Level Map · late", 40, done_count=8, unlocked_extra=3, score="⭐ 720 pts"))
add("85_travel_sf.png", lambda: travel_q("San Francisco","The Golden City","Name a landmark in SF!","Golden Gate Bridge","💡 Ride a cable car!"))
add("86_travel_boston.png", lambda: travel_q("Boston","Beantown","Name a landmark in Boston!","Freedom Trail","💡 Walk the Freedom Trail!"))
add("87_logo_gallery_p2.png", lambda: logo_gallery(2, [
    ("UB",SKY),("AM",PINK),("MC",YEL),("IK",LAV),("PL",MINT),("NA",PEACH),("AD",GOLD),("SO",BLUE),("CR",CORAL),
]))
add("88_celebration_trail.png", lambda: celebrate("Trailblazer!", "20 levels cleared — amazing!", "🎉"))

# 89–92 geometry
add("89_geometry_pentagon.png", lambda: geo_q("⬠","How many sides does a pentagon have?","5","💡 Penta means five."))
add("90_geometry_octagon.png", lambda: geo_q("🛑","How many sides does an octagon have?","8","💡 Stop signs are octagons."))
add("91_geometry_triangle.png", lambda: geo_q("🔺","How many sides does a triangle have?","3","💡 Tri means three!"))
add("92_geometry_area.png", lambda: geo_q("▭","Area of a rectangle 9 by 4?","36","💡 Multiply length × width."))

# 93–94 jigsaw mid
add("93_jigsaw_mid.png", lambda: jigsaw("Puzzle Pieces 2",[0,1,8,3,4,2,6,7,5],"🌸",empty_at=2))
add("94_jigsaw_cupcake.png", lambda: jigsaw("Puzzle Pieces 3",[2,0,1,5,3,4,7,6,8],"🧁",empty_at=8))

# 95–97 ttt
add("95_ttt_mid_game.png", lambda: ttt("Tic-Tac-Toe AI","✖️ turn",[["✖️","⭕",""],["","✖️",""],["⭕","",""]]))
add("96_ttt_draw.png", lambda: ttt("Tic-Tac-Toe AI","It's a draw! 🤝",[["✖️","⭕","✖️"],["✖️","⭕","⭕"],["⭕","✖️","✖️"]],finished=True))
add("97_ttt_ai_win.png", lambda: ttt("Tic-Tac-Toe AI","Spark AI wins — rematch?",[["✖️","✖️","⭕"],["✖️","⭕",""],["⭕","",""]],finished=True))

# 98 hint
def hint_panel():
    img,d=gradient_bg(); top_bar(d,"Brand Brain 2","⭐ 340 pts"); progress(d,0.6)
    card(d,(80,270),(W-160,820))
    d.text((120,320),"Question 3 of 5",fill=MUTED,font=font(28))
    d.text((120,390),"Which brand is this?",fill=TEXT,font=font(40,True))
    monogram(d,W//2,580,"AD",SKY)
    d.text((120,760),"💡 Category: sports. Starts with 'A'…",fill=PURPLE,font=font(30))
    field(d,830,"Type your answer",muted=True)
    button(d,(120,970),(W-240,100),"Check Answer ✓")
    d.text((W//2,1140),"💡 Hint (−5)          ⏭️ Skip (−15)",fill=PURPLE,font=font(28),anchor="mm")
    return img
add("98_hint_panel.png", hint_panel)

# 99 skip
def skip_confirm():
    img,d=gradient_bg(); top_bar(d,"World Wanderer 2","⭐ 325 pts")
    card(d,(80,300),(W-160,600))
    d.text((120,400),"That's okay — every explorer",fill=ACCENT,font=font(36,True))
    d.text((120,470),"skips sometimes! 💕",fill=ACCENT,font=font(36,True))
    d.text((120,580),"−15 points · next question…",fill=MUTED,font=font(30))
    d.text((W//2,720),"⭐",font=font(64),anchor="mm")
    return img
add("99_skip_confirm.png", skip_confirm)

# 100 score stars
def score_stars():
    img,d=gradient_bg()
    d.text((W//2,280),"⭐⭐⭐",font=font(90),anchor="mm")
    card(d,(80,420),(W-160,700))
    d.text((W//2,520),"Level Complete!",fill=TEXT,font=font(48,True),anchor="mm")
    d.text((W//2,620),"You earned 30 points!",fill=MUTED,font=font(34),anchor="mm")
    # centered-ish chip
    chip(d,(W//2-110,700),"⭐ Total 410",YEL)
    button(d,(140,860),(W-280,120),"Next Level ▶")
    return img
add("100_score_stars.png", score_stars)

# Verify count
assert len(SCREENS)==70, f"expected 70 screens, got {len(SCREENS)}"
nums=[]
for n,_ in SCREENS:
    nums.append(int(n.split("_",1)[0]))
assert nums==list(range(31,101)), f"numbering mismatch: {nums[:5]}...{nums[-5:]}"

failures=[]
written=[]
for name, fn in SCREENS:
    try:
        img=fn()
        written.append(save(img,name))
        print("OK", name)
    except Exception as e:
        failures.append(f"{name}: {e}")
        print("FAIL", name, e)

total=len(list(OUT.glob("*.png")))
print("---")
print(f"new={len(written)} failures={len(failures)} folder_total={total}")
if failures:
    for f in failures: print(" ", f)
