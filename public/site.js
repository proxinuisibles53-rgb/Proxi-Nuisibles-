document.addEventListener("click",function(e){var b=e.target.closest(".burger");if(b){var n=b.parentNode.querySelector("nav");var o=n.classList.toggle("open");b.setAttribute("aria-expanded",o);return;}document.querySelectorAll(".dd details").forEach(function(x){if(!x.contains(e.target)){x.removeAttribute("open");}});});
/* Assistant d'orientation : aucun serveur, aucun cookie. Il propose la bonne page du site selon les mots saisis. */
(function () {
  if (window.__asst) { return; }
  window.__asst = true;
  var COM = {"laval": ["Laval", "/deratisation-laval/"], "saint berthevin": ["Saint-Berthevin", "/deratisation-saint-berthevin/"], "vitre": ["Vitré", "/deratisation-vitre/"], "ernee": ["Ernée", "/deratisation-ernee/"], "mayenne": ["Mayenne", "/deratisation-mayenne/"], "fougeres": ["Fougères", "/deratisation-fougeres/"], "chateaubourg": ["Châteaubourg", "/deratisation-chateaubourg/"], "cesson sevigne": ["Cesson-Sévigné", "/deratisation-cesson-sevigne/"], "rennes": ["Rennes", "/deratisation-rennes/"], "olivet": ["Olivet", "/deratisation-olivet/"], "la brulatte": ["La Brûlatte", "/deratisation-la-brulatte/"], "launay villiers": ["Launay-Villiers", "/deratisation-launay-villiers/"], "saint pierre la cour": ["Saint-Pierre-la-Cour", "/deratisation-saint-pierre-la-cour/"], "le bourgneuf la foret": ["Le Bourgneuf-la-Forêt", "/deratisation-le-bourgneuf-la-foret/"], "le genest saint isle": ["Le Genest-Saint-Isle", "/deratisation-le-genest-saint-isle/"], "saint ouen des toits": ["Saint-Ouën-des-Toits", "/deratisation-saint-ouen-des-toits/"], "la gravelle": ["La Gravelle", "/deratisation-la-gravelle/"], "loiron ruille": ["Loiron-Ruillé", "/deratisation-loiron-ruille/"], "bourgon": ["Bourgon", "/deratisation-bourgon/"], "la baconniere": ["La Baconnière", "/deratisation-la-baconniere/"], "saint cyr le gravelais": ["Saint-Cyr-le-Gravelais", "/deratisation-saint-cyr-le-gravelais/"], "breal sous vitre": ["Bréal-sous-Vitré", "/deratisation-breal-sous-vitre/"], "la chapelle erbree": ["La Chapelle-Erbrée", "/deratisation-la-chapelle-erbree/"], "mondevert": ["Mondevert", "/deratisation-mondevert/"], "la croixille": ["La Croixille", "/deratisation-la-croixille/"], "saint germain le fouilloux": ["Saint-Germain-le-Fouilloux", "/deratisation-saint-germain-le-fouilloux/"], "erbree": ["Erbrée", "/deratisation-erbree/"], "saint hilaire du maine": ["Saint-Hilaire-du-Maine", "/deratisation-saint-hilaire-du-maine/"], "le pertre": ["Le Pertre", "/deratisation-le-pertre/"], "saint m herve": ["Saint-M'Hervé", "/deratisation-saint-m-herve/"], "montjean": ["Montjean", "/deratisation-montjean/"], "ahuille": ["Ahuillé", "/deratisation-ahuille/"], "juvigne": ["Juvigné", "/deratisation-juvigne/"], "saint germain le guillaume": ["Saint-Germain-le-Guillaume", "/deratisation-saint-germain-le-guillaume/"], "andouille": ["Andouillé", "/deratisation-andouille/"], "change": ["Changé", "/deratisation-change/"], "louverne": ["Louverné", "/deratisation-louverne/"], "argentre du plessis": ["Argentré-du-Plessis", "/deratisation-argentre-du-plessis/"], "chailland": ["Chailland", "/deratisation-chailland/"], "cosse le vivien": ["Cossé-le-Vivien", "/deratisation-cosse-le-vivien/"], "beaulieu sur oudon": ["Beaulieu-sur-Oudon", "/deratisation-beaulieu-sur-oudon/"], "l huisserie": ["L'Huisserie", "/deratisation-l-huisserie/"], "etrelles": ["Étrelles", "/deratisation-etrelles/"], "meral": ["Méral", "/deratisation-meral/"], "astille": ["Astillé", "/deratisation-astille/"], "saint pierre des landes": ["Saint-Pierre-des-Landes", "/deratisation-saint-pierre-des-landes/"], "chatillon en vendelais": ["Châtillon-en-Vendelais", "/deratisation-chatillon-en-vendelais/"], "gennes sur seiche": ["Gennes-sur-Seiche", "/deratisation-gennes-sur-seiche/"], "montautour": ["Montautour", "/deratisation-montautour/"], "brielles": ["Brielles", "/deratisation-brielles/"], "saint jean sur mayenne": ["Saint-Jean-sur-Mayenne", "/deratisation-saint-jean-sur-mayenne/"], "courbeveille": ["Courbeveille", "/deratisation-courbeveille/"], "montigne le brillant": ["Montigné-le-Brillant", "/deratisation-montigne-le-brillant/"], "prince": ["Princé", "/deratisation-prince/"], "la bigottiere": ["La Bigottière", "/deratisation-la-bigottiere/"], "balaze": ["Balazé", "/deratisation-balaze/"], "saint poix": ["Saint-Poix", "/deratisation-saint-poix/"], "montenay": ["Montenay", "/deratisation-montenay/"], "montflours": ["Montflours", "/deratisation-montflours/"], "torce": ["Torcé", "/deratisation-torce/"], "chantepie": ["Chantepie", "/deratisation-chantepie/"], "noyal sur vilaine": ["Noyal-sur-Vilaine", "/deratisation-noyal-sur-vilaine/"], "thorigne fouillard": ["Thorigné-Fouillard", "/deratisation-thorigne-fouillard/"], "port brillet": ["Port-Brillet", "/deratisation-port-brillet/"], "chateau gontier sur mayenne": ["Château-Gontier-sur-Mayenne", "/deratisation-chateau-gontier/"], "craon": ["Craon", "/deratisation-craon/"], "bonchamp les laval": ["Bonchamp-lès-Laval", "/deratisation-bonchamp-les-laval/"], "la guerche de bretagne": ["La Guerche-de-Bretagne", "/deratisation-la-guerche-de-bretagne/"], "chateaugiron": ["Châteaugiron", "/deratisation-chateaugiron/"], "entrammes": ["Entrammes", "/deratisation-entrammes/"], "quelaines saint gault": ["Quelaines-Saint-Gault", "/deratisation-quelaines-saint-gault/"]};
  var SUJETS = [
    [/frelon asiatique|velutina|pattes jaunes/, "Frelon asiatique", "/frelon-asiatique/"],
    [/frelon|gu[eê]pe|vespa|\bnid/, "Nid de frelons ou de guêpes", "/frelons-guepes/"],
    [/\brats?\b|souris|rongeur|mulot|d[eé]ratis|surmulot|loir/, "Rats, souris et rongeurs", "/deratisation/"],
    [/punaise|piq[uû]re/, "Punaises de lit", "/punaises-de-lit/"],
    [/chenille|processionnaire/, "Chenilles processionnaires", "/chenilles-processionnaires/"],
    [/taupe|taupini/, "Taupes", "/taupier/"],
    [/pigeon|fiente|goeland|go[eé]land/, "Pigeons et oiseaux", "/depigeonnage/"],
    [/fouine|martre|ragondin|musqu|corbeau|corvid|pi[eè]ge/, "Fouines, ragondins, corvidés", "/piegeur-agree/"],
    [/cafard|blatte|cancrelat/, "Cafards et blattes", "/blattes-cafards/"],
    [/fourmi/, "Fourmis", "/fourmis/"],
    [/mouche|mouches|drosophile|moucheron/, "Mouches", "/mouches/"],
    [/puce|puces/, "Puces", "/puces/"],
    [/insecte|moustique|mite|d[eé]sinsect/, "Autres insectes", "/desinsectisation/"],
    [/restaurant|boulang|boucher|charcut|traiteur|cuisine|p[aâ]tiss|m[eé]tiers? de bouche/, "Contrats métiers de bouche", "/contrats-metiers-de-bouche/"],
    [/syndic|agence|copropri|immobili|bailleur|locatif/, "Agences immobilières et syndics", "/agences-syndics/"],
    [/agricul|[eé]leveur|ferme|exploitation|[eé]table|hangar|silo|[eé]levage/, "Agriculteurs et éleveurs", "/agriculteurs/"],
    [/mairie|[eé]cole|collectivit|entreprise|professionnel|entrep[oô]t|commerce|magasin|bureau/, "Professionnels et collectivités", "/professionnels/"],
    [/contrat|annuel|suivi/, "Contrat annuel avec compte rendu", "/contrat-annuel-deratisation/"],
    [/particulier|maison|jardin|logement|appartement/, "Particuliers", "/particuliers/"],
    [/prix|tarif|co[uû]t|combien/, "Mes tarifs", "/tarifs/"],
    [/devis|rendez|contact|urgence|appel/, "Demander un devis gratuit", "/contact/"],
    [/zone|secteur|intervenez|r[eé]gion|commune|ville/, "Mes zones d'intervention", "/zones-intervention/"]
  ];
  function norm(s) { return String(s).toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, "").replace(/['’\-]/g, " ").replace(/\s+/g, " ").trim(); }
  function el(tag, cls, txt) { var e = document.createElement(tag); if (cls) { e.className = cls; } if (txt !== undefined) { e.textContent = txt; } return e; }
  function chercher(q) {
    var n = norm(q), res = [], vus = {};
    function add(l, u) { if (!vus[u] && res.length < 4) { vus[u] = 1; res.push([l, u]); } }
    Object.keys(COM).forEach(function (k) { if (n.indexOf(k) > -1) { add("Dératisation à " + COM[k][0], COM[k][1]); } });
    SUJETS.forEach(function (s) { if (s[0].test(q.toLowerCase()) || s[0].test(n)) { add(s[1], s[2]); } });
    return res;
  }
  function fermer(box) {
    var p = box.querySelector(".asst-panel"), b = box.querySelector(".asst-btn");
    p.hidden = true; b.setAttribute("aria-expanded", "false");
  }
  document.addEventListener("click", function (e) {
    var b = e.target.closest(".asst-btn");
    if (b) {
      var box = b.closest(".asst"), p = box.querySelector(".asst-panel"), ouvert = p.hidden;
      p.hidden = !ouvert; b.setAttribute("aria-expanded", ouvert ? "true" : "false");
      if (ouvert) { var i = p.querySelector(".asst-q"); if (i) { try { i.focus(); } catch (x) {} } }
      return;
    }
    var c = e.target.closest(".asst-close");
    if (c) { fermer(c.closest(".asst")); return; }
    var a = e.target.closest(".asst a");
    if (a) { fermer(a.closest(".asst")); return; }
    document.querySelectorAll(".asst").forEach(function (bx) { if (!bx.contains(e.target)) { fermer(bx); } });
  });
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape") { document.querySelectorAll(".asst").forEach(fermer); }
  });
  document.addEventListener("submit", function (e) {
    var f = e.target.closest(".asst-form");
    if (!f) { return; }
    e.preventDefault();
    var q = f.querySelector(".asst-q").value.trim(), out = f.parentNode.querySelector(".asst-out");
    while (out.firstChild) { out.removeChild(out.firstChild); }
    if (!q) { out.appendChild(el("p", "asst-msg", "Écrivez par exemple : nid de guêpes, rats à Laval, punaises de lit...")); return; }
    var res = chercher(q);
    if (!res.length) {
      out.appendChild(el("p", "asst-msg", "Je n'ai pas trouvé de page précise pour cette demande. Le plus simple est de m'appeler ou de demander un devis gratuit."));
    } else {
      out.appendChild(el("p", "asst-msg", res.length > 1 ? "Voici les pages qui correspondent :" : "Voici la page qui correspond :"));
      var ul = el("ul", "asst-res");
      res.forEach(function (r) { var li = el("li"), a = el("a", "", r[0] + " →"); a.href = r[1]; li.appendChild(a); ul.appendChild(li); });
      out.appendChild(ul);
    }
  });
})();

/* Compte les appuis sur Appeler, WhatsApp, e-mail et les formulaires envoyes.
   Un total par page, sans cookie ni identifiant (voir src/clics.mjs). */
function compterClic(t){try{navigator.sendBeacon('/api/clic',JSON.stringify({t:t,p:location.pathname}));}catch(e){}}
document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[href]');if(!a)return;var h=a.getAttribute('href');
if(h.indexOf('tel:')===0)compterClic('appel');else if(h.indexOf('https://wa.me/')===0)compterClic('whatsapp');else if(h.indexOf('mailto:')===0)compterClic('email');});

document.addEventListener('submit',function(e){var f=e.target;if(!f||f.id!=='cform')return;e.preventDefault();
var m=document.getElementById('cform-msg'),b=f.querySelector('button[type=submit]');
function show(t,ok){m.hidden=false;m.className='cform-msg '+(ok?'ok':'ko');m.textContent=t;}
var req=f.querySelectorAll('[required]');for(var i=0;i<req.length;i++){if(!req[i].value.trim()){show('Merci de remplir les champs : nom, téléphone, commune et nuisible.',false);req[i].focus();return;}}
var em=f.querySelector('[type=email]');if(em.value.trim()&&em.value.indexOf('@')<1){show('Merci de saisir une adresse e-mail valide.',false);em.focus();return;}
var hp=f.querySelector('[name=botcheck]');if(hp&&hp.checked){return;}
b.disabled=true;b.textContent='Envoi en cours...';
var d=new FormData(f);
fetch(f.dataset.endpoint,{method:'POST',body:d,headers:{'Accept':'application/json'}}).then(function(r){return r.json().catch(function(){return {};}).then(function(j){if(r.ok&&j.success===true){compterClic('formulaire');f.reset();show('Merci, votre demande est bien envoyée. Je vous réponds rapidement.',true);}else{throw new Error('x');}});}).catch(function(){show('Envoi impossible pour le moment. Appelez-moi au 06 64 57 66 55 ou écrivez à proxinuisibles53@gmail.com.',false);}).then(function(){b.disabled=false;b.textContent='Envoyer ma demande';});
});

(function(){var L=document.querySelectorAll('.toplink');if(!L.length)return;
var C=125.6,seuil=400,visible=false,tick=false;
function maj(){
  var doc=document.documentElement;
  var y=window.pageYOffset||doc.scrollTop;
  var max=(doc.scrollHeight-window.innerHeight)||1;
  var r=Math.min(1,Math.max(0,y/max));
  for(var i=0;i<L.length;i++){
    var p=L[i].querySelector('.tl-pg');
    if(p)p.style.strokeDashoffset=(C*(1-r)).toFixed(1);
  }
  var v=y>seuil;
  if(v!==visible){visible=v;
    for(var j=0;j<L.length;j++){(function(b){
      if(v){b.hidden=false;requestAnimationFrame(function(){b.classList.add('on');});}
      else{b.classList.remove('on');setTimeout(function(){if(!visible)b.hidden=true;},250);}
    })(L[j]);}}
  tick=false;}
window.addEventListener('scroll',function(){if(!tick){tick=true;requestAnimationFrame(maj);}},{passive:true});
window.addEventListener('resize',function(){maj();},{passive:true});
for(var i=0;i<L.length;i++){L[i].addEventListener('click',function(){
  var doux=!window.matchMedia||!window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if(doux){window.scrollTo({top:0,behavior:'smooth'});}else{window.scrollTo(0,0);}
});}
maj();})();
(function(){var b=document.querySelector('.saison');if(!b){return;}var d=new Date(),m=d.getMonth()+1,j=d.getDate();var cle=null;if((m===10&&j>=15)||m===11||(m===12&&j<=15)){cle='chenilles1';}else if((m===12&&j>15)||m===1){cle='rongeurs';}else if(m===2||(m===3&&j<=15)){cle='chenilles2';}if(cle==='rongeurs'&&location.pathname.indexOf('/chenilles-')===0){cle='chenilles1';}if(!cle){return;}var msg=b.querySelector("[data-sais='"+cle+"']");if(msg){msg.hidden=false;}b.hidden=false;})();
/* La pastille d'avis s'efface a mesure qu'on descend : pleine en haut de
   page, transparente en bas. Au survol elle revient entiere. */
(function(){
  var f=document.getElementById('avis-flot');if(!f)return;
  var survol=false,tick=false;
  function maj(){
    var doc=document.documentElement;
    var y=window.pageYOffset||doc.scrollTop;
    var max=(doc.scrollHeight-window.innerHeight)||1;
    var r=Math.min(1,Math.max(0,y/max));
    /* Telephone : la pastille s'efface des le premier ecran lu, pour ne pas couvrir le texte. */
    if(window.innerWidth<=700){r=Math.min(1,y/350);}
    var o=survol?1:1-r;
    f.style.opacity=o.toFixed(3);
    f.style.pointerEvents=o<0.06?'none':'auto';
    tick=false;}
  function demande(){if(!tick){tick=true;requestAnimationFrame(maj);}}
  f.addEventListener('mouseenter',function(){survol=true;maj();});
  f.addEventListener('mouseleave',function(){survol=false;maj();});
  f.addEventListener('focus',function(){survol=true;maj();});
  f.addEventListener('blur',function(){survol=false;maj();});
  window.addEventListener('scroll',demande,{passive:true});
  window.addEventListener('resize',demande);
  maj();
})();

/* Neige de decembre. Trois garde-fous : elle ne s'affiche que du 1er
   decembre au 5 janvier et disparait donc seule, elle se coupe si le
   visiteur a demande moins d'animations, et elle s'arrete quand l'onglet
   passe en arriere-plan pour ne pas vider la batterie. */
(function(){
  var d=new Date(),m=d.getMonth()+1,j=d.getDate();
  if(!(m===12||(m===1&&j<=5))){return;}
  if(window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches){return;}
  var c=document.createElement('canvas');c.className='neige';c.setAttribute('aria-hidden','true');
  document.body.appendChild(c);
  var x=c.getContext('2d'),w=0,h=0,fl=[],on=true,raf=null;
  function dim(){
    var dp=Math.min(window.devicePixelRatio||1,2);
    w=c.width=Math.floor(innerWidth*dp);h=c.height=Math.floor(innerHeight*dp);
    c.style.width=innerWidth+'px';c.style.height=innerHeight+'px';x.setTransform(dp,0,0,dp,0,0);
    var n=innerWidth<700?75:160;
    fl=[];for(var i=0;i<n;i++){fl.push({
      x:Math.random()*innerWidth,y:Math.random()*innerHeight,
      r:Math.random()*2.1+0.9,v:Math.random()*0.45+0.22,
      o:Math.random()*0.4+0.45,a:Math.random()*Math.PI*2,
      d:Math.random()*0.012+0.004});}
  }
  function pas(){
    x.clearRect(0,0,innerWidth,innerHeight);
    for(var i=0;i<fl.length;i++){var f=fl[i];
      f.y+=f.v;f.a+=f.d;f.x+=Math.sin(f.a)*0.4;
      if(f.y>innerHeight+4){f.y=-4;f.x=Math.random()*innerWidth;}
      if(f.x<-4){f.x=innerWidth+4;}else if(f.x>innerWidth+4){f.x=-4;}
      x.beginPath();x.arc(f.x,f.y,f.r,0,6.283);
      /* Bleu-gris tres pale, et non blanc : le site est clair sur la plus
         grande partie de ses pages, ou des flocons blancs seraient invisibles.
         Cette teinte se lit sur le blanc et passe pour de la neige sur le
         fond olive et le bandeau sombre. */
      x.fillStyle='rgba(188,206,224,'+f.o+')';
      x.shadowColor='rgba(120,140,165,0.5)';x.shadowBlur=2;
      x.fill();x.shadowBlur=0;}
    if(on){raf=requestAnimationFrame(pas);}
  }
  function demarre(){if(!on){on=true;raf=requestAnimationFrame(pas);}}
  function arrete(){on=false;if(raf){cancelAnimationFrame(raf);raf=null;}}
  document.addEventListener('visibilitychange',function(){
    if(document.hidden){arrete();}else{demarre();}});
  var t=null;
  window.addEventListener('resize',function(){clearTimeout(t);t=setTimeout(dim,200);});
  dim();raf=requestAnimationFrame(pas);
})();

(function(){
  var d=new Date(),m=d.getMonth()+1,j=d.getDate();
  if(!(m===12||(m===1&&j<=5))){return;}
  var g=document.querySelector('.guirlande');if(g){g.hidden=false;}
  /* Le rat flottant passe en tenue de Pere Noel. Seul celui du coin bas droit :
     le logo de l'en-tete utilise la meme image et ne change pas. Les
     proportions different un peu, d'ou les nouvelles dimensions. */
  var r=document.querySelector('.asst-rat');
  if(r){r.src='/rat-noel.webp';r.width=98;r.height=160;}
})();
