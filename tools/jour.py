"""Génère data/jour.json : Lune du jour (calculée Swiss Ephemeris). Usage : python3 jour.py [AAAA-MM-JJ]"""
import json, math, sys, datetime as dt, swisseph as swe
from zoneinfo import ZoneInfo

PARIS = ZoneInfo("Europe/Paris")
SIGNES = ["Bélier","Taureau","Gémeaux","Cancer","Lion","Vierge","Balance","Scorpion","Sagittaire","Capricorne","Verseau","Poissons"]
AMBIANCE = {  # une phrase simple par signe de la Lune
 "Bélier":"envie d'agir vite : lance ce que tu repousses.","Taureau":"besoin de calme et de confort : prends ton temps.",
 "Gémeaux":"journée bavarde : appelle, écris, échange.","Cancer":"le cœur est sensible : protège ton cocon.",
 "Lion":"envie de briller : ose te montrer.","Vierge":"parfait pour ranger et régler les détails.",
 "Balance":"cherche l'harmonie : apaise les tensions.","Scorpion":"émotions fortes : dis ce que tu ressens vraiment.",
 "Sagittaire":"besoin d'air et d'horizon : bouge !","Capricorne":"journée sérieuse : avance pas à pas.",
 "Verseau":"idées neuves : sors de l'habitude.","Poissons":"rêveur et doux : écoute ton intuition."}

def jd(t): u=t.astimezone(dt.timezone.utc); return swe.julday(u.year,u.month,u.day,u.hour+u.minute/60)
def lon(j,p): return swe.calc_ut(j,p)[0][0]
def elong(j): return (lon(j,swe.MOON)-lon(j,swe.SUN))%360

def next_phase(j,target):
    step=0.25
    while True:
        a=(elong(j)-target)%360; b=(elong(j+step)-target)%360
        if b<a: break
        j+=step
    lo,hi=j,j+step
    for _ in range(40):
        m=(lo+hi)/2
        if (elong(m)-target)%360 > 180: lo=m
        else: hi=m
    y,mo,d,h=swe.revjul(hi); t=dt.datetime(y,mo,d,tzinfo=dt.timezone.utc)+dt.timedelta(hours=h)
    return t.astimezone(PARIS)

MOIS=["janvier","février","mars","avril","mai","juin","juillet","août","septembre","octobre","novembre","décembre"]
fmt=lambda x:f"{x.day} {MOIS[x.month-1]} à {x.hour}h{x.minute:02d}"
def jour(d):
    j=jd(dt.datetime(d.year,d.month,d.day,7,0,tzinfo=PARIS)); e=elong(j); signe=SIGNES[int(lon(j,swe.MOON)//30)]
    phase=("Nouvelle Lune" if e<12 or e>348 else "Lune croissante" if e<168 else "Pleine Lune" if e<192 else "Lune décroissante")
    return {"date":d.isoformat(),"phase":phase,"illumination":round((1-math.cos(math.radians(e)))/2*100),
     "signe":signe,"ambiance":AMBIANCE[signe],
     "prochaine_nouvelle":fmt(next_phase(j,0)),"prochaine_pleine":fmt(next_phase(j,180))}
d=dt.date.fromisoformat(sys.argv[1]) if len(sys.argv)>1 else dt.datetime.now(PARIS).date()
# 60 jours d'avance : le site choisit la date du jour, même si GitHub Actions est en retard ou en panne.
out={**jour(d),"jours":{(d+dt.timedelta(days=k)).isoformat():jour(d+dt.timedelta(days=k)) for k in range(-1,60)}}
json.dump(out,open(__file__.rsplit('/',2)[0]+"/data/jour.json","w"),ensure_ascii=False,indent=1); print(jour(d))
