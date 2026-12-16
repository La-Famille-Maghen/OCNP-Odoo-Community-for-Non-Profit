/* e-PhotoID Express — Bandeau consentement cookies (RGPD/ePrivacy) */
(function(){
  var KEY='epx_consent_v1';
  var stored=null;
  try{stored=localStorage.getItem(KEY)}catch(e){}
  if(stored==='accepted'||stored==='rejected')return;

  var b=document.createElement('div');
  b.className='cookie-banner';
  b.setAttribute('role','dialog');
  b.setAttribute('aria-live','polite');
  b.setAttribute('aria-label','Consentement cookies');
  b.innerHTML=''+
    '<div class="cookie-banner__inner">'+
      '<div class="cookie-banner__text">'+
        '<strong>🍪 Cookies &amp; vie privée</strong><br>'+
        'Ce site utilise des cookies strictement nécessaires ainsi qu\'une mesure d\'audience '+
        '<em>anonyme et sans cookie</em> par défaut (PostHog Cloud EU). Aucun traceur publicitaire, '+
        'aucun profilage. En acceptant, vous nous aidez à mesurer nos pages (cookie de mesure). '+
        '<a href="/informations-legales/cookies.html">En savoir plus</a>.'+
      '</div>'+
      '<div class="cookie-banner__actions">'+
        '<button type="button" class="btn btn-ghost cookie-banner__btn" data-act="reject">Refuser</button>'+
        '<button type="button" class="btn btn-primary cookie-banner__btn" data-act="accept">Accepter</button>'+
      '</div>'+
    '</div>';
  document.body.appendChild(b);
  function close(v){try{localStorage.setItem(KEY,v)}catch(e){}b.remove()}
  b.querySelector('[data-act="accept"]').addEventListener('click',function(){close('accepted')});
  b.querySelector('[data-act="reject"]').addEventListener('click',function(){close('rejected')});
})();
