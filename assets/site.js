/* Inscription MailerLite (groupe « Lettre Planète Astro », envoi auto du mini-guide) */
var ML_URL="https://assets.mailerlite.com/jsonp/2856733/forms/206329783548643173/subscribe";
function mlPost(email){/* secours : envoi classique dans un cadre caché (si fetch est bloqué) */
 var n="mlf"+Date.now(),fr=document.createElement("iframe");fr.name=n;fr.style.display="none";document.body.appendChild(fr);
 var f=document.createElement("form");f.method="POST";f.action=ML_URL;f.target=n;f.style.display="none";
 [["fields[email]",email],["ml-submit","1"],["anticsrf","true"]].forEach(function(x){var i=document.createElement("input");i.type="hidden";i.name=x[0];i.value=x[1];f.appendChild(i)});
 document.body.appendChild(f);f.submit();setTimeout(function(){f.remove();fr.remove()},15000)}
function inscrire(e){
 e.preventDefault();var f=e.target,i=f.querySelector('input[type=email]');
 if(f.querySelector('input[name=site]')&&f.querySelector('input[name=site]').value)return false;
 var email=i.value,b=f.querySelector("button");if(b){b.disabled=true;b.textContent="Envoi…";}
 var sel=f.querySelector("select"),sg=sel?sel.value:"";
 function fini(){
  if(f.dataset.chance){f.innerHTML="<p><b>C'est noté ✦</b><br>Voici tes 5 jours de chance :</p><p><a class=\"btn\" href=\"assets/chance/chance-2027-"+sg+".pdf\" download>Télécharger mon PDF</a></p><p><small>Ta lettre du dimanche arrive aussi par e-mail (pense à regarder dans les spams ou l'onglet Promotions).</small></p>";return}
  f.innerHTML="<p><b>C'est noté ✦</b><br>Ton mini-guide arrive dans ta boîte mail d'ici quelques minutes. (Pense à regarder dans les spams ou l'onglet Promotions.)</p>"}
 var d=new FormData();d.append("fields[email]",email);d.append("ml-submit","1");d.append("anticsrf","true");
 var fait=false;function ok(){if(!fait){fait=true;fini()}}
 try{fetch(ML_URL,{method:"POST",body:d,mode:"no-cors"}).then(ok).catch(function(){try{mlPost(email)}catch(x){}ok()})}catch(x){try{mlPost(email)}catch(y){}ok()}
 setTimeout(function(){if(!fait){try{mlPost(email)}catch(x){}ok()}},6000);
 return false}
document.querySelectorAll("form.mail").forEach(function(f){var h=document.createElement("input");h.name="site";h.tabIndex=-1;h.autocomplete="off";h.style.cssText="position:absolute;left:-9999px";h.setAttribute("aria-hidden","true");f.appendChild(h)});

function compat(f){var o=["belier","taureau","gemeaux","cancer","lion","vierge","balance","scorpion","sagittaire","capricorne","verseau","poissons"],a=f.elements.a.value,b=f.elements.b.value;if(o.indexOf(a)>o.indexOf(b)){var t=a;a=b;b=t}location.href=f.getAttribute("data-p")+"compatibilite/"+a+"-"+b+".html";return false}

/* Barre du jour (toutes les pages) */
(function(){var d=document.getElementById("tb-date");if(!d)return;
d.textContent="✦ "+new Date().toLocaleDateString("fr-FR",{weekday:"long",day:"numeric",month:"long",year:"numeric"});
fetch("/data/jour.json").then(function(r){return r.json()}).then(function(L){var n=new Date(),k=n.getFullYear()+"-"+("0"+(n.getMonth()+1)).slice(-2)+"-"+("0"+n.getDate()).slice(-2);L=(L.jours&&L.jours[k])||L;document.getElementById("tb-lune").textContent="☾ "+L.phase+" en "+L.signe}).catch(function(){});})();
/* Guide astro : bulle de réponses automatiques (pas une IA, pas une personne). Ajouté le 14/12/2026. */
(function(){
var SG=[["Bélier","belier","♈"],["Taureau","taureau","♉"],["Gémeaux","gemeaux","♊"],["Cancer","cancer","♋"],["Lion","lion","♌"],["Vierge","vierge","♍"],["Balance","balance","♎"],["Scorpion","scorpion","♏"],["Sagittaire","sagittaire","♐"],["Capricorne","capricorne","♑"],["Verseau","verseau","♒"],["Poissons","poissons","♓"]];
var G="https://payhip.com/b/Wjch3",J="https://payhip.com/b/6XRQC",A="https://payhip.com/b/KuF6R";
var b=document.createElement("button");b.id="ga-btn";b.setAttribute("aria-label","Ouvrir le guide astro");b.innerHTML="✦<b>1</b>";
var w=document.createElement("div");w.id="ga";w.setAttribute("role","dialog");
w.innerHTML='<header><i>✦</i><div><b>Le Guide astro</b><small>Réponses automatiques · Planète Astro</small></div><button aria-label="Fermer">×</button></header><div id="ga-fil"></div>';
document.body.appendChild(w);document.body.appendChild(b);
var fil=w.querySelector("#ga-fil"),sem=null,lu=false;
function m(h,moi){var d=document.createElement("div");d.className="ga-m"+(moi?" moi":"");d.innerHTML=h;fil.appendChild(d);fil.scrollTop=fil.scrollHeight;return d}
function ch(o){var d=document.createElement("div");d.className="ga-ch";o.forEach(function(x){var k=document.createElement("button");k.textContent=x[0];k.onclick=function(){d.remove();m(x[0],1);setTimeout(x[1],350)};d.appendChild(k)});fil.appendChild(d);fil.scrollTop=fil.scrollHeight}
function btn(u,t,l){return '<br><a class="btn'+(l?' line':'')+'" href="'+u+'">'+t+'</a>'}
function menu(t){m(t||"Que veux-tu savoir ?");ch([["☾ Mon horoscope de la semaine",semaine],["✦ Mon ascendant",asc],["♡ Notre compatibilité",compat],["🍀 Mes jours de chance 2027",chance],["🎁 Une idée cadeau",cadeau],["✉ Écrire à Planète Astro",contact]])}
function encore(){ch([["Autre question",function(){menu()}],["Rejoindre le Cercle (gratuit)",cercle]])}
function semaine(){m("Quel est ton signe ?");ch(SG.map(function(s){return[s[2]+" "+s[0],function(){lire(s)}]}))}
function lire(s){function go(){var t=sem&&sem.signes[s[0]];if(!t){m("Ton horoscope est ici :"+btn("/horoscope-semaine.html#"+s[1],"Lire ma semaine"));return encore()}
m("<b>"+s[2]+" "+s[0]+" · du "+sem.du+" au "+sem.au+"</b><br>"+t[0]+"<br><b>★ Ton jour fort : "+t[1]+"</b>");
setTimeout(function(){m("Tu veux tout ton mois de janvier, semaine par semaine, avec les vraies dates ?"+btn(J,"Horoscope Janvier – 3,90 €")+btn("/horoscope-semaine.html#"+s[1],"Toutes les dates de la semaine",1));encore()},700)}
if(sem)go();else fetch("/data/semaine.json").then(function(r){return r.json()}).then(function(d){sem=d;go()}).catch(go)}
function asc(){m("Ton ascendant, c'est l'image que tu donnes aux autres. Il faut ta date, ton heure et ta ville de naissance : le calcul gratuit prend 10 secondes."+btn("/ascendant.html","Calculer mon ascendant"));setTimeout(function(){m("Tu le connais déjà ? Le guide des 12 ascendants t'explique le tien (et celui de tes proches), avec tes dates 2027."+btn(A,"Guide des ascendants – 4,90 €",1));encore()},700)}
function compat(){m("Choisis vos deux signes et découvre vos scores en amour, amitié et travail, ce qui vous rapproche et ce qui coince."+btn("/compatibilite/index.html","Tester notre compatibilité"));setTimeout(function(){m("Pour aller plus loin qu'un signe : le portrait astral écrit réunit ton Soleil, ta Lune et ton ascendant, avec tes dates sur 12 mois."+btn("/portrait.html","Découvrir le portrait",1));encore()},700)}
function chance(){m("Les 5 dates de 2027 où le ciel te donne un coup de pouce, calculées pour ton signe. Le PDF est offert."+btn("/chance.html","Mes 5 jours de chance"));encore()}
function cadeau(){m("Trois idées qui font plaisir :<br>• <b>Le guide 2027</b> (7,90 €) : l'année complète des 12 signes<br>• <b>Le portrait astral écrit</b> (29 €) : un texte unique avec le prénom de la personne<br>• <b>Le Zodiaque des menteurs</b>, le roman (Amazon)"+btn(G,"Le guide 2027")+btn("/portrait.html","Le portrait astral",1));encore()}
function contact(){m("Écris à <b>contact@planeteastro.eu</b> : une vraie personne te répond (en général sous 48 h). Pour une commande, indique ton e-mail d'achat.");encore()}
function cercle(){m('Reçois l\'horoscope de la semaine chaque dimanche et ton mini-guide « Ton 2027 en 8 dates » tout de suite :<form class="mail" onsubmit="return inscrire(event)" style="margin-top:8px"><input type="email" required placeholder="Ton e-mail" aria-label="Adresse e-mail"><button class="btn sm">Je m\'inscris</button></form>');encore()}
function ouvrir(){w.classList.toggle("on");var p=b.querySelector("b");if(p)p.remove();if(!lu){lu=true;m("Bonjour ✦ Je suis le guide automatique de Planète Astro (pas une personne). Je t'aide à trouver ce que tu cherches en 2 clics.");menu()}}
b.onclick=ouvrir;w.querySelector("header button").onclick=function(){w.classList.remove("on")};
})();
