# Génère assets/chance/*.pdf (5 jours de chance 2027). Usage : python3 tools/chance_pdf.py assets/chance (pyswisseph + Pillow + numpy)
import swisseph as swe, datetime as dt, unicodedata, os, sys
from zoneinfo import ZoneInfo
from PIL import Image, ImageDraw, ImageFont
import numpy as np, random
OUT=sys.argv[1]; os.makedirs(OUT,exist_ok=True)
P=ZoneInfo("Europe/Paris")
S=["Bélier","Taureau","Gémeaux","Cancer","Lion","Vierge","Balance","Scorpion","Sagittaire","Capricorne","Verseau","Poissons"]
G="♈♉♊♋♌♍♎♏♐♑♒♓"
CH={"Bélier":"l'amour et la créativité, jusqu'en juillet","Taureau":"la maison et la famille","Gémeaux":"les échanges, les projets et les trajets","Cancer":"l'argent, jusqu'en juillet","Lion":"Jupiter, la planète de la chance, est dans ton signe jusqu'au 26 juillet","Vierge":"tout accélère à partir de l'été (Jupiter entre dans ton signe le 26 juillet)","Balance":"les amis et les belles rencontres de groupe","Scorpion":"le travail et la carrière, jusqu'en juillet","Sagittaire":"les voyages et les projets lointains, jusqu'en juillet","Capricorne":"l'argent à deux et les placements","Verseau":"le couple et les associations, jusqu'en juillet","Poissons":"le couple, à partir du 26 juillet"}
MOIS=["janvier","février","mars","avril","mai","juin","juillet","août","septembre","octobre","novembre","décembre"]
J0=swe.julday(2027,1,1,0)-1/24; J1=swe.julday(2028,1,1,0)-1/24
lon=lambda b,j: swe.calc_ut(j,b)[0][0]; spd=lambda b,j: swe.calc_ut(j,b)[0][3]
def todt(j):
    y,m,d,h=swe.revjul(j); return (dt.datetime(y,m,d,tzinfo=dt.timezone.utc)+dt.timedelta(hours=h)).astimezone(P)
fr=lambda d: f"{d.day}{'er' if d.day==1 else ''} {MOIS[d.month-1]}"
def ingresses(b):
    out=[];j=J0-40;st=0.25
    while j<J1+60:
        s0=int(lon(b,j)//30); s1=int(lon(b,j+st)//30)
        if s0!=s1:
            a,c=j,j+st
            for _ in range(40):
                m=(a+c)/2
                if int(lon(b,m)//30)==s0: a=m
                else: c=m
            out.append((s1,c,spd(b,c)>0))
        j+=st
    return out
def newmoons():
    out=[];j=J0;st=0.5;el=lambda x:(lon(1,x)-lon(0,x))%360
    while j<J1:
        if el(j)>300 and el(j+st)<60:
            a,c=j,j+st
            for _ in range(50):
                m=(a+c)/2
                if el(m)>180: a=m
                else: c=m
            out.append((int(lon(0,c)//30),c))
        j+=st
    return out
def stays(b):
    I=ingresses(b); r={}
    for k,(s,t,d) in enumerate(I):
        if d and J0<=t<J1 and k+1<len(I): r.setdefault(s,[]).append((t,I[k+1][1]))
    return r
V=stays(swe.VENUS); M=stays(swe.MERCURY); N=newmoons()
ECL={"2027-02-06","2027-08-02"}
TXT={"venus":("Vénus dans ton signe","Ton charme est au plus haut. Les gens viennent plus facilement vers toi, en amour comme en amitié.","Accepte les invitations, même celles qui te font hésiter."),
"mercure":("Mercure dans ton signe","Les idées sont claires et les bonnes nouvelles circulent. Idéal pour un appel, une demande, un dossier.","Ose poser la question que tu repousses depuis longtemps."),
"nl":("Nouvelle Lune dans ton signe","C'est ton vrai nouvel an personnel. Ce que tu commences ces jours-là a de l'élan.","Le soir même, écris ton souhait en une seule phrase."),
"argent":("Nouvelle Lune dans ton secteur argent","Bon moment pour faire le point sur ton budget, demander, négocier ou vendre.","Fais enfin la demande d'argent que tu remets à plus tard."),
"amour":("Nouvelle Lune dans ton secteur cœur","Le cœur se réveille : coup de cœur, rencontre, plaisir retrouvé.","Sors de ta routine ce jour-là, même pour une petite sortie.")}
def dates(i):
    d=[]
    if i in V: a,b=V[i][0]; d.append(("venus",todt(a),f"du {fr(todt(a))} au {fr(todt(b))}"))
    if i in M: a,b=M[i][-1]; d.append(("mercure",todt(a),f"du {fr(todt(a))} au {fr(todt(b))}"))
    for k,off in (("nl",0),("argent",1),("amour",4)):
        t=[x for s,x in N if s==(i+off)%12]
        if t: x=todt(t[0]); d.append((k,x,f"le {fr(x)} à {x:%H}h{x:%M}"))
    return sorted(d,key=lambda x:x[1])
W,H=1240,1754; MARINE=(20,18,58); OR=(232,194,122); CREME=(247,243,232); LAV=(200,196,232)
F=lambda p,s: ImageFont.truetype(p,s)
CB="/usr/share/fonts/truetype/crosextra/Caladea-Bold.ttf"; CI="/usr/share/fonts/truetype/crosextra/Caladea-Italic.ttf"; CR="/usr/share/fonts/truetype/crosextra/Caladea-Regular.ttf"
IN="/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"; INR="/usr/share/fonts/opentype/inter/Inter-Regular.otf"; SYM="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
def bg(seed):
    y=np.linspace(0,1,H)[:,None,None]; a=np.array((14,12,44))*(1-y)+np.array((34,30,86))*y
    img=Image.fromarray(np.repeat(a,W,axis=1).astype("uint8"),"RGB"); d=ImageDraw.Draw(img); r=random.Random(seed)
    for _ in range(600):
        x,yy,s=r.uniform(0,W),r.uniform(0,H),r.uniform(.6,2.2)
        if 70<x<W-70 and 60<yy<H-60: continue; d.ellipse([x-s,yy-s,x+s,yy+s],fill=(235,230,215))
    return img
def wrap(d,t,f,mw):
    L,c=[], ""
    for w in t.split():
        if d.textlength((c+" "+w).strip(),font=f)<=mw: c=(c+" "+w).strip()
        else: L.append(c); c=w
    return L+[c]
slug=lambda s: unicodedata.normalize("NFD",s).encode("ascii","ignore").decode().lower()
allp=[]
for i,s in enumerate(S):
    img=bg(i); d=ImageDraw.Draw(img)
    d.rectangle([36,36,W-37,H-37],outline=OR,width=3); d.rectangle([50,50,W-51,H-51],outline=OR,width=1)
    d.text((W/2,100),"P L A N È T E   A S T R O",font=F(IN,24),fill=OR,anchor="mm")
    d.text((W/2,175),G[i],font=F(SYM,80),fill=OR,anchor="mm")
    d.text((W/2,265),"Tes 5 jours de chance en 2027",font=F(CB,62),fill=CREME,anchor="mm")
    d.text((W/2,328),s.upper(),font=F(IN,34),fill=OR,anchor="mm")
    y=378
    for l in wrap(d,"Ta grande chance de l'année : "+CH[s]+".",F(CI,30),980):
        d.text((W/2,y),l,font=F(CI,30),fill=LAV,anchor="mm"); y+=36
    y+=10
    for k,t,quand in dates(i):
        ti,tx,co=TXT[k]
        if k in ("nl","argent","amour") and t.strftime("%Y-%m-%d") in ECL: ti+=" + éclipse"; tx+=" L'éclipse rend ce moment encore plus fort."
        d.rounded_rectangle([90,y,W-90,y+210],18,fill=(28,25,74),outline=(120,100,70),width=2)
        d.text((125,y+22),quand.upper() if False else quand,font=F(IN,27),fill=OR)
        d.text((125,y+58),ti,font=F(CB,36),fill=CREME)
        yy=y+104
        for l in wrap(d,tx,F(CR,26),990)[:2]: d.text((125,yy),l,font=F(CR,26),fill=CREME); yy+=33
        d.text((125,yy+5),"✦",font=F(SYM,22),fill=OR); d.text((155,yy+3),co,font=F(CI,26),fill=OR)
        y+=220
    y+=4
    for l,f,c in [("Envie de tout ton 2027, mois par mois ?",F(CB,32),CREME),("Guide Horoscope 2027 · 80 pages · planeteastro.eu",F(IN,26),OR),("Dates calculées avec la Swiss Ephemeris (heure de Paris). L'astrologie est un outil de réflexion.",F(CI,21),LAV),("Plus d'astro en mots simples sur TikTok : @planete.astro",F(INR,22),LAV)]:
        d.text((W/2,y),l,font=f,fill=c,anchor="mm"); y+=36
    print(s,y)
    img.save(f"{OUT}/chance-2027-{slug(s)}.pdf",resolution=150); img.save(f"/tmp/chance/prev-{slug(s)}.png"); allp.append(img)
allp[0].save(f"{OUT}/chance-2027-12-signes.pdf",save_all=True,append_images=allp[1:],resolution=150)
