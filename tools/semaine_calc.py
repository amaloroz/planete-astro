"""Ciel de la semaine (heure de Paris). Usage : python3 tools/semaine_calc.py AAAA-MM-JJ (un lundi)"""
import sys,swisseph as swe,datetime as dt
from zoneinfo import ZoneInfo
P=ZoneInfo("Europe/Paris")
S="Bélier Taureau Gémeaux Cancer Lion Vierge Balance Scorpion Sagittaire Capricorne Verseau Poissons".split()
def jd(t):
    u=t.astimezone(dt.timezone.utc);return swe.julday(u.year,u.month,u.day,u.hour+u.minute/60)
B={"Soleil":0,"Lune":1,"Mercure":2,"Vénus":3,"Mars":4,"Jupiter":5,"Saturne":6,"Uranus":7,"Neptune":8,"Pluton":9}
D=dt.date.fromisoformat(sys.argv[1]);t=dt.datetime(D.year,D.month,D.day,tzinfo=P);F=D+dt.timedelta(days=7);end=dt.datetime(F.year,F.month,F.day,tzinfo=P)
f=lambda t,p:swe.calc_ut(jd(t),p)[0][0]
for n,p in B.items(): print(n,S[int(f(t,p)//30)],round(f(t,p)%30,1),'->',S[int(f(end,p)//30)],round(f(end,p)%30,1))
prev=None
while t<end:
    c={n:int(f(t,p)//30) for n,p in B.items()}
    ph=int(((f(t,1)-f(t,0))%360)//90)
    a={}
    L=list(B.items())
    for i,(n,p) in enumerate(L):
        for m,q in L[i+1:]:
            if n=="Lune" or m=="Lune":continue
            for g,nm in((0,"conj"),(60,"sextile"),(90,"carré"),(120,"trigone"),(180,"opp")):
                a[n,m,nm]=[((f(t,p)-f(t,q)-s*g+180)%360-180) for s in(1,-1)]
    if prev:
        for n in c:
            if c[n]!=prev[0][n]: print(t.strftime("%a %d %H:%M"),n,"->",S[c[n]])
        if ph!=prev[1]: print(t.strftime("%a %d %H:%M"),"phase",ph)
        for k in a:
            if any(x*y<0 and abs(x)<2 for x,y in zip(a[k],prev[2][k])): print(t.strftime("%a %d %H:%M"),*k)
    prev=(c,ph,a);t+=dt.timedelta(minutes=5)
