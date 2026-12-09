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
  out.appendChild(p);const a=document.createElement("a");a.className="btn line";a.style.marginTop="14px";a.href="ascendants/"+SG[i].normalize("NFD").replace(/[\u0300-\u036f]/g,"").toLowerCase()+".html";a.textContent="Ce que ton ascendant "+SG[i]+" dit de toi →";out.appendChild(a);document.getElementById("suite").hidden=false;
 }catch(e){out.textContent="Petit souci de connexion, réessaie dans un instant."}
 return false}
</script>"""
