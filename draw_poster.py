from PIL import Image, ImageDraw, ImageFont
import math, os
W=H=1024
PAPER='#f4f0e6'; INK='#17252d'; MUTED='#52636b'; RED='#b33a2e'; BLUE='#1b5364'; GOLD='#c49638'; PALE='#e5dfd1'; WHITE='#fffdf7'; GREEN='#47715b'
im=Image.new('RGB',(W,H),PAPER); d=ImageDraw.Draw(im)
fontdir='/usr/share/fonts/truetype/dejavu'
def F(size,b=False):
    p=f'{fontdir}/DejaVuSans-{"Bold" if b else ""}.ttf' if b else f'{fontdir}/DejaVuSans.ttf'
    return ImageFont.truetype(p,size)
def text(x,y,s,size=11,fill=INK,b=False): d.text((x,y),s,font=F(size,b),fill=fill)
def line(xy,fill=INK,w=1): d.line(xy,fill=fill,width=w)
def rect(box,fill=None,outline=None,w=1): d.rectangle(box,fill=fill,outline=outline,width=w)
def wrap(s,font,maxw):
    words=s.split(); out=[]; cur=''
    for word in words:
        test=(cur+' '+word).strip()
        if d.textlength(test,font=font)<=maxw: cur=test
        else:
            if cur: out.append(cur)
            cur=word
    if cur: out.append(cur)
    return out
def fittext(x,y,s,size,maxw,fill=INK,b=False,maxlines=3,leading=2):
    f=F(size,b); rows=wrap(s,f,maxw)[:maxlines]
    for i,row in enumerate(rows): d.text((x,y+i*(size+leading)),row,font=f,fill=fill)
    return y+len(rows)*(size+leading)
# Masthead
rect((0,0,1024,91),INK)
text(24,10,'THE WORLD TODAY',31,WHITE,True)
text(26,48,'Thursday 3 December 2026',19,'#e9c46a',True)
text(644,24,'45 STORIES · 7 REGIONS',15,WHITE,True)
text(644,49,'12 FIELDS · DATE-CHECKED',15,'#e9c46a',True)
# timeline
rect((0,91,1024,132),BLUE)
text(17,96,'UTC / DEC 3',10,'#f4d27a',True)
items=[('00','Reuters world summary'),('02','Brent $95.80 Asia'),('05','Rajya Sabha sits'),('09','NATO ministers · Brussels'),('10','IOM Mauritania update'),('15','Huang public hearing'),('18','Newsom emergency'),('23','Markets close')]
for i,(tm,label) in enumerate(items):
    x=102+i*115
    line((x,111,x,128),'#c7d6d2',1); text(x+4,96,tm,10,'#f4d27a',True)
    fittext(x+4,111,label,8,108,WHITE,False,2,0)
# three lead cards
cards=[(14,143,332,326),(347,143,665,326),(680,143,1010,326)]
for box in cards: rect(box,WHITE,PALE,1)
# lead 1 chip + capitol
x0,y0=26,157
# chip icon
rect((42,181,108,228),'#334b56',GOLD,2)
for k in range(6):
    yy=184+k*8; line((34,yy,42,yy),GOLD,2); line((108,yy,116,yy),GOLD,2)
text(52,195,'AI',19,WHITE,True)
# capitol
line((128,218,168,218),INK,2); d.arc((133,192,163,222),180,360,fill=INK,width=3)
for xx in (136,144,152,160): rect((xx,206,xx+3,217),None,INK,1)
text(26,238,"NVIDIA'S DAY OF RECKONING",15,INK,True)
fittext(26,260,'Jensen Huang faces a public Senate Banking hearing Thu 3 Dec after admitting some Nvidia AI chips were diverted to China. House chairs call him evasive: “I do not recall.” Nvidia fell 3% Wednesday.',11,292,INK,False,5,2)
text(26,315,'CONFIRMED · AP / REUTERS',9,RED,True)
# lead2 shield/city/drone
rect((359,157,425,226),'#dce9e8',None)
d.polygon([(392,169),(414,176),(412,199),(392,216),(372,199),(370,176)],fill=BLUE)
line((380,192,389,201,405,181),WHITE,3)
line((365,168,378,168),RED,2); line((371,162,371,174),RED,2)
for bx,bh in [(365,13),(376,21),(406,18),(416,11)]: rect((bx,215-bh,bx+7,215), '#73868a')
text(359,238,'KYIV PLEADS FOR AIR DEFENCES',14,INK,True)
fittext(359,260,'Ukraine appeals 3 Dec after Russian drone and missile strikes kill at least 17. 60 Patriot interceptors await Pentagon sign-off. Rubio warns NATO of “unimaginable” dangers from war spillover.',11,292,INK,False,5,2)
text(359,315,'CONFIRMED · REUTERS',9,RED,True)
# lead3 tanker and mine/strait
rect((692,157,758,226),'#e3eceb',None)
d.polygon([(697,199),(747,199),(739,211),(706,211)],fill=BLUE)
rect((710,185,735,199),'#f4f0e6',INK,1); rect((715,176,728,185),RED)
line((696,215,752,215),BLUE,2)
d.ellipse((738,166,748,176),fill=RED); line((743,161,743,181),RED,2); line((736,171,750,171),RED,2)
text(692,238,'HORMUZ MINES LIFT OIL',15,INK,True)
fittext(692,260,'Brent near $95.80 on 3 Dec, its second day of gains, as Iran says two more tankers struck mines in the Strait of Hormuz. The US disputes the mine claims.',11,292,INK,False,5,2)
text(692,315,'REPORTED · REUTERS / WSJ',9,RED,True)
# stories grid 4-15
text(16,334,'THE DAY IN 12 MORE DISPATCHES',12,BLUE,True); line((16,350,1008,350),BLUE,2)
stories=[
('ASIA · DIPLOMACY','Kim-Xi Beijing wrap-up: deeper cooperation pledged; Russia and Trump tensions linger.','REPORTED · REUTERS'),
('ASIA · POLITICS','India Rajya Sabha takes up delimitation + women’s quota; Lok Sabha passed 363–166.','CONFIRMED · PTI'),
('N AMERICA · DISASTER','Newsom declares LA/Ventura emergency: 10in rain, mudslide threat; man missing.','CONFIRMED · AP'),
('N AMERICA · LAW','Epstein Files Act II reaches Trump after Senate unanimity; House vote 419–4.','CONFIRMED · AP / CNN'),
('AFRICA · MIGRATION','Mauritania boat toll disputed: Senegal says 224 dead of 395; IOM urges cooperation.','REPORTED · REUTERS / IOM'),
('GLOBAL · ECONOMY','Tributes for Warren Buffett, “Oracle of Omaha,” who died 1 Dec aged 96.','CONFIRMED · REUTERS / AP'),
('EUROPE · DEFENCE','Germany plans €6.7bn ($7.3bn) space-defence package for parliament.','REPORTED · REUTERS'),
('MIDEAST · POLITICS','Beirut protests enter second evening; Lebanon extradites ex-Assad aide to France.','CONFIRMED · REUTERS'),
('MIDEAST · CONFLICT','Israeli troops demolish six settler outposts in rare West Bank crackdown.','CONFIRMED · REUTERS'),
('AFRICA · DIPLOMACY','UAE quits Sudan peace group as efforts to end the war falter.','CONFIRMED · REUTERS'),
('MIDEAST · DIPLOMACY','Trump clears Syria to receive US military aid, another step toward normal ties.','CONFIRMED · REUTERS'),
('GLOBAL · MARKETS','Dow +0.6%, Nasdaq −0.9%, gold $3,673; US 10y 5.06%; Sensex −852.','REPORTED · REUTERS')]
icons=['✦','§','!','⚖','≈','$','◇','✚','⬟','◆','↔','↘']
for i,(lab,body,src) in enumerate(stories):
    col=i%3; row=i//3; x=16+col*333; y=355+row*46
    rect((x,y,x+323,y+44),WHITE,PALE,1)
    text(x+5,y+3,f'{i+4:02}',10,RED,True); text(x+29,y+3,icons[i],11,BLUE,True)
    text(x+48,y+3,lab,8,BLUE,True)
    fittext(x+6,y+14,body,8,309,INK,False,2,0)
    # small source in bottom right strip
    text(x+7,y+35,src,7,MUTED,True)
# map panel and briefs
# map box
rect((16,540,407,679),INK)
text(26,546,'WHERE IT HAPPENED',11,'#f4d27a',True)
# dotted continents built from hand-placed geographic silhouettes
continents=[
[(40,565),(53,559),(67,557),(80,561),(89,568),(98,566),(108,572),(116,580),(111,588),(101,590),(95,600),(86,602),(80,613),(72,610),(69,598),(60,591),(50,589),(43,579)], # N America
[(91,605),(101,610),(107,620),(105,632),(100,645),(95,656),(89,649),(86,635),(87,620)],
[(183,572),(194,566),(207,568),(214,574),(225,575),(231,581),(225,587),(213,589),(205,585),(199,592),(192,588),(184,582)], # Europe
[(201,594),(215,592),(225,601),(228,613),(223,628),(218,644),(210,653),(204,641),(199,627),(195,612)], # Africa
[(231,574),(246,567),(261,566),(273,571),(289,569),(304,575),(323,574),(339,580),(357,580),(370,587),(363,594),(348,594),(338,601),(325,598),(315,604),(302,601),(292,608),(281,603),(272,609),(261,601),(250,600),(242,590),(231,587)],
[(332,613),(344,611),(354,616),(359,624),(353,631),(342,632),(334,625)], # Australia
]
for poly in continents:
    for px,py in poly:
        pass
    # Sample each silhouette on a regular grid and retain points inside it.
    from PIL import ImageDraw as _ID
    mask=Image.new('1',(W,H)); md=ImageDraw.Draw(mask); md.polygon(poly,fill=1)
    for yy in range(min(p[1] for p in poly),max(p[1] for p in poly)+1,4):
        for xx in range(min(p[0] for p in poly),max(p[0] for p in poly)+1,4):
            if mask.getpixel((xx,yy)): d.ellipse((xx,yy,xx+1,yy+1),fill='#77929a')
# pins use distinct offsets for dense western Europe and Levant locations
pins=[(75,577),(210,578),(294,601),(330,582),(258,605),(55,579),(82,572),(202,619),(80,587),(216,575),(238,592),(242,597),(218,619),(247,589),(263,609)]
for n,(px,py) in enumerate(pins,1):
    rr=5; d.ellipse((px-rr,py-rr,px+rr,py+rr),fill=RED,outline=WHITE,width=1)
    t=str(n); f=F(7,True); tw=d.textlength(t,font=f); d.text((px-tw/2,py-4),t,font=f,fill=WHITE)
text(27,660,'Pins locate lead + dispatch datelines',8,'#c8d4d2')
# brief columns
briefA=[
('[EU] Estonia closes Russia border indefinitely; sabotage fears.',),('[UN] Grounds to believe Israel committed Lebanon war crimes.',),('[AF] Senegal asks TikTok to remove migrant-boat content.',),('[WORLD] Nobel Peace body chief denied new term.',),('[US] Judge approves $35m Epstein estate settlement.',),('[US] Schumer survives leadership challenge.',),('[IL] Eisenkot says close to forming Israel coalition.',),('[CA] Govt networks hit by suspected AI-enabled cyberattack.',),('[RU] Protests Albania & Libya over Benghazi vessel attacks.',),('[UA] Kharkiv bus-station strike kills six.',),('[UK] Envoy’s Kyiv home damaged; Russia blames air defence.',),('[US] Trump seeks $1.5tn military budget.',),('[US] Supreme Court weighs state assault-rifle bans.',),('[KE] Kenya starts commercial oil production.',),('[JP] Law diversifies oil routes away from Hormuz.',)]
briefB=[
('[JP] Yen beyond 160 per dollar.',),('[IN] Tata Sons approves ₹11,500cr for Air India.',),('[IN] Q2 GDP growth 7.9%.',),('[IN] Rawatbhata 700MW reactor reaches first criticality.',),('[IN] EVA Air launches Taipei–New Delhi flights.',),('[US] Crude stocks +3.3m barrels vs +0.36m forecast.',),('[IN] RBI meeting under way; decision 4 Dec.',),('[EU] Euro-area inflation eases to 3.7%.',),('[WORLD] “Slopaganda” named Oxford Word of Year (reported).',),('[US] SpaceX targets 4 Dec for 15th booster flight.',),('[CHESS] Gukesh draws Game 7; Sindarov leads by 2.',),('[SPORT] India–NZ 2nd Test drawn, series 0–0.',),('[SPORT] South Africa beat Bangladesh by 6 wickets.',),('[SPORT] Messi’s Miami out of MLS Cup playoffs.',),('[UN] International Day of Persons with Disabilities.',)]
for ci,briefs in enumerate((briefA,briefB)):
    x=423+ci*296
    rect((x,540,x+286,817),WHITE,PALE,1)
    text(x+8,546,'MORE FROM THE WORLD' if ci==0 else 'MORE FROM THE WORLD',10,BLUE,True)
    for j,(s,) in enumerate(briefs):
        y=561+j*17
        text(x+7,y,s,8,INK)
        line((x+7,y+14,x+278,y+14),PALE,1)
# date check inset
rect((16,690,407,817),'#eee7d8',GOLD,1)
text(26,698,'DATE CHECK · LEFT OUT AS OLDER NEWS',11,RED,True)
older=['Spain election 29 Nov / Sánchez resigned 30 Nov','Buffett died 1 Dec (tributes shown above)','Mauritania boat capsized 1 Dec (3 Dec toll update shown)','Kim arrived Beijing 1 Dec','India Lok Sabha vote 1 Dec (Rajya Sabha stage shown)','Mexico 6.8 quake 1 Dec']
for i,s in enumerate(older):
    y=717+i*17; text(27,y,'•',11,RED,True); text(42,y,s,9,INK)
# markets and tomorrow strips
rect((16,825,1008,867),BLUE)
text(25,829,'MARKETS · 3 DEC',12,'#f4d27a',True)
text(178,830,'Brent $95.80 ▲ · WTI $86.99 · Gold $3,673 · Dow +0.6% · Nasdaq -0.9% · Sensex 83,630 -1.0% · FTSE 10,924 record · Nikkei 60,633',10,WHITE,True)
rect((16,874,1008,918),'#eee7d8',GOLD,1)
text(25,880,'WATCH TOMORROW · 4 DEC',12,RED,True)
text(260,881,'Huang hearing fallout · RBI rate decision · SpaceX 15th booster flight · India Rajya Sabha vote',11,INK,True)
# footer
rect((0,926,1024,1024),INK)
text(18,932,'THE WORLD TODAY  /  THURSDAY 3 DECEMBER 2026',12,'#f4d27a',True)
text(18,950,'Sources: Reuters, AP, AFP, CNN, WSJ, PTI, IOM, NWS',10,WHITE)
text(18,966,'Events of Thu 3 Dec 2026 (any time zone) · Checked 3 Dec',10,WHITE)
# editorial sign-off line and page markers
line((18,984,1006,984),'#52666e',1)
text(18,989,'WORLD  •  45 STORIES  •  7 REGIONS  •  12 FIELDS',9,'#a9bab8',True)
text(914,989,'VOL. 03  /  01',9,'#a9bab8',True)
# output optimized indexed PNG
out='entry.png'
im=im.quantize(colors=192,method=Image.Quantize.MEDIANCUT,dither=Image.Dither.NONE)
im.save(out,format='PNG',optimize=True)
print(f'{out}: {os.path.getsize(out)} bytes, {im.width}x{im.height}')
