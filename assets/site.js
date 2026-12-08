/* Inscription MailerLite (groupe « Lettre Planète Astro », double opt-in) */
var ML_URL="https://assets.mailerlite.com/jsonp/2856733/forms/206329783548643173/subscribe";
function inscrire(e){
 e.preventDefault();var f=e.target,i=f.querySelector('input[type=email]');
 if(f.querySelector('input[name=site]')&&f.querySelector('input[name=site]').value)return false;
 var d=new FormData();d.append("fields[email]",i.value);d.append("ml-submit","1");d.append("anticsrf","true");
 var b=f.querySelector("button");if(b){b.disabled=true;b.textContent="Envoi…";}
 fetch(ML_URL,{method:"POST",body:d,mode:"no-cors"}).then(function(){
  f.innerHTML="<p><b>Presque fini ✦</b><br>Ouvre l'e-mail que tu viens de recevoir et clique sur le bouton pour confirmer. Ton mini-guide arrive juste après. (Pense à regarder dans les spams.)</p>";
 }).catch(function(){if(b){b.disabled=false;b.textContent="Réessayer";}});
 return false}
document.querySelectorAll("form.mail").forEach(function(f){var h=document.createElement("input");h.name="site";h.tabIndex=-1;h.autocomplete="off";h.style.cssText="position:absolute;left:-9999px";h.setAttribute("aria-hidden","true");f.appendChild(h)});
