# Le Journal (14/12/2026) : articles dans data/journal.json (le plus récent en premier). Exécuté par build.py.
# Chaque article = 1 post TikTok. Bloc corps : ["h", titre] · ["p", texte] · ["s", signe, texte] · ["l", item, item…]
import json as _jj, datetime as _dt
JOURNAL = sorted(_jj.load(open(f"{R}/data/journal.json")), key=lambda a: a["date"], reverse=True)
_MOIS = "janvier février mars avril mai juin juillet août septembre octobre novembre décembre".split()
def jdate(d):
    y, m, j = map(int, d.split("-")); return f"{j} {_MOIS[m-1]} {y}"
_GL = {n: g for n, g, *_ in S}
_CTA = {
 "jan": ("Horoscope Janvier 2027", "Ton mois semaine par semaine, avec les vraies dates. 28 pages, 3,90 €.", lambda: buy(JAN, "Je veux mon mois de janvier")),
 "guide": ("Ton année 2027", "Le guide complet des 12 signes : mois par mois et 5 dates clés. 7,90 €.", lambda: buy(GUIDE, "Je veux mon guide 2027")),
 "portrait": ("Ton portrait astral écrit", "Soleil, Lune, ascendant et tes dates sur 12 mois.", lambda: '<a class="btn" href="../portrait.html">Découvrir</a>')}
def _bloc(b):
    if b[0] == "h": return f"<h2>{b[1]}</h2>"
    if b[0] == "p": return f"<p>{b[1]}</p>"
    if b[0] == "l": return '<ul class="l">' + "".join(f"<li>{x}</li>" for x in b[1:]) + "</ul>"
    if b[0] == "s": return f'<div class="j-signe" id="{slug(b[1])}"><a href="../signes/{slug(b[1])}.html"><span>{_GL[b[1]]}&#xFE0E;</span>{b[1]}</a><p>{b[2]}</p></div>'
def jcarte(a, p=""):
    return f'''<a class="card lienc j-carte" href="{p}journal/{a["slug"]}.html"><div class="j-vis"><img src="{p}img/signes/{a["img"]}.webp" alt="" loading="lazy"></div>
<span class="tag">{a["rubrique"].upper()} · {jdate(a["date"]).upper()}</span><h3>{a["titre"]}</h3><p>{a["chapo"][:140].rsplit(" ",1)[0]}…</p><span class="sg-lire">Lire l'article →</span></a>'''
os.makedirs(f"{R}/journal", exist_ok=True)
JOURNAL_URLS = ["journal/"]
for a in JOURNAL:
    t, d, btn = _CTA.get(a.get("cta", "guide"))
    autres = "".join(jcarte(x, "../") for x in [x for x in JOURNAL if x is not a][:3])
    c = f'''<div class="wrap"><p class="fil"><a href="../index.html">Accueil</a> › <a href="index.html">Le Journal</a> › {a["rubrique"]}</p></div>
<article class="band j-art" style="padding-top:24px"><div class="wrap">
<span class="eyebrow">{a["rubrique"].upper()} · {jdate(a["date"]).upper()}</span><h1>{a["titre"]}</h1>
<p class="lead j-chapo">{a["chapo"]}</p>
<img class="j-une" src="../img/signes/{a["img"]}.webp" alt="">
{"".join(_bloc(b) for b in a["corps"])}
<div class="card appel" style="margin-top:34px;border-color:var(--or)"><div><span class="tag">POUR ALLER PLUS LOIN</span><h3>{t}</h3><p>{d}</p></div>{btn()}</div>
<div class="card" style="margin-top:20px;text-align:center"><h3>Reçois le Journal chaque dimanche</h3><p style="color:var(--mut)">Et tout de suite, ton mini-guide « Ton 2027 en 8 dates ».</p><br>{mailform("Je rejoins le Cercle")}</div>
<p class="center" style="margin-top:18px"><small class="n">Dates calculées avec la Swiss Ephemeris (heure de Paris). L'astrologie est un outil de réflexion, pas une prédiction garantie.</small></p>
</div></article>
{f'<section class="band alt"><div class="wrap"><h2 class="center">À lire aussi</h2><div class="grid3" style="margin-top:20px">{autres}</div></div></section>' if autres else ""}'''
    open(f"{R}/journal/{a['slug']}.html", "w").write(page(f"{a['titre']} – Planète Astro", a["chapo"][:155], c, "../"))
    JOURNAL_URLS.append(f"journal/{a['slug']}.html")
open(f"{R}/journal/index.html", "w").write(page("Le Journal – actualité astrologique – Planète Astro",
  "L'actualité du ciel en mots simples : Lunes, planètes, classements des signes, conseils. Chaque article, signe par signe.",
  f'''<section class="band"><div class="wrap"><div class="center"><span class="eyebrow">ACTUALITÉ ASTRALE</span><h1>Le Journal</h1>
<p class="lead">Ce qui se passe dans le ciel, et ce que ça change pour ton signe. En mots simples, avec de vraies dates.</p></div>
<div class="grid3" style="margin-top:26px">{"".join(jcarte(a, "../") for a in JOURNAL)}</div></div></section>''', "../"))
