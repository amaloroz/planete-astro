"""Génère tout le site : index, signes, ascendant, portrait, mentions. Usage : python3 tools/build.py"""
import os, sys, unicodedata
sys.path.insert(0, os.path.dirname(__file__))
from signes_data import S
from asc_block import ASC
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
slug = lambda s: unicodedata.normalize("NFD", s).encode("ascii", "ignore").decode().lower()

GUIDE = "https://payhip.com/b/Wjch3"; DEC = "https://payhip.com/b/wf3Kh"; JAN = "https://payhip.com/b/6XRQC"; PACK = "https://payhip.com/order?link=k74LT"
AMAZON = "https://amzn.eu/d/0aCrNgpk"
PORTRAIT = "https://payhip.com/b/l8VPd"; ASCG = "https://payhip.com/b/KuF6R"
PORTRAIT_PRIX = "29 €"

def buy(url, txt, cls="btn"):
    code = url.rsplit("/", 1)[-1]
    if "payhip.com/b/" in url:
        return f'<a class="{cls} payhip-buy-button" data-theme="none" data-product="{code}" href="{url}">{txt}</a>'
    return f'<a class="{cls}" href="{url}">{txt}</a>'

def page(titre, desc, corps, p=""):
    return f"""<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{titre}</title><meta name="description" content="{desc}"><meta name="robots" content="index,follow">
<meta property="og:title" content="{titre}"><meta property="og:description" content="{desc}"><meta property="og:image" content="https://planeteastro.eu/img/hero.webp">
<link rel="icon" type="image/png" sizes="48x48" href="{p}img/favicon-48.png"><link rel="icon" type="image/png" sizes="192x192" href="{p}img/favicon-192.png"><link rel="apple-touch-icon" href="{p}img/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@500;600;700&family=Lora:ital,wght@0,400;0,600;1,400&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{p}assets/style.css"></head><body>
<header><div class="wrap"><a class="logo" href="{p}index.html">✦ Planète Astro</a>
<nav><a href="{p}index.html#boutique">Boutique</a><a href="{p}portrait.html">Portrait écrit</a><a href="{p}index.html#signes">Les signes</a><a href="{p}horoscope-semaine.html">Horoscope</a><a href="{p}compatibilite/index.html">Compatibilités</a><a href="{p}ascendant.html">Ton ascendant</a><a class="btn sm" href="{p}index.html#boutique">Guide 2027</a></nav></div></header>
<main>{corps}</main>
<footer><div class="wrap"><div class="pied">
<div><b>✦ Planète Astro</b>L'astrologie en mots simples, pour mieux se comprendre au quotidien. Positions des planètes calculées avec la Swiss Ephemeris.</div>
<div><b>Boutique</b><a href="{GUIDE}">Guide Horoscope 2027</a><a href="{JAN}">Horoscope Janvier 2027</a><a href="{PACK}">Pack 2027</a><a href="{DEC}">Horoscope Décembre 2026</a><a href="{p}portrait.html">Portrait astral écrit</a><a href="{ASCG}">Guide des 12 ascendants</a><a href="{AMAZON}" rel="noopener">Le Zodiaque des menteurs</a></div>
<div><b>Gratuit</b><a href="{p}chance.html">Tes 5 jours de chance 2027</a><a href="{p}ascendant.html">Calcul d'ascendant</a><a href="{p}horoscope-semaine.html">Horoscope de la semaine</a><a href="{p}compatibilite/index.html">Compatibilités</a><a href="{p}calendrier-lunaire-2027.html">Calendrier lunaire 2027</a><a href="{p}index.html#lune">Lune du jour</a><a href="{p}index.html#lettre">Lettre du dimanche</a><a href="https://www.tiktok.com/@planete.astro" rel="noopener">TikTok @planete.astro</a></div>
<div><b>Contact</b>contact@planeteastro.eu<a href="{p}mentions-legales.html">Mentions légales</a><span style="display:block;margin-top:8px">Paiements sécurisés par Payhip (carte, PayPal).</span></div>
</div><div class="copy">© 2026 Planète Astro · L'astrologie est un outil de réflexion, pas une prédiction garantie.</div></div></footer>
<script src="https://payhip.com/payhip.js"></script><script src="{p}assets/site.js?v=2"></script></body></html>"""

def mailform(txt="Je reçois mon guide"):
    return f'<form class="mail" onsubmit="return inscrire(event)"><input type="email" required placeholder="Ton adresse e-mail" aria-label="Adresse e-mail"><button class="btn">{txt}</button></form>'

ICON = {"lock":'<svg viewBox="0 0 24 24"><rect x="4" y="10" width="16" height="11" rx="2"/><path d="M8 10V7a4 4 0 0 1 8 0v3"/></svg>',
 "dl":'<svg viewBox="0 0 24 24"><path d="M12 3v12m-5-5 5 5 5-5M4 20h16"/></svg>',
 "star":'<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><path d="M12 3v18M3 12h18M6 6l12 12M18 6 6 18"/></svg>',
 "mail":'<svg viewBox="0 0 24 24"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></svg>'}
CONF = f"""<section class="band alt" style="padding-block:34px"><div class="wrap confiance">
<div>{ICON['lock']}<p><b>Paiement sécurisé</b><span>Carte bancaire ou PayPal via Payhip.</span></p></div>
<div>{ICON['dl']}<p><b>Téléchargement immédiat</b><span>Ton PDF arrive par e-mail, lisible sur téléphone.</span></p></div>
<div>{ICON['star']}<p><b>Dates calculées</b><span>Positions réelles des planètes (Swiss Ephemeris, NASA).</span></p></div>
<div>{ICON['mail']}<p><b>Une vraie personne</b><span>Une question ? contact@planeteastro.eu</span></p></div>
</div></section>"""

# ---------- Accueil ----------
signes_grid = "".join(f'<a class="signe" href="signes/{slug(n)}.html"><img src="img/signes/{slug(n)}.webp" alt="{n}" loading="lazy" width="272" height="409"><span>{d}</span></a>' for n,g,d,*_ in S)
INDEX = f"""
<section class="hero"><div class="wrap">
<span class="eyebrow">ASTROLOGIE · EN MOTS SIMPLES</span>
<h1>Ton ciel, enfin expliqué simplement</h1>
<div class="raccourcis"><a href="chance.html"><b>🍀 Mes jours de chance 2027</b></a><a href="ascendant.html">✦ Mon ascendant</a><a href="#signes">♈︎ Mon signe</a><a href="horoscope-semaine.html">☾ Horoscope semaine</a><a href="compatibilite/index.html">♡ Compatibilité</a><a href="#boutique">★ Boutique</a><a href="portrait.html">✎ Portrait</a></div>
<p class="lead">Chaque semaine, ce que les astres disent de ta vie de tous les jours : amour, travail, énergie. Reçois tout de suite ton mini-guide <b>« Ton 2027 en 8 dates »</b>, offert.</p>
<div class="center">{mailform()}</div>
<div class="preuves"><span>Gratuit</span><span>1 lettre le dimanche</span><span>Désinscription en un clic</span></div>
</div></section>
{CONF}
<section class="band alt" id="chance"><div class="wrap center">
<span class="eyebrow">CADEAU · GRATUIT</span><h2>🍀 Tes 5 jours de chance en 2027</h2>
<p class="lead">Les 5 dates de l'année où le ciel te donne un coup de pouce, calculées pour ton signe : amour, argent, nouveaux départs. Ton PDF s'affiche tout de suite.</p>
<p><a class="btn" href="chance.html">Je découvre mes 5 jours de chance</a></p>
<p><small>Tu viens de TikTok et tu as écrit CHANCE ? C'est ici ✨</small></p>
</div></section>
<section class="band" id="boutique"><div class="wrap">
<div class="center"><span class="eyebrow">LA BOUTIQUE</span><h2>Les guides Planète Astro</h2><p class="lead">Des PDF clairs, faits pour être lus sur téléphone, avec de vraies dates calculées.</p></div>
<div class="card vedette" style="margin-bottom:22px">
<div class="couv"><img src="img/signes/capricorne.webp" alt=""><b>2027</b><i>HOROSCOPE · 12 SIGNES</i><i style="font-size:.7rem;margin-top:14px">PLANÈTE ASTRO</i></div>
<div><span class="tag">NOUVEAU · ANNÉE 2027</span><h2 style="margin-bottom:6px">Horoscope 2027 – le guide complet des 12 signes</h2>
<div class="prix">7,90 €</div>
<ul class="l"><li>Ton année signe par signe : amour, travail, argent, énergie</li><li>Le mois par mois et tes 5 dates clés</li><li>Le calendrier 2027 : Lunes, éclipses, rétrogrades</li><li>80 pages, lisibles sur téléphone, en mots simples</li></ul>
<div style="display:flex;flex-wrap:wrap;gap:10px">{buy(GUIDE,"Je veux mon guide 2027")}{buy(PACK,"Pack Guide + Janvier – 9,90 €","btn line")}</div>
<p class="paiement">Pack : 9,90 € au lieu de 11,80 € · Paiement sécurisé · Téléchargement immédiat · PDF à usage personnel</p></div></div>
<div class="grid3">
<div class="card prod"><div class="vis"><img src="img/signes/capricorne.webp" alt="" loading="lazy" style="object-position:center 30%"></div><span class="tag">NOUVEAU · JANVIER</span><h3>Horoscope Janvier 2027</h3><div class="prix">3,90 €</div><p>Ton mois semaine par semaine : Nouvelle Lune du 7, Mars qui ralentit, Pleine Lune du 22. 28 pages.</p><br>{buy(JAN,"Je le veux")}</div>
<div class="card prod"><div class="vis"><img src="img/signes/sagittaire.webp" alt="" loading="lazy"></div><span class="tag">DÉCEMBRE</span><h3>Horoscope Décembre 2026</h3><div class="prix">3,90 €</div><p>Ton mois semaine par semaine, avec la Pleine Lune de la veille de Noël. 29 pages.</p><br>{buy(DEC,"Je le veux")}</div>
<div class="card prod"><div class="vis"><img src="img/signes/balance.webp" alt="" loading="lazy"></div><span class="tag">NOUVEAU · ASCENDANT</span><h3>Ton ascendant – les 12 expliqués</h3><div class="prix">4,90 €</div><p>Ce que ton ascendant dit de toi (et de tes proches), avec tes dates clés 2027. 51 pages.</p><br>{buy(ASCG,"Je le veux")}</div>
<div class="card prod" style="border-color:var(--or)"><div class="vis"><img src="img/signes/vierge.webp" alt="" loading="lazy"></div><span class="tag">SUR MESURE</span><h3>Ton portrait astral, écrit pour toi</h3><div class="prix">{PORTRAIT_PRIX}</div><p>Un texte unique et personnalisé : ton Soleil, ta Lune, ton ascendant, et tes dates clés sur 12 mois avec un conseil pour chacune.</p><br><a class="btn" href="portrait.html">Découvrir</a></div>
<div class="card prod"><div class="vis contain"><img src="img/livre-zodiaque-menteurs.webp" alt="Couverture du roman Le Zodiaque des menteurs, Amelle Rozki" loading="lazy"></div><span class="tag">LIVRE · ROMAN</span><h3>Le Zodiaque des menteurs</h3><div class="prix" style="font-size:1.1rem">Tome 1 · Amelle Rozki</div><p>Douze appartements, douze signes, un seul menteur. Un polar cosy sous le soleil de la Côte d'Azur.</p><br><a class="btn line" href="{AMAZON}" rel="noopener">Voir sur Amazon</a></div>
</div></div></section>
<section class="band alt" id="lune"><div class="wrap"><div class="lune">
<div class="moon" id="moon"><i></i></div>
<div><span class="eyebrow" id="l-date">LUNE DU JOUR</span><h2 id="l-titre">Lune du jour</h2><p id="l-txt"></p><small class="n" id="l-next"></small></div>
</div></div></section>
<section class="band"><div class="wrap"><div class="center"><span class="eyebrow">GRATUIT</span><h2>À lire tout de suite</h2></div>
<div class="grid3" style="margin-top:22px"><a class="card lienc" href="horoscope-semaine.html"><span class="tag">CHAQUE SEMAINE</span><h3>Horoscope de la semaine</h3><p>Les dates de la semaine et ton jour fort, pour les 12 signes.</p></a>
<a class="card lienc" href="compatibilite/index.html"><span class="tag">78 DUOS</span><h3>Êtes-vous compatibles ?</h3><p>Amour, amitié, travail : ce qui vous rapproche et ce qui coince.</p></a>
<a class="card lienc" href="calendrier-lunaire-2027.html"><span class="tag">PDF OFFERT</span><h3>Calendrier lunaire 2027</h3><p>Toutes les Nouvelles et Pleines Lunes, avec le signe et l'heure.</p></a></div></div></section>
<section class="band" id="signes"><div class="wrap">
<div class="center"><span class="eyebrow">LES 12 SIGNES</span><h2>Trouve ton signe</h2><p class="lead">Ce qui te rend unique, en amour comme au travail.</p></div>
<div class="signes">{signes_grid}</div></div></section>
<section class="band alt"><div class="wrap appel">
<div><span class="eyebrow">OUTIL GRATUIT</span><h2 style="margin:0">Connais-tu ton ascendant ?</h2><p class="lead">Il dit comment les autres te voient. Calcul précis en 10 secondes.</p></div>
<a class="btn" href="ascendant.html">Calculer mon ascendant</a></div></section>
<section class="band center" id="lettre"><div class="wrap">
<span class="eyebrow">LA LETTRE DU DIMANCHE</span><h2>Ta semaine, chaque dimanche</h2>
<p class="lead">L'horoscope de la semaine pour ton signe, en mots simples. Et tout de suite, ton mini-guide « Ton 2027 en 8 dates ».</p>
{mailform("Je m'inscris")}<small class="n">Gratuit · Zéro spam · Désinscription en un clic</small></div></section>
<script>
{{const DEF={{"date":"2026-12-09","phase":"Nouvelle Lune","illumination":0,"signe":"Sagittaire","ambiance":"besoin d'air et d'horizon : bouge !","prochaine_nouvelle":"7 janvier à 21h24","prochaine_pleine":"24 décembre à 2h28"}};
function lune(L){{const d=new Date(L.date+"T12:00");document.getElementById("l-date").textContent="LUNE DU "+d.toLocaleDateString("fr-FR",{{weekday:"long",day:"numeric",month:"long"}}).toUpperCase();
document.getElementById("l-titre").textContent=L.phase+" en "+L.signe;
document.getElementById("l-txt").textContent="Aujourd'hui, la Lune est en "+L.signe+" : "+L.ambiance;
document.getElementById("l-next").textContent="Prochaine Pleine Lune : "+L.prochaine_pleine+" · Prochaine Nouvelle Lune : "+L.prochaine_nouvelle;
document.querySelector("#moon i").style.clipPath="inset(0 0 0 "+(100-L.illumination)+"%)";}}
fetch("data/jour.json").then(r=>r.json()).then(lune).catch(()=>lune(DEF));}}
</script>"""
open(f"{R}/index.html","w").write(page("Planète Astro – Horoscope et astrologie en mots simples","Horoscope de la semaine, Lune du jour, calcul d'ascendant gratuit et guides d'astrologie en PDF. Mini-guide 2027 offert.",INDEX))

# ---------- Signes ----------
MAIL = f'<section class="band center alt"><div class="wrap"><h2>Ton 2027 en 8 dates</h2><p class="lead">Reçois ton mini-guide gratuit et l\'horoscope de la semaine chaque dimanche.</p>{mailform()}<small class="n">Désinscription en un clic. Zéro spam.</small></div></section>'
os.makedirs(f"{R}/signes", exist_ok=True)
for n,g,d,el,pl,portrait,forces,travers,amour,travail,duos in S:
    li = lambda xs: "".join(f"<li>{x}</li>" for x in xs)
    lien = lambda x: f'<a href="{slug(x)}.html">{x}</a>'
    c = f"""<div class="wrap"><p class="fil"><a href="../index.html">Accueil</a> › <a href="../index.html#signes">Signes</a> › {n}</p></div>
<section class="band" style="padding-top:28px"><div class="wrap tete-signe"><img src="../img/signes/{slug(n)}.webp" alt="{n}" width="272" height="409">
<div><span class="eyebrow">{el.upper()} · {pl.upper()}</span><h1>{n}</h1><p class="lead" style="margin:10px 0 16px">Du {d}</p><p>{portrait}</p></div></div></section>
<section class="band alt"><div class="wrap duo"><div class="card"><h3>Ses forces</h3><ul class="l">{li(forces)}</ul></div><div class="card"><h3>Ses petits travers</h3><ul class="l">{li(travers)}</ul></div>
<div class="card"><h3>En amour</h3><p>{amour}</p></div><div class="card"><h3>Au travail</h3><p>{travail}</p></div></div></section>
<section class="band"><div class="wrap duo">
<div class="card"><span class="tag">GUIDE 2027</span><h3>Ton année 2027, {n}</h3><p>Amour, travail, argent, mois par mois et 5 dates clés pour le {n}.</p><div class="prix">7,90 €</div>{buy(GUIDE,"Je veux mon guide 2027")}</div>
<div class="card"><span class="tag">SUR MESURE</span><h3>Va plus loin que ton signe</h3><p>Ton portrait astral écrit pour toi : Soleil, Lune et ascendant réunis.</p><div class="prix">{PORTRAIT_PRIX}</div><a class="btn line" href="../portrait.html">Découvrir le portrait</a></div>
</div><p class="center" style="margin-top:22px">Ses meilleurs duos : {" · ".join(f'<a href="../compatibilite/{"-".join(slug(y) for y in sorted([n,x], key=[q[0] for q in S].index))}.html">{n} et {x}</a>' for x in duos)} · <a href="../compatibilite/index.html">Toutes les compatibilités</a> · <a href="../ascendants/{slug(n)}.html">Ascendant {n}</a> · <a href="../ascendant.html">Calcule ton ascendant</a></p></section>
{MAIL}"""
    open(f"{R}/signes/{slug(n)}.html","w").write(page(f"{n} ({d}) : caractère, amour, travail – Planète Astro",
        f"Le {n} en mots simples : ses forces, ses petits travers, en amour, au travail et ses meilleurs duos.", c, "../"))

# ---------- Ascendant ----------
open(f"{R}/ascendant.html","w").write(page("Calcule ton ascendant gratuitement – Planète Astro","Calcule ton ascendant en 10 secondes avec ta date, ton heure et ta ville de naissance. Gratuit.",
  '<div class="wrap">'+ASC.replace('<section class="hero" style="padding-bottom:10px">','<section class="band center" style="padding-bottom:10px">').replace('<section class="cta" id="suite" hidden><div class="card">','<section class="cta" id="suite" hidden><div class="card center" style="margin-top:20px">')
  .replace('</script>','</script>')+f'<section class="band" style="padding-bottom:0"><div class="card appel"><div><span class="tag">GUIDE · 4,90 €</span><h3>Tout sur ton ascendant (et celui de tes proches) + tes dates 2027</h3></div>{buy(ASCG,"Je découvre le guide")}</div></section><section class="band"><div class="card appel"><div><span class="tag">SUR MESURE</span><h3>Ton ascendant, ta Lune, ton Soleil… réunis dans un texte écrit pour toi</h3></div><a class="btn" href="portrait.html">Mon portrait astral – {PORTRAIT_PRIX}</a></div></section></div>'))

# ---------- Portrait écrit ----------
PT = f"""<section class="band"><div class="wrap vedette">
<img src="img/signes/vierge.webp" alt="" style="max-width:300px;margin:auto;border-radius:16px;border:1px solid var(--or)">
<div><span class="eyebrow">SUR MESURE · TEXTE ORIGINAL</span><h1>Ton portrait astral, écrit pour toi</h1>
<p class="lead" style="margin:14px 0">Un texte écrit pour toi seul·e, <b>avec ton prénom</b>, à partir de ta date, ton heure et ton lieu de naissance. Et surtout : <b>tes dates clés sur les 12 mois qui suivent ta commande</b>, chacune avec un conseil pour en profiter.</p>
<div class="prix">{PORTRAIT_PRIX}</div><a class="btn" href="{PORTRAIT}">Commander mon portrait</a>
<p class="paiement">PDF d'environ 15 pages · Livré sous 7 jours · Paiement sécurisé · Idéal en cadeau</p></div></div></section>
<section class="band alt"><div class="wrap"><h2 class="center">Ce que tu reçois</h2><br><div class="duo">
<div class="card"><h3>Qui tu es</h3><ul class="l"><li>Ton Soleil : ce qui te fait avancer</li><li>Ta Lune : ce dont ton cœur a besoin</li><li>Ton ascendant : l'image que tu donnes</li><li>En amour : ce que tu cherches vraiment</li><li>Au travail et avec l'argent : tes vrais talents</li></ul></div>
<div class="card"><h3>Tes 12 prochains mois</h3><ul class="l"><li>Tes périodes de chance et d'élan</li><li>Les moments propices à une rencontre</li><li>Les périodes de fatigue à ménager</li><li>Tes nouveaux départs et tes moments de bilan</li><li>Pour chaque date : un conseil et un mot d'encouragement</li></ul></div>
</div>
<div class="card" style="margin-top:20px;max-width:760px;margin-inline:auto"><span class="tag">EXEMPLE D'EXTRAIT</span>
<p><b class="or2">Du 3 au 27 mai — une rencontre possible.</b> Sophie, Vénus traverse ton ciel des amours : tu rayonnes sans faire d'effort. Accepte les invitations, même celles qui ne te tentent pas : c'est souvent là que la vie te surprend. <i>Tu mérites qu'on te regarde comme tu regardes les autres.</i></p>
<p><b class="or2">Autour du 14 septembre — fatigue à ménager.</b> Ton énergie baisse : ce n'est pas de la faiblesse, c'est ton corps qui te demande une pause. Dis non une fois de plus cette semaine-là. <i>Te reposer, c'est aussi avancer.</i></p>
<small class="n">Extrait fictif pour montrer le style : ton portrait est calculé et écrit à partir de tes propres dates.</small></div>
<p class="center" style="margin-top:18px;color:var(--mut)">Environ 15 pages en PDF, à garder ou à offrir. Positions calculées avec la Swiss Ephemeris.</p></div></section>
<section class="band"><div class="wrap"><h2 class="center">Comment ça marche</h2><br><div class="etapes">
<div><h3>Tu commandes</h3><p>Paiement sécurisé en ligne.</p></div>
<div><h3>Tu envoies tes infos</h3><p>Ton prénom, ta date, ton heure et ta ville de naissance, par simple e-mail à contact@planeteastro.eu (la fiche reçue après paiement t'explique tout).</p></div>
<div><h3>Tu reçois ton portrait</h3><p>Ton texte en PDF, dans ta boîte mail, sous 7 jours.</p></div>
</div></div></section>
<section class="band alt"><div class="wrap" style="max-width:760px"><h2 class="center">Questions fréquentes</h2>
<details><summary>Je ne connais pas mon heure de naissance</summary><p>Elle figure sur ton acte de naissance intégral (demande gratuite à ta mairie de naissance). Sans heure, le portrait reste possible mais sans l'ascendant : dis-le simplement dans ton e-mail.</p></details>
<details><summary>Est-ce une consultation ou de la voyance ?</summary><p>Non. C'est un texte écrit, une œuvre originale à lire et à garder. Il n'y a ni rendez-vous ni prédiction.</p></details>
<details><summary>Puis-je l'offrir ?</summary><p>Oui : envoie les informations de la personne et son prénom, le portrait sera écrit pour elle.</p></details>
<details><summary>Mes données sont-elles protégées ?</summary><p>Tes informations servent uniquement à écrire ton portrait. Elles ne sont jamais revendues.</p></details>
</div></section>
<section class="band center"><div class="wrap"><h2>Prêt·e à lire ton ciel ?</h2><a class="btn" href="{PORTRAIT}">Commander mon portrait – {PORTRAIT_PRIX}</a>
<small class="n">L'astrologie est un outil de réflexion, pas une prédiction garantie.</small></div></section>"""
open(f"{R}/portrait.html","w").write(page("Portrait astral écrit pour toi – Planète Astro","Ton portrait astral écrit à partir de ta date, heure et lieu de naissance : Soleil, Lune, ascendant, amour et travail. PDF sous 7 jours.",PT))

# ---------- Mentions ----------
ML = """<section class="band"><div class="wrap" style="max-width:820px"><div class="card"><h1>Mentions légales</h1><br>
<h3>Éditeur du site</h3><p>Planète Astro est édité par Maxime ZANCHI, artiste-auteur (nom commercial : vert2go).<br>SIREN : 510 572 209 · Contact : contact@planeteastro.eu<br>Directeur de la publication : Maxime ZANCHI.</p><br>
<h3>Hébergement</h3><p>GitHub Pages – GitHub, Inc., 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, États-Unis.</p><br>
<h3>Ventes</h3><p>Les guides PDF et le portrait astral écrit sont vendus via Payhip, qui gère le paiement, la TVA et l'envoi des fichiers. Le livre « Le Zodiaque des menteurs » est vendu par Amazon.</p><br>
<h3>Données personnelles</h3><p>Ton adresse e-mail sert uniquement à t'envoyer le mini-guide et la lettre de Planète Astro. Elle est gérée par MailerLite et n'est jamais revendue. Tu peux te désinscrire à tout moment depuis chaque e-mail, ou demander la suppression de tes données à l'adresse de contact. Les informations de naissance envoyées pour un portrait servent uniquement à l'écrire. Le calculateur d'ascendant fonctionne dans ton navigateur : rien n'est enregistré. Ce site n'utilise pas de cookies publicitaires.</p><br>
<h3>Propriété intellectuelle</h3><p>Textes, guides, portraits et visuels © Planète Astro. Reproduction interdite sans accord.</p><br>
<h3>Avertissement</h3><p>L'astrologie est un outil de réflexion, pas une prédiction garantie. Elle ne remplace pas un avis médical, juridique ou financier.</p></div></div></section>"""
open(f"{R}/mentions-legales.html","w").write(page("Mentions légales – Planète Astro","Mentions légales du site Planète Astro.",ML))
print("ok")

exec(open(os.path.join(os.path.dirname(__file__),"extras.py")).read())

# ---------- SEO ----------
import datetime
urls=["","ascendant.html","portrait.html","mentions-legales.html"]+[f"signes/{slug(n)}.html" for n,*_ in S]+[u.replace("/index.html","/") for u in EXTRA_URLS]
today=datetime.date.today().isoformat()
open(f"{R}/sitemap.xml","w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+"".join(f"<url><loc>https://planeteastro.eu/{u}</loc><lastmod>{today}</lastmod></url>\n" for u in urls)+"</urlset>\n")
open(f"{R}/robots.txt","w").write("User-agent: *\nAllow: /\nSitemap: https://planeteastro.eu/sitemap.xml\n")

# SEO : URL canonique + données structurées (ajouté en fin de génération)
import glob, json as _j
LD = {"@context":"https://schema.org","@graph":[
 {"@type":"WebSite","name":"Planète Astro","url":"https://planeteastro.eu/","inLanguage":"fr"},
 {"@type":"Organization","name":"Planète Astro","url":"https://planeteastro.eu/","logo":"https://planeteastro.eu/img/hero.webp",
  "sameAs":["https://www.tiktok.com/@planete.astro","https://payhip.com/PlaneteAstro"]}]}
for f in glob.glob(f"{R}/**/*.html",recursive=True):
    rel=f[len(R)+1:]
    if rel.startswith("google"): continue
    url="https://planeteastro.eu/"+("" if rel=="index.html" else rel.replace("index.html",""))
    h=open(f).read()
    if 'rel="canonical"' in h: continue
    extra=f'<link rel="canonical" href="{url}"><meta property="og:url" content="{url}">'
    if rel=="index.html": extra+='<script type="application/ld+json">'+_j.dumps(LD,ensure_ascii=False)+'</script>'
    open(f,"w").write(h.replace("</head>",extra+"</head>",1))

# Compteur de visites GoatCounter (sans cookies, pas de bandeau RGPD) — compte « planeteastro »
GC='<script data-goatcounter="https://planeteastro.goatcounter.com/count" async src="//gc.zgo.at/count.js"></script>'
for f in glob.glob(f"{R}/**/*.html",recursive=True):
    if f[len(R)+1:].startswith("google"): continue
    h=open(f).read()
    if "goatcounter" not in h: open(f,"w").write(h.replace("</head>",GC+"</head>",1))
