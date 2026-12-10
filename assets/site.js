/* Inscription MailerLite (groupe « Lettre Planète Astro », envoi auto du mini-guide) */
var ML_URL="https://assets.mailerlite.com/jsonp/2856733/forms/206329783548643173/subscribe";
function inscrire(e){
 e.preventDefault();var f=e.target,i=f.querySelector('input[type=email]');
 if(f.querySelector('input[name=site]')&&f.querySelector('input[name=site]').value)return false;
 var d=new FormData();d.append("fields[email]",i.value);d.append("ml-submit","1");d.append("anticsrf","true");
 var b=f.querySelector("button");if(b){b.disabled=true;b.textContent="Envoi…";}
 fetch(ML_URL,{method:"POST",body:d,mode:"no-cors"}).then(function(){
  if(f.dataset.chance){var sg=f.querySelector("select").value;f.innerHTML="<p><b>C'est noté ✦</b><br>Voici tes 5 jours de chance :</p><p><a class=\"btn\" href=\"assets/chance/chance-2027-"+sg+".pdf\" download>Télécharger mon PDF</a></p><p><small>Ta lettre du dimanche arrive aussi par e-mail.</small></p>";return}
  f.innerHTML="<p><b>C'est noté ✦</b><br>Ton mini-guide arrive dans ta boîte mail d'ici quelques minutes. (Pense à regarder dans les spams ou l'onglet Promotions.)</p>";
 }).catch(function(){if(b){b.disabled=false;b.textContent="Réessayer";}});
 return false}
document.querySelectorAll("form.mail").forEach(function(f){var h=document.createElement("input");h.name="site";h.tabIndex=-1;h.autocomplete="off";h.style.cssText="position:absolute;left:-9999px";h.setAttribute("aria-hidden","true");f.appendChild(h)});

function compat(f){var o=["belier","taureau","gemeaux","cancer","lion","vierge","balance","scorpion","sagittaire","capricorne","verseau","poissons"],a=f.elements.a.value,b=f.elements.b.value;if(o.indexOf(a)>o.indexOf(b)){var t=a;a=b;b=t}location.href=f.getAttribute("data-p")+"compatibilite/"+a+"-"+b+".html";return false}
