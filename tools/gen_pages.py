"""Génère les pages du site : signes/*.html, ascendant.html, mentions-legales.html. Usage : python3 tools/gen_pages.py"""
import os, unicodedata
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
slug = lambda s: unicodedata.normalize("NFD", s).encode("ascii", "ignore").decode().lower()

S = [
 ("Bélier","♈","21 mars – 19 avril","Feu","Mars",
  "Le Bélier fonce d'abord et réfléchit ensuite. C'est celui qui lance la soirée, le projet, la dispute… et qui l'a déjà oubliée une heure après. Il déteste attendre et adore les défis.",
  ["Courageux, il ose ce que les autres repoussent","Franc : avec lui, tu sais où tu en es","Une énergie qui entraîne tout le monde"],
  ["S'énerve vite (et redescend aussi vite)","Commence dix choses, en finit trois","A du mal à écouter jusqu'au bout"],
  "Il aime la conquête et les déclarations directes. Il lui faut quelqu'un qui le suive… sans se laisser marcher dessus.",
  "Parfait pour démarrer, convaincre, débloquer. Moins pour les tâches longues et répétitives.",
  ["Lion","Sagittaire","Gémeaux"]),
 ("Taureau","♉","20 avril – 20 mai","Terre","Vénus",
  "Le Taureau aime ce qui est bon, beau et sûr : un bon repas, un plaid, des gens fidèles. Il avance lentement mais ne lâche jamais rien. Le bousculer ? Mauvaise idée.",
  ["Fiable : il tient parole","Patient et calme dans la tempête","Sait profiter des petits plaisirs"],
  ["Têtu comme… un Taureau","N'aime pas le changement","Peut être jaloux de ce qu'il aime"],
  "Fidèle et tendre, il montre son amour par des gestes concrets : un plat, un cadeau, une présence. Il lui faut de la stabilité.",
  "Solide, régulier, doué pour l'argent et tout ce qui se construit dans la durée.",
  ["Vierge","Capricorne","Cancer"]),
 ("Gémeaux","♊","21 mai – 20 juin","Air","Mercure",
  "Le Gémeaux a toujours une histoire à raconter et trois onglets ouverts dans la tête. Curieux de tout, il s'ennuie vite et change d'avis aussi souvent que de playlist.",
  ["Drôle et vif d'esprit","S'adapte à tout et à tout le monde","Apprend très vite"],
  ["Se disperse facilement","Peut sembler léger ou distrait","Indécis (le choix du resto, un drame)"],
  "Il tombe amoureux d'un esprit avant un visage. Pour le garder : des conversations, du rire et de la nouveauté.",
  "Brillant pour communiquer, vendre, écrire, relier les gens. Moins pour la routine.",
  ["Balance","Verseau","Bélier"]),
 ("Cancer","♋","21 juin – 22 juillet","Eau","la Lune",
  "Le Cancer ressent tout, très fort. Il protège les siens comme un trésor et se souvient de chaque détail : ton anniversaire, ton plat préféré… et la phrase qui l'a blessé en 2019.",
  ["Attentionné et protecteur","Une intuition étonnante","Fidèle en amitié comme en amour"],
  ["Susceptible","Se replie dans sa carapace quand ça ne va pas","A du mal à tourner la page"],
  "Il veut un vrai foyer, de la tendresse et de la sécurité. Quand il se sent en confiance, il donne tout.",
  "Précieux dans tout ce qui touche au soin, à l'accueil, à la famille, à la maison.",
  ["Scorpion","Poissons","Taureau"]),
 ("Lion","♌","23 juillet – 22 août","Feu","le Soleil",
  "Le Lion entre dans une pièce et la lumière change. Généreux, chaleureux, il aime qu'on le remarque… et qu'on le remercie. Derrière la crinière, un grand cœur.",
  ["Généreux et loyal","Confiant, il donne du courage aux autres","Sait mettre de la joie partout"],
  ["Fierté facilement froissée","Aime avoir le dernier mot","A besoin d'être admiré"],
  "Romantique et démonstratif, il aime les grands gestes. Il lui faut quelqu'un qui l'admire autant qu'il le protège.",
  "Né pour mener, présenter, créer. Il brille quand on lui fait confiance.",
  ["Bélier","Sagittaire","Balance"]),
 ("Vierge","♍","23 août – 22 sept.","Terre","Mercure",
  "La Vierge remarque tout : la faute d'orthographe, le cadre pas droit, le petit détail qui cloche. Elle aide sans bruit et range le monde pour qu'il tourne mieux.",
  ["Organisée et efficace","Serviable, toujours là pour aider","Sens du détail impressionnant"],
  ["Trop exigeante, surtout avec elle-même","S'inquiète pour tout","Critique parfois sans le vouloir"],
  "Discrète, elle montre son amour en prenant soin de toi. Elle a besoin de confiance et de calme.",
  "Indispensable pour organiser, vérifier, améliorer. La personne qu'on appelle quand ça doit être bien fait.",
  ["Taureau","Capricorne","Cancer"]),
 ("Balance","♎","23 sept. – 22 oct.","Air","Vénus",
  "La Balance cherche l'harmonie : pas de dispute, de belles choses, des gens qui s'entendent. Charmante et diplomate, elle a juste un petit problème… choisir.",
  ["Diplomate, elle apaise les conflits","Élégante et de bon goût","Juste : elle écoute les deux côtés"],
  ["Indécise","Évite les conflits même nécessaires","Dépend parfois de l'avis des autres"],
  "Faite pour le couple, elle aime la douceur, les attentions et les beaux moments à deux.",
  "Excellente pour négocier, conseiller, créer du beau et travailler en équipe.",
  ["Gémeaux","Verseau","Lion"]),
 ("Scorpion","♏","23 oct. – 21 nov.","Eau","Pluton et Mars",
  "Le Scorpion ne fait rien à moitié. Il lit entre les lignes, devine ce que tu caches et garde ses propres secrets. Intense, magnétique, d'une fidélité totale… tant qu'on ne le trahit pas.",
  ["Loyal jusqu'au bout","Profond et perspicace","Une force intérieure incroyable"],
  ["Jaloux et possessif","Rancunier","Se méfie avant de faire confiance"],
  "Passionné, il aime avec intensité. Il lui faut de la sincérité absolue : un mensonge, et la porte se ferme.",
  "Redoutable pour enquêter, comprendre, transformer. Il va au fond des choses.",
  ["Cancer","Poissons","Capricorne"]),
 ("Sagittaire","♐","22 nov. – 21 déc.","Feu","Jupiter",
  "Le Sagittaire a toujours un projet de voyage, une idée folle et une blague prête. Optimiste et libre, il dit ce qu'il pense… parfois un peu trop franchement.",
  ["Optimiste, il voit le bon côté","Généreux et ouvert d'esprit","Aventurier, il ose partir"],
  ["Franc au point de blesser","N'aime pas les contraintes","Promet beaucoup, oublie parfois"],
  "Il lui faut un partenaire qui soit aussi un compagnon d'aventure. L'enfermer, c'est le perdre.",
  "À l'aise pour enseigner, voyager, partager, motiver. Il étouffe dans un bureau fermé.",
  ["Bélier","Lion","Verseau"]),
 ("Capricorne","♑","22 déc. – 19 janv.","Terre","Saturne",
  "Le Capricorne grimpe, pas à pas, sans se plaindre. Sérieux en apparence, il cache un humour très pince-sans-rire. Il ne promet rien qu'il ne puisse tenir.",
  ["Travailleur et persévérant","Responsable : on peut compter sur lui","Patient, il construit pour durer"],
  ["Trop sérieux, oublie de souffler","Montre peu ses émotions","Peut être dur avec lui-même"],
  "Prudent au début, il s'engage pour longtemps. Sa façon d'aimer : être là, vraiment, année après année.",
  "Né pour gérer, diriger, bâtir. Il réussit parce qu'il ne lâche rien.",
  ["Taureau","Vierge","Scorpion"]),
 ("Verseau","♒","20 janv. – 18 févr.","Air","Uranus et Saturne",
  "Le Verseau ne fait jamais comme tout le monde, et c'est exprès. Ami de tous, idées d'avance, il défend ses valeurs… et sa liberté avant tout.",
  ["Original et inventif","Ami fidèle et sans jugement","Tourné vers les autres et l'avenir"],
  ["Peut sembler distant","Têtu sur ses idées","Fuit les émotions trop fortes"],
  "Il lui faut d'abord une amitié, puis de la liberté. Il aime avec la tête autant qu'avec le cœur.",
  "Génial pour innover, imaginer, rassembler autour d'une cause.",
  ["Gémeaux","Balance","Sagittaire"]),
 ("Poissons","♓","19 févr. – 20 mars","Eau","Neptune et Jupiter",
  "Le Poissons rêve, ressent, devine. Il absorbe les émotions des autres comme une éponge et a toujours un mot doux pour consoler. Parfois, il a juste besoin de disparaître un peu.",
  ["Empathique et doux","Créatif et plein d'imagination","Une intuition rare"],
  ["Fuit quand c'est trop dur","Se laisse influencer","A du mal à dire non"],
  "Romantique absolu, il aime sans limite. Il lui faut quelqu'un de doux qui le protège sans l'étouffer.",
  "À sa place dans la création, le soin, l'art, l'écoute.",
  ["Cancer","Scorpion","Taureau"]),
]

def page(titre, desc, corps, prof=""):
    return f"""<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{titre}</title><meta name="description" content="{desc}">
<link href="https://fonts.googleapis.com/css2?family=Lora:ital,wght@0,400;0,600;0,700;1,400&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{prof}assets/style.css"></head><body><div class="wrap">
<header><a class="logo" href="{prof}index.html">✦ Planète Astro</a>
<nav><a href="{prof}index.html#lune">Lune du jour</a><a href="{prof}index.html#signes">Ton signe</a><a href="{prof}ascendant.html">Ton ascendant</a><a href="{prof}index.html#boutique">Boutique</a></nav></header>
{corps}
</div><footer><div class="wrap">✦ Planète Astro · <a href="https://www.tiktok.com/@planete.astro" target="_blank" rel="noopener">@planete.astro sur TikTok</a> · <a href="{prof}mentions-legales.html">Mentions légales</a></div></footer>
<script src="https://payhip.com/payhip.js"></script><script src="{prof}assets/site.js"></script></body></html>"""

MAIL = """<section class="cta"><div class="card"><h2>Ton 2027 en 8 dates</h2><p>Reçois ton mini-guide gratuit et l'horoscope de la semaine chaque dimanche.</p><br>
<form class="mail" onsubmit="return inscrire(event)"><input type="email" required placeholder="Ton adresse e-mail" aria-label="Adresse e-mail"><button class="btn">Je reçois mon guide</button></form>
<small class="n">Désinscription en un clic. Zéro spam.</small></div></section>"""

os.makedirs(f"{R}/signes", exist_ok=True)
for n,g,d,el,pl,portrait,forces,travers,amour,travail,duos in S:
    li = lambda xs: "".join(f"<li>{x}</li>" for x in xs)
    lien = lambda x: f'<a href="{slug(x)}.html">{x}</a>'
    corps = f"""<p class="fil"><a href="../index.html">Accueil</a> › <a href="../index.html#signes">Signes</a> › {n}</p>
<section class="hero" style="padding-top:24px"><div style="font-size:3.5rem;color:var(--or)">{g}&#xFE0E;</div><h1>{n}</h1>
<p>Du {d} · Élément : {el} · Planète : {pl}</p></section>
<section style="padding-top:0"><div class="card"><h2>Le {n} en vrai</h2><p>{portrait}</p></div></section>
<section style="padding-top:0"><div class="duo"><div class="card"><h3>Ses forces</h3><ul class="l">{li(forces)}</ul></div>
<div class="card"><h3>Ses petits travers</h3><ul class="l">{li(travers)}</ul></div></div></section>
<section style="padding-top:0"><div class="duo"><div class="card"><h3>En amour</h3><p>{amour}</p></div>
<div class="card"><h3>Au travail</h3><p>{travail}</p></div></div></section>
<section style="padding-top:0"><div class="card"><h3>Ses meilleurs duos</h3><p>{" · ".join(lien(x) for x in duos)}</p>
<small class="n">Ton ascendant compte autant que ton signe : <a href="../ascendant.html">calcule-le gratuitement</a>.</small></div></section>
<section style="padding-top:0"><div class="card"><span class="tag">Guide 2027</span><h3>Ton année 2027, {n}</h3>
<p>Amour, travail, argent, mois par mois et 5 dates clés pour le {n} : tout est dans le guide des 12 signes.</p><br>
<a class="btn payhip-buy-button" data-theme="none" data-product="Wjch3" href="https://payhip.com/b/Wjch3">Je veux le guide 2027 – 7,90 €</a></div></section>
{MAIL}"""
    open(f"{R}/signes/{slug(n)}.html","w").write(page(f"{n} ({d}) : caractère, amour, travail – Planète Astro",
        f"Le {n} en mots simples : ses forces, ses petits travers, en amour, au travail et ses meilleurs duos.", corps, "../"))

# Mentions légales (champs à compléter par l'éditeur)
ML = """<section><div class="card"><h1>Mentions légales</h1><br>
<h3>Éditeur du site</h3><p>Planète Astro est édité par Maxime ZANCHI, artiste-auteur (nom commercial : vert2go).<br>SIREN : 510 572 209 · Contact : contact@planeteastro.eu<br>Directeur de la publication : Maxime ZANCHI.</p><br>
<h3>Hébergement</h3><p>GitHub Pages – GitHub, Inc., 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, États-Unis.</p><br>
<h3>Ventes</h3><p>Les guides PDF sont vendus via Payhip, qui gère le paiement, la TVA et l'envoi du fichier. Le livre « Le Zodiaque des menteurs » est vendu par Amazon.</p><br>
<h3>Données personnelles</h3><p>Ton adresse e-mail sert uniquement à t'envoyer le mini-guide et la lettre de Planète Astro. Elle est gérée par MailerLite et n'est jamais revendue. Tu peux te désinscrire à tout moment depuis chaque e-mail, ou demander la suppression de tes données à l'adresse de contact ci-dessus. Le calculateur d'ascendant fonctionne dans ton navigateur : tes date, heure et lieu de naissance ne sont pas enregistrés. Ce site n'utilise pas de cookies publicitaires.</p><br>
<h3>Propriété intellectuelle</h3><p>Textes, guides et visuels © Planète Astro. Reproduction interdite sans accord.</p><br>
<h3>Avertissement</h3><p>L'astrologie est un outil de réflexion, pas une prédiction garantie. Elle ne remplace pas un avis médical, juridique ou financier.</p></div></section>"""
open(f"{R}/mentions-legales.html","w").write(page("Mentions légales – Planète Astro","Mentions légales du site Planète Astro.",ML))
print("ok")

# Calculateur d'ascendant (calcul dans le navigateur, géocodage Open-Meteo)
ASC = """<section class="hero" style="padding-bottom:10px"><h1>Calcule ton ascendant</h1>
<p>Ton signe dit qui tu es au fond. Ton ascendant dit comment les autres te voient au premier regard. Gratuit, en 10 secondes.</p></section>
<section style="padding-top:0"><div class="card" style="max-width:520px;margin:auto">
<form id="fa" onsubmit="return calc(event)">
<label for="d">Date de naissance</label><input class="champ" id="d" type="date" required min="1900-01-01" max="2026-12-31">
<label for="h">Heure de naissance (la plus précise possible)</label><input class="champ" id="h" type="time" required>
<label for="v">Ville de naissance</label><input class="champ" id="v" required placeholder="ex. Lyon" autocomplete="off">
<br><br><button class="btn" style="width:100%">Voir mon ascendant</button></form>
<div id="out" aria-live="polite"></div>
<small class="n">Calcul fait dans ton navigateur : rien n'est enregistré. L'heure exacte compte : 4 minutes d'écart = 1 degré.</small></div></section>
<section class="cta" id="suite" hidden><div class="card"><h2>Que dit ton ascendant de toi ?</h2>
<p>Laisse ton e-mail : tu reçois ton mini-guide 2027 offert et, chaque semaine, l'horoscope de ton signe <b>et</b> de ton ascendant.</p><br>
<form class="mail" onsubmit="return inscrire(event)"><input type="email" required placeholder="Ton adresse e-mail" aria-label="Adresse e-mail"><button class="btn">Je m'inscris</button></form>
<small class="n">Désinscription en un clic. Zéro spam.</small></div></section>
<script>
const SG=["Bélier","Taureau","Gémeaux","Cancer","Lion","Vierge","Balance","Scorpion","Sagittaire","Capricorne","Verseau","Poissons"];
const TXT=["direct et énergique : on te voit comme quelqu'un qui fonce.","calme et rassurant : on te voit comme quelqu'un de solide.","vif et bavard : on te voit curieux et drôle.","doux et protecteur : on te voit sensible et accueillant.","chaleureux et rayonnant : on te remarque tout de suite.","discret et soigné : on te voit sérieux et fiable.","charmant et diplomate : on te trouve agréable et élégant.","intense et mystérieux : on sent ta force sans la comprendre.","ouvert et optimiste : on te voit libre et plein d'humour.","posé et ambitieux : on te voit mature et responsable.","original et indépendant : on te trouve différent.","rêveur et doux : on te voit sensible et intuitif."];
const rad=Math.PI/180;
function offsetMin(tz,y,mo,d,h,mi){/* minutes à retrancher de l'heure locale pour obtenir l'UTC */
 let t=Date.UTC(y,mo-1,d,h,mi);
 for(let k=0;k<3;k++){const p=Object.fromEntries(new Intl.DateTimeFormat("en-US",{timeZone:tz,hourCycle:"h23",year:"numeric",month:"numeric",day:"numeric",hour:"numeric",minute:"numeric"}).formatToParts(new Date(t)).map(x=>[x.type,+x.value]));
  const loc=Date.UTC(p.year,p.month-1,p.day,p.hour,p.minute);t+=Date.UTC(y,mo-1,d,h,mi)-loc;}
 return t;}
function asc(ms,lat,lon){const jd=ms/864e5+2440587.5,T=(jd-2451545)/36525;
 const gmst=280.46061837+360.98564736629*(jd-2451545)+0.000387933*T*T-T*T*T/38710000;
 const ramc=((gmst+lon)%360+360)%360*rad,e=(23.4392911-0.0130042*T)*rad;
 let a=Math.atan2(Math.cos(ramc),-(Math.sin(ramc)*Math.cos(e)+Math.tan(lat*rad)*Math.sin(e)))/rad;return (a+360)%360;}
async function calc(ev){ev.preventDefault();const out=document.getElementById("out");out.textContent="Calcul…";
 try{const r=await fetch("https://geocoding-api.open-meteo.com/v1/search?count=1&language=fr&name="+encodeURIComponent(document.getElementById("v").value));
  const g=(await r.json()).results;if(!g){out.textContent="Ville introuvable : essaie avec un autre nom (ou la grande ville la plus proche).";return false}
  const c=g[0],[y,mo,d]=document.getElementById("d").value.split("-").map(Number),[h,mi]=document.getElementById("h").value.split(":").map(Number);
  const A=asc(offsetMin(c.timezone,y,mo,d,h,mi),c.latitude,c.longitude),i=Math.floor(A/30),deg=A%30;
  out.innerHTML="";const p=document.createElement("p");p.style.marginTop="18px";
  p.innerHTML='Né·e à <b></b>, ton ascendant est :<div class="res"></div><span></span>';
  p.querySelector("b").textContent=c.name+(c.country?" ("+c.country+")":"");p.querySelector(".res").textContent="✦ "+SG[i];
  p.querySelector("span").textContent="Avec un ascendant "+SG[i]+", ton style est "+TXT[i]+(deg<1||deg>29?" Attention : tu es à la frontière avec le "+SG[deg<1?(i+11)%12:(i+1)%12]+", vérifie ton heure de naissance.":"");
  out.appendChild(p);document.getElementById("suite").hidden=false;
 }catch(e){out.textContent="Petit souci de connexion, réessaie dans un instant."}
 return false}
</script>"""
open(f"{R}/ascendant.html","w").write(page("Calcule ton ascendant gratuitement – Planète Astro","Calcule ton ascendant en 10 secondes avec ta date, ton heure et ta ville de naissance. Gratuit.",ASC))
print("asc ok")
