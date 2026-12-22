# Accueil (refonte 14/12/2026, inspirée de la structure d'horoscope.fr, identité marine/or gardée).
# Exécuté par build.py : utilise S, slug, buy, mailform, CONF, GUIDE, PACK, JAN, DEC, ASCG, AMAZON, PORTRAIT_PRIX.
import json as _json
SEM = _json.load(open(f"{R}/data/semaine.json"))
def _court(t, n=118):
    return t if len(t) <= n else t[:t.rfind(" ", 0, n)] + "…"
_grille = "".join(f'''<a class="sg" href="horoscope-semaine.html#{slug(n)}">
<div class="sg-img"><img src="img/signes/{slug(n)}.webp" alt="" loading="lazy" width="272" height="409"><span class="sg-gl">{g}&#xFE0E;</span></div>
<div class="sg-txt"><h3>{n}</h3><small>{d}</small><p>{_court(SEM["signes"][n][0])}</p><span class="sg-fort">★ Jour fort : {SEM["signes"][n][1]}</span><span class="sg-lire">Lire mon horoscope →</span></div></a>''' for n, g, d, *_ in S)
_chips = "".join(f'<a href="horoscope-semaine.html#{slug(n)}">{g}&#xFE0E; {n}</a>' for n, g, *_ in S)
_dates = "".join(f"<li><b>{j}</b> — {t}</li>" for j, t in SEM["dates"][:4])
_rub = [("horoscope-semaine.html", "☾", "Horoscope de la semaine", "Tes dates et ton jour fort, chaque semaine.", "Lire"),
        ("compatibilite/index.html", "♡", "Compatibilité amoureuse", "78 duos : amour, amitié, travail.", "Tester"),
        ("ascendant.html", "✦", "Calcul d'ascendant", "Gratuit, précis, en 10 secondes.", "Calculer"),
        ("chance.html", "🍀", "Tes jours de chance 2027", "5 dates pour ton signe, PDF offert.", "Découvrir"),
        ("calendrier-lunaire-2027.html", "◐", "Calendrier lunaire 2027", "Nouvelles et Pleines Lunes, PDF offert.", "Voir"),
        ("portrait.html", "✎", "Portrait astral écrit", "Un texte unique, écrit pour toi.", "Découvrir")]
_rubs = "".join(f'<a class="rub" href="{u}"><i>{ic}</i><h3>{t}</h3><p>{d}</p><span>{c} →</span></a>' for u, ic, t, d, c in _rub)

INDEX = f"""
<section class="une"><div class="wrap">
<div class="une-tete"><span class="eyebrow">HOROSCOPE GRATUIT · DU {SEM['du'].upper()} AU {SEM['au'].upper()}</span>
<h1>Horoscope de la semaine</h1>
<p class="lead">Amour, travail, énergie : ce que le ciel te réserve cette semaine, signe par signe, en mots simples. Clique sur ton signe.</p></div>
<div class="chips">{_chips}</div>
<div class="sgs" id="signes">{_grille}</div>
</div></section>

<section class="fetes"><div class="wrap fetes-in">
<div class="fetes-flocons" aria-hidden="true">❄ ✦ ❄ ✧ ❄ ✦</div>
<div><span class="eyebrow">SPÉCIAL FÊTES · IDÉE CADEAU</span>
<h2>Offre (ou offre-toi) ton année 2027</h2>
<p>Le guide complet des 12 signes : ton année mois par mois, tes 5 dates clés, les Lunes et rétrogrades. 80 pages, à lire sur téléphone dès ce soir.</p>
<div class="fetes-btn">{buy(GUIDE,"Mon guide 2027 – 7,90 €")}{buy(PACK,"Pack Guide + Janvier – 9,90 €","btn line")}</div></div>
<div class="couv fetes-couv"><img src="img/signes/capricorne.webp" alt=""><b>2027</b><i>HOROSCOPE · 12 SIGNES</i></div>
</div></section>

<section class="band"><div class="wrap"><div class="appel" style="margin-bottom:20px"><div><span class="eyebrow">LE JOURNAL</span><h2 style="margin:0">L'actualité du ciel</h2></div><a class="btn line sm" href="journal/index.html">Tous les articles →</a></div>
<div class="grid3">{"".join(jcarte(a) for a in JOURNAL[:4])}</div></div></section>
<section class="band" style="padding-top:0"><div class="wrap actu">
<div class="card actu-sem"><span class="tag">ACTUALITÉ ASTRALE</span><h2>Le ciel de la semaine</h2>
<p>{SEM['intro']}</p><ul class="l">{_dates}</ul><a class="btn line sm" href="horoscope-semaine.html">Toutes les dates de la semaine →</a></div>
<div class="card actu-lune" id="lune"><span class="tag" id="l-date">LUNE DU JOUR</span>
<div class="moon" id="moon"><i></i></div><h3 id="l-titre">Lune du jour</h3><p id="l-txt"></p><small class="n" id="l-next"></small></div>
</div></section>

<section class="band alt"><div class="wrap"><div class="center"><span class="eyebrow">GRATUIT</span><h2>Explore ton ciel</h2></div>
<div class="rubs">{_rubs}</div></div></section>

<section class="band" id="boutique"><div class="wrap">
<div class="center"><span class="eyebrow">LA BOUTIQUE</span><h2>Les guides Planète Astro</h2><p class="lead">Des PDF clairs, faits pour être lus sur téléphone, avec de vraies dates calculées.</p></div>
<div class="grid3">
<div class="card prod"><div class="vis"><img src="img/signes/capricorne.webp" alt="" loading="lazy" style="object-position:center 30%"></div><span class="tag">NOUVEAU · JANVIER</span><h3>Horoscope Janvier 2027</h3><div class="prix">3,90 €</div><p>Ton mois semaine par semaine : Nouvelle Lune du 7, Mars qui ralentit, Pleine Lune du 22. 28 pages.</p><br>{buy(JAN,"Je le veux")}</div>
<div class="card prod"><div class="vis"><img src="img/signes/balance.webp" alt="" loading="lazy"></div><span class="tag">ASCENDANT</span><h3>Ton ascendant – les 12 expliqués</h3><div class="prix">4,90 €</div><p>Ce que ton ascendant dit de toi (et de tes proches), avec tes dates clés 2027. 51 pages.</p><br>{buy(ASCG,"Je le veux")}</div>
<div class="card prod" style="border-color:var(--or)"><div class="vis"><img src="img/signes/vierge.webp" alt="" loading="lazy"></div><span class="tag">SUR MESURE</span><h3>Ton portrait astral, écrit pour toi</h3><div class="prix">{PORTRAIT_PRIX}</div><p>Ton Soleil, ta Lune, ton ascendant, et tes dates clés sur 12 mois avec un conseil pour chacune.</p><br><a class="btn" href="portrait.html">Découvrir</a></div>
<div class="card prod"><div class="vis"><img src="img/signes/sagittaire.webp" alt="" loading="lazy"></div><span class="tag">DÉCEMBRE</span><h3>Horoscope Décembre 2026</h3><div class="prix">3,90 €</div><p>Ton mois semaine par semaine, avec la Pleine Lune de la veille de Noël. 29 pages.</p><br>{buy(DEC,"Je le veux")}</div>
<div class="card prod"><div class="vis contain"><img src="img/livre-zodiaque-menteurs.webp" alt="Couverture du roman Le Zodiaque des menteurs, Amelle Rozki" loading="lazy"></div><span class="tag">LIVRE · ROMAN</span><h3>Le Zodiaque des menteurs</h3><div class="prix" style="font-size:1.1rem">Tome 1 · Amelle Rozki</div><p>Douze appartements, douze signes, un seul menteur. Un polar cosy sous le soleil de la Côte d'Azur.</p><br><a class="btn line" href="{AMAZON}" rel="noopener">Voir sur Amazon</a></div>
</div><p class="paiement center">Paiement sécurisé · Téléchargement immédiat · PDF à usage personnel</p></div></section>

<section class="band alt" id="lettre"><div class="wrap club">
<div><span class="eyebrow">LE CERCLE PLANÈTE ASTRO · GRATUIT</span><h2>Rejoins le Cercle</h2>
<ul class="l"><li>Ton mini-guide « Ton 2027 en 8 dates », tout de suite</li><li>L'horoscope de la semaine chaque dimanche matin</li><li>Les dates fortes du mois avant tout le monde</li><li>Les nouveautés et offres de la boutique en premier</li></ul></div>
<div class="club-form">{mailform("Je rejoins le Cercle")}<small class="n">Gratuit · 1 lettre le dimanche · Désinscription en un clic</small></div>
</div></section>
{CONF}
<section class="band"><div class="wrap apropos">
<h2>Planète Astro, l'astrologie en mots simples</h2>
<p>Planète Astro t'explique ton ciel sans jargon : ce que les planètes changent dans ta vie de tous les jours, en amour, au travail et dans ton énergie. Chaque semaine, l'horoscope des 12 signes donne des dates précises et ton jour fort, pour savoir quand agir et quand souffler.</p>
<p>Toutes les dates sont calculées à partir des positions réelles des planètes (Swiss Ephemeris). Tu trouveras aussi le portrait de chaque signe, le calcul gratuit de ton ascendant, la compatibilité amoureuse des 78 duos et le calendrier lunaire 2027. Retrouve Planète Astro chaque jour sur <a href="https://www.tiktok.com/@planete.astro" rel="noopener">TikTok @planete.astro</a>.</p>
</div></section>
<script>
{{const DEF={{"date":"2026-12-14","phase":"Lune croissante","illumination":22,"signe":"Verseau","ambiance":"idées neuves : sors de l'habitude.","prochaine_nouvelle":"7 janvier à 21h24","prochaine_pleine":"24 décembre à 2h28"}};
function lune(L){{var n=new Date(),k=n.getFullYear()+"-"+("0"+(n.getMonth()+1)).slice(-2)+"-"+("0"+n.getDate()).slice(-2);L=(L.jours&&L.jours[k])||L;const d=new Date(L.date+"T12:00");document.getElementById("l-date").textContent="LUNE DU "+d.toLocaleDateString("fr-FR",{{weekday:"long",day:"numeric",month:"long"}}).toUpperCase();
document.getElementById("l-titre").textContent=L.phase+" en "+L.signe;
document.getElementById("l-txt").textContent="Aujourd'hui, la Lune est en "+L.signe+" : "+L.ambiance;
document.getElementById("l-next").textContent="Pleine Lune : "+L.prochaine_pleine+" · Nouvelle Lune : "+L.prochaine_nouvelle;
document.querySelector("#moon i").style.clipPath="inset(0 0 0 "+(100-L.illumination)+"%)";}}
fetch("data/jour.json").then(r=>r.json()).then(lune).catch(()=>lune(DEF));}}
</script>"""
