var WA="5521983050228",EMAIL="seuaperio@gmail.com",DOMINIO="villageresidencesbarra.com.br",PREVIA=window.PREVIA||false,RAIZ=(document.currentScript.getAttribute("src")||"").replace(/site\.js.*/,"");
function ev(n,p){try{if(window.gtag)gtag("event",n,p||{})}catch(e){}}
document.querySelectorAll(".js-wa").forEach(function(a){a.href="https://wa.me/"+WA+"?text="+encodeURIComponent("Olá, Felipe! Quero receber as informações do Village Residences, o residencial ao lado do VillageMall.");a.addEventListener("click",function(){ev("whatsapp_click",{pagina:location.pathname})})});
var B=document.querySelectorAll(".escala button");B.forEach(function(b){b.addEventListener("click",function(){B.forEach(function(x){x.setAttribute("aria-pressed",x===b)});document.getElementById("esc-t").textContent=b.dataset.t;document.getElementById("esc-b").textContent="Quero receber a planta de "+b.dataset.p.split(",")[0];document.getElementById("planta").value=b.dataset.p;ev("escolheu_planta",{planta:b.dataset.p})})});
var eb=document.getElementById("esc-b");if(eb)eb.addEventListener("click",function(){document.getElementById("planta").value=document.querySelector(".escala [aria-pressed=true]").dataset.p});
document.querySelectorAll(".pt").forEach(function(x){x.addEventListener("click",function(){document.querySelectorAll(".pt").forEach(function(y){y.setAttribute("aria-pressed",y===x)});var v=document.querySelector(".vt");v.querySelector("h3").textContent=x.dataset.t;v.querySelector("p").textContent=x.dataset.d;ev("explorou_projeto",{ponto:x.dataset.t})})});
var F=document.getElementById("lead");if(F)F.addEventListener("submit",function(e){e.preventDefault();var m=F.querySelector(".msg"),b=F.querySelector("button"),d=Object.fromEntries(new FormData(F)),n=d.whatsapp.replace(/\D/g,"");
if(d._honey)return;if(n.length<10){m.textContent="Confira o WhatsApp: faltam números. Use o DDD.";document.getElementById("whatsapp").focus();return}
if(PREVIA){m.textContent="Esta é a prévia: o envio e a apresentação funcionam no site publicado.";return}
var q=new URLSearchParams(location.search);["utm_source","utm_medium","utm_campaign","utm_content","utm_term","gclid","fbclid"].forEach(function(k){if(q.get(k))d[k]=q.get(k)});
d._subject="Novo lead: Village Residences (Barra da Tijuca)";d._template="table";d.pagina=location.href.split("?")[0];b.disabled=true;b.textContent="Enviando";
var pdf=RAIZ+"apresentacao-village-residences.pdf",ua=navigator.userAgent,ios=/iPhone|iPad|iPod/.test(ua),cel=ios||/Android/.test(ua),
zap="https://wa.me/"+WA+"?text="+encodeURIComponent(["Olá, Felipe! Quero receber as informações do Village Residences.","Nome: "+d.nome,"WhatsApp: "+d.whatsapp,"Planta: "+d.planta,"O imóvel é para: "+d.objetivo,"Apresentação: https://"+DOMINIO+"/apresentacao-village-residences.pdf"].join("\n")),
envio=fetch("https://formsubmit.co/ajax/"+EMAIL,{method:"POST",keepalive:true,headers:{"Content-Type":"application/json",Accept:"application/json"},body:JSON.stringify(d)}).then(function(r){return r.json()}).then(function(r){if(String(r.success)!=="true")throw 0;return true}).catch(function(){return false});
Promise.race([envio,new Promise(function(r){setTimeout(function(){r(false)},3500)})]).then(function(ok){
m.innerHTML='Pronto! Sua apresentação está aqui e o WhatsApp do Felipe vai abrir com a sua mensagem. É só tocar em enviar. <a class="bt" href="'+pdf+'" target="_blank" rel="noopener">Abrir a apresentação</a> <a class="bt v" href="'+zap+'" target="_blank" rel="noopener">Abrir o WhatsApp</a>';
ev("generate_lead",{planta:d.planta,objetivo:d.objetivo,email_ok:ok});b.disabled=false;b.textContent="Receber a apresentação";
if(!ios){var a=document.createElement("a");a.href=pdf;a.download="Apresentacao Village Residences.pdf";document.body.appendChild(a);a.click();a.remove()}
setTimeout(function(){if(cel){location.href=zap}else if(!window.open(zap,"_blank")){location.href=zap}},ios?600:1000)})});

(function(){if(PREVIA)return;var K="village-cookies",c=null;
function ga(){if(window.gtag)return;var s=document.createElement("script");s.async=true;s.src="https://www.googletagmanager.com/gtag/js?id=G-59WRWGW5TZ";document.head.appendChild(s);window.dataLayer=window.dataLayer||[];window.gtag=function(){dataLayer.push(arguments)};gtag("js",new Date());gtag("config","G-59WRWGW5TZ")}
try{c=localStorage.getItem(K)}catch(e){}
if(c==="sim"){ga();return}if(c==="nao")return;
var d=document.createElement("div");d.className="cookies";d.setAttribute("role","dialog");d.setAttribute("aria-label","Aviso de cookies");
d.innerHTML='<p><b>Usamos cookies</b> para medir as visitas a este site. Você pode aceitar ou recusar. <a href="'+RAIZ+'privacidade/">Privacidade</a></p><div><button class="bt" type="button">Aceitar</button><button class="bt v" type="button">Recusar</button></div>';
document.body.appendChild(d);var b=d.querySelectorAll("button");
function fim(v){try{localStorage.setItem(K,v)}catch(e){}d.remove()}
b[0].onclick=function(){fim("sim");ga()};b[1].onclick=function(){fim("nao")}})();