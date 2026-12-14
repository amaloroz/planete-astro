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
fetch("/data/jour.json").then(function(r){return r.json()}).then(function(L){document.getElementById("tb-lune").textContent="☾ "+L.phase+" en "+L.signe}).catch(function(){});})();
