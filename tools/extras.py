# Pages ajoutées le 09/12 : compatibilités (78), ascendants (12), horoscope de la semaine, calendrier lunaire 2027.
# Exécuté depuis build.py (exec) : utilise page, buy, slug, S, R, MAIL, GUIDE, ASCG, PORTRAIT_PRIX, JAN, PACK.
import json, datetime as _dt
from compat_data import ELEM, EL, ASP, APP
from asc_textes import A as ASCT
EXTRA_URLS = []
NOMS = [x[0] for x in S]; INFO = {x[0]: x for x in S}
def W(rel, titre, desc, corps, p="../"):
    os.makedirs(os.path.dirname(f"{R}/{rel}") or R, exist_ok=True)
    open(f"{R}/{rel}", "w").write(page(titre, desc, corps, p)); EXTRA_URLS.append(rel)
coeurs = lambda n: '<span class="coeurs">' + "♥" * n + '<i>' + "♥" * (5 - n) + "</i></span>"
SEL = lambda p: (f'<form class="choix" data-p="{p}" onsubmit="return compat(this)">'
    + "".join(f'<select name="{k}" aria-label="Signe {i}">' + "".join(f'<option value="{slug(n)}"{" selected" if n==d else ""}>{n}</option>' for n in NOMS) + "</select>" + ("<span>&amp;</span>" if k=="a" else "")
              for i,(k,d) in enumerate([("a","Bélier"),("b","Lion")],1)) + '<button class="btn">Voir notre compatibilité</button></form>')

# ---------- Compatibilités ----------
def cslug(a, b): return f"{slug(a)}-{slug(b)}"
for i, a in enumerate(NOMS):
    for j in range(i, 12):
        b = NOMS[j]; d = min(j - i, 12 - (j - i))
        ea, eb = ELEM[a], ELEM[b]; key = (ea, eb) if (ea, eb) in EL else (eb, ea)
        plus, moins = EL[key]; nom, txt, (am, ami, tr), conseil = ASP[d]
        duo = f"{a} et {b}" if a != b else f"Deux {a}"
        autres = lambda s: " · ".join(f'<a href="{cslug(*sorted([s,x], key=NOMS.index))}.html">{x}</a>' for x in NOMS if x != s)
        c = f"""<div class="wrap"><p class="fil"><a href="../index.html">Accueil</a> › <a href="index.html">Compatibilités</a> › {duo}</p></div>
<section class="band center" style="padding-top:24px"><div class="wrap"><div class="paire"><img src="../img/signes/{slug(a)}.webp" alt="{a}" width="272" height="409"><b>&amp;</b><img src="../img/signes/{slug(b)}.webp" alt="{b}" width="272" height="409"></div>
<span class="eyebrow">{ea.upper()} + {eb.upper()} · {nom.upper()}</span><h1>{duo} : compatibilité</h1><p class="lead">{txt}</p>
<div class="scores"><div><small>Amour</small>{coeurs(am)}</div><div><small>Amitié</small>{coeurs(ami)}</div><div><small>Travail</small>{coeurs(tr)}</div></div></div></section>
<section class="band alt"><div class="wrap duo">
<div class="card"><h3>Ce qui vous rapproche</h3><p>{plus}</p></div><div class="card"><h3>Ce qui peut coincer</h3><p>{moins}</p></div>
<div class="card"><h3>Ce que chacun apporte</h3><p><b>{a}</b> apporte {APP[a][0]}.</p><p style="margin-top:8px"><b>{b}</b> apporte {APP[b][0]}.</p></div>
<div class="card"><h3>Ce dont chacun a besoin</h3><p><b>{a}</b> a besoin {APP[a][1]}.</p><p style="margin-top:8px"><b>{b}</b> a besoin {APP[b][1]}.</p></div></div></section>
<section class="band"><div class="wrap"><div class="card vedette-conseil"><span class="tag">LE CONSEIL POUR QUE ÇA DURE</span><p class="lead" style="margin-top:10px">{conseil}</p></div>
<p class="center n" style="margin-top:14px">Ces affinités se basent sur vos signes solaires. Votre ascendant et votre Lune changent beaucoup de choses : <a href="../ascendant.html">calcule ton ascendant</a>.</p></div></section>
<section class="band alt"><div class="wrap duo">
<div class="card"><span class="tag">SUR MESURE</span><h3>Ton portrait astral écrit pour toi</h3><p>Soleil, Lune, ascendant et tes dates clés sur 12 mois. Idéal aussi à offrir à ta moitié.</p><div class="prix">{PORTRAIT_PRIX}</div><a class="btn" href="../portrait.html">Découvrir le portrait</a></div>
<div class="card"><span class="tag">GUIDE 2027</span><h3>Votre année 2027 en amour</h3><p>Mois par mois, les bonnes périodes pour chaque signe, avec de vraies dates calculées.</p><div class="prix">7,90 €</div>{buy(GUIDE,"Je veux le guide 2027","btn line")}</div></div></section>
<section class="band"><div class="wrap center"><h2>Autres compatibilités</h2><p style="margin-top:10px"><b>{a} avec :</b> {autres(a)}</p>{f'<p style="margin-top:10px"><b>{b} avec :</b> {autres(b)}</p>' if a!=b else ''}<div style="margin-top:22px">{SEL("../")}</div></div></section>
{MAIL}"""
        W(f"compatibilite/{cslug(a,b)}.html", f"{duo} : compatibilité amour, amitié, travail – Planète Astro",
          f"{duo} : sont-ils compatibles ? Ce qui les rapproche, ce qui coince, et le conseil pour que ça dure. En mots simples.", c)
grille = "".join(f'<a class="signe mini" href="../signes/{slug(n)}.html"><img src="../img/signes/{slug(n)}.webp" alt="{n}" loading="lazy" width="272" height="409"></a>' for n in NOMS)
liste = "".join(f'<div class="card"><h3>{a}</h3><p>' + " · ".join(f'<a href="{cslug(*sorted([a,x], key=NOMS.index))}.html">{x}</a>' for x in NOMS) + "</p></div>" for a in NOMS)
W("compatibilite/index.html", "Compatibilité amoureuse des signes : les 78 duos – Planète Astro",
  "Compatibilité astrologique de tous les signes : amour, amitié, travail. Choisis vos deux signes et découvre ce qui vous rapproche.",
  f"""<section class="band center"><div class="wrap"><span class="eyebrow">AMOUR · AMITIÉ · TRAVAIL</span><h1>Êtes-vous compatibles ?</h1>
<p class="lead">Choisis ton signe et celui de l'autre : ce qui vous rapproche, ce qui coince, et le conseil pour que ça dure.</p><div style="margin-top:22px">{SEL("../")}</div></div></section>
<section class="band alt"><div class="wrap grid3">{liste}</div></section>{MAIL}""")

# ---------- Ascendants ----------
for n in NOMS:
    t = ASCT[n]; li = lambda xs: "".join(f"<li>{x}</li>" for x in xs)
    c = f"""<div class="wrap"><p class="fil"><a href="../index.html">Accueil</a> › <a href="../ascendant.html">Ascendant</a> › {n}</p></div>
<section class="band" style="padding-top:28px"><div class="wrap tete-signe"><img src="../img/signes/{slug(n)}.webp" alt="Ascendant {n}" width="272" height="409">
<div><span class="eyebrow">ASCENDANT {n.upper()}</span><h1>Ascendant {n}</h1><p class="lead" style="margin:10px 0 16px">{t['accroche']}</p><p>{t['impression']}</p></div></div></section>
<section class="band alt"><div class="wrap duo"><div class="card"><h3>Ton style</h3><p>{t['style']}</p></div><div class="card"><h3>Tes forces</h3><ul class="l">{li(t['forces'])}</ul><p><i>Ta phrase : « {t['mantra']} »</i></p></div></div></section>
<section class="band"><div class="wrap"><div class="card vedette-conseil center"><span class="tag">LA SUITE DANS LE GUIDE</span>
<h2 style="margin-top:10px">Ascendant {n} : en amour, au travail, tes pièges</h2><p class="lead" style="margin:10px auto 16px;max-width:620px">Le guide des 12 ascendants te dit comment ton ascendant change ta façon d'aimer, de travailler et de réagir, ce qu'il donne avec ton signe solaire, et tes dates 2027.</p>
<div class="prix">4,90 €</div>{buy(ASCG,"Je veux le guide des ascendants")}</div>
<p class="center" style="margin-top:18px"><a href="../ascendant.html">Calcule ton ascendant</a> · <a href="../signes/{slug(n)}.html">Le signe {n}</a> · Autres ascendants : {" · ".join(f'<a href="{slug(x)}.html">{x}</a>' for x in NOMS if x!=n)}</p></div></section>
{MAIL}"""
    W(f"ascendants/{slug(n)}.html", f"Ascendant {n} : ce que les autres voient de toi – Planète Astro",
      f"Ascendant {n} : la première impression que tu donnes, ton style, tes forces. En mots simples.", c)

# ---------- Horoscope de la semaine ----------
H = json.load(open(f"{R}/data/semaine.json"))
cartes = "".join(f'<div class="card" id="{slug(n)}"><h3>{INFO[n][1]} {n}</h3><p>{H["signes"][n][0]}</p><small class="n">Ton jour fort : {H["signes"][n][1]}</small></div>' for n in NOMS)
dates = "".join(f"<li><b>{d}</b> — {t}</li>" for d, t in H["dates"])
W("horoscope-semaine.html", f"Horoscope de la semaine du {H['du']} au {H['au']} – Planète Astro",
  f"Horoscope de la semaine du {H['du']} au {H['au']} pour les 12 signes : amour, travail, ton jour fort. Dates calculées.",
  f"""<section class="band center"><div class="wrap"><span class="eyebrow">HOROSCOPE DE LA SEMAINE</span><h1>Du {H['du']} au {H['au']}</h1><p class="lead">{H['intro']}</p></div></section>
<section class="band alt"><div class="wrap"><div class="card"><h3>Les dates de la semaine</h3><ul class="l">{dates}</ul></div></div></section>
<section class="band"><div class="wrap grid3">{cartes}</div></section>
<section class="band alt"><div class="wrap duo"><div class="card"><span class="tag">JANVIER 2027</span><h3>Ton mois de janvier, jour par jour</h3><p>Les dates clés de janvier pour ton signe : amour, travail, énergie.</p><div class="prix">3,90 €</div>{buy(JAN,"Je veux janvier")}</div>
<div class="card"><span class="tag">PACK</span><h3>Guide 2027 + Janvier</h3><p>Toute ton année et ton premier mois en détail.</p><div class="prix">9,90 €</div><a class="btn line" href="{PACK}">Je prends le pack</a></div></div></section>{MAIL}""", "")

# ---------- Calendrier lunaire 2027 ----------
L = json.load(open(f"{R}/data/lune2027.json"))
MOIS = ["janvier","février","mars","avril","mai","juin","juillet","août","septembre","octobre","novembre","décembre"]
JOURS = ["lun","mar","mer","jeu","ven","sam","dim"]
ICO = {"Nouvelle Lune":"🌑","Premier quartier":"🌓","Pleine Lune":"🌕","Dernier quartier":"🌗"}
SENS = {"Nouvelle Lune":"on commence","Premier quartier":"on agit","Pleine Lune":"on récolte","Dernier quartier":"on trie"}
ev = [(_dt.datetime.fromisoformat(t), n, s) for t, n, s in L["phases"]] + [(_dt.datetime.fromisoformat(t), n, s) for t, n, s in L["eclipses"]]
ev.sort()
def fd(d): return f"{JOURS[d.weekday()]} {d.day} {MOIS[d.month-1]} · {d.hour}h{d.minute:02d}"
blocs = ""
for m in range(1, 13):
    lig = "".join(f'<tr class="{"ecl" if "Éclipse" in n else ""}"><td>{ICO.get(n,"✦")}</td><td><b>{n}</b> en {s}<small>{SENS.get(n,"un moment fort : pas de grande décision")}</small></td><td>{fd(d)}</td></tr>' for d, n, s in ev if d.month == m)
    blocs += f'<div class="card mois"><h3>{MOIS[m-1].capitalize()} 2027</h3><table>{lig}</table></div>'
CAL = f"""<section class="band center"><div class="wrap"><span class="eyebrow">GRATUIT · HEURES DE PARIS</span><h1>Calendrier lunaire 2027</h1>
<p class="lead">Toutes les Nouvelles Lunes, Pleines Lunes, quartiers et éclipses de 2027, avec le signe et l'heure exacte. Calculé avec la Swiss Ephemeris.</p>
<p style="margin-top:18px"><a class="btn" href="assets/calendrier-lunaire-2027-planete-astro.pdf" download>Télécharger le PDF gratuit</a></p></div></section>
<section class="band alt"><div class="wrap"><div class="duo legende"><div class="card"><h3>Comment s'en servir ?</h3><ul class="l"><li><b>Nouvelle Lune</b> : on commence (une résolution, un projet).</li><li><b>Premier quartier</b> : on passe à l'action.</li><li><b>Pleine Lune</b> : on récolte, les émotions sont fortes.</li><li><b>Dernier quartier</b> : on trie, on lâche ce qui pèse.</li></ul></div>
<div class="card"><h3>Les éclipses 2027</h3><ul class="l">{"".join(f"<li><b>{fd(d)}</b> — {n} en {s}</li>" for d,n,s in ev if "Éclipse" in n)}</ul><small class="n">Autour d'une éclipse, évite les grandes décisions : laisse les choses se poser quelques jours.</small></div></div>
<div class="grid3 cal" style="margin-top:20px">{blocs}</div></div></section>
<section class="band"><div class="wrap duo"><div class="card"><span class="tag">GUIDE 2027</span><h3>Ton année 2027 signe par signe</h3><p>Amour, travail, argent mois par mois, avec 5 dates clés pour ton signe.</p><div class="prix">7,90 €</div>{buy(GUIDE,"Je veux mon guide 2027")}</div>
<div class="card"><span class="tag">SUR MESURE</span><h3>Tes dates à toi</h3><p>Ton portrait astral écrit pour toi, avec tes dates clés sur 12 mois.</p><div class="prix">{PORTRAIT_PRIX}</div><a class="btn line" href="portrait.html">Découvrir le portrait</a></div></div></section>{MAIL}"""
W("calendrier-lunaire-2027.html", "Calendrier lunaire 2027 gratuit (heures de Paris) – Planète Astro",
  "Calendrier lunaire 2027 : Nouvelles Lunes, Pleines Lunes, quartiers et éclipses avec le signe et l'heure exacte. PDF gratuit à télécharger.", CAL, "")

# ---------- Aimant « Tes 5 jours de chance 2027 » (10/12) — PDF générés par tools/chance_pdf.py ----------
_opts = "".join(f'<option value="{slug(n)}">{n}</option>' for n in NOMS)
W("chance.html", "Tes 5 jours de chance en 2027 – PDF gratuit | Planète Astro",
  "Reçois gratuitement tes 5 jours de chance 2027 pour ton signe : amour, argent, nouveau départ. Dates calculées.",
  f"""<section class="hero"><div class="wrap center">
<span class="eyebrow">CADEAU · PDF GRATUIT</span>
<h1>Tes 5 jours de chance en 2027</h1>
<p class="lead">Amour, argent, nouveau départ : les 5 dates de 2027 où le ciel est avec toi, calculées pour ton signe, avec un conseil simple pour chacune.</p>
<form class="mail chance" data-chance="1" onsubmit="return inscrire(event)">
<select name="signe" aria-label="Ton signe" required>{_opts}</select>
<input type="email" required placeholder="Ton adresse e-mail" aria-label="Adresse e-mail"><button class="btn">Je reçois mes 5 dates</button></form>
<small class="n">Gratuit · Tu reçois aussi la lettre du dimanche · Désinscription en un clic</small>
</div></section>
<section class="band alt"><div class="wrap center"><h2>Envie de tout ton 2027 ?</h2><p class="lead">Le Guide Horoscope 2027 : mois par mois, amour, travail, argent, 80 pages.</p>{buy(GUIDE, "Le Guide 2027 – 7,90 €")}</div></section>""", p="")
