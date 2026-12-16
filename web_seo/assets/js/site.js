/* e-PhotoID Express — Navigation + drawer accessible (focus trap) */
(function(){
  var burger=document.querySelector('.burger');
  var drawer=document.querySelector('.drawer');
  var backdrop=document.querySelector('.drawer-backdrop');
  var lastFocus=null;

  function focusable(){
    if(!drawer)return [];
    return Array.prototype.slice.call(drawer.querySelectorAll('a[href],button:not([disabled]),input:not([disabled]),[tabindex]:not([tabindex="-1"])'));
  }
  function setOpen(open){
    document.body.classList.toggle('drawer-open',open);
    if(burger)burger.setAttribute('aria-expanded',open?'true':'false');
    if(drawer){
      if(open){drawer.removeAttribute('hidden')}
      else{drawer.setAttribute('hidden','')}
    }
    if(open){
      lastFocus=document.activeElement;
      var f=focusable();
      if(f.length)f[0].focus();
    }else if(lastFocus&&lastFocus.focus){
      lastFocus.focus();
    }
  }
  if(burger)burger.addEventListener('click',function(){setOpen(true)});
  if(backdrop)backdrop.addEventListener('click',function(){setOpen(false)});
  document.addEventListener('keydown',function(e){
    if(e.key==='Escape'&&document.body.classList.contains('drawer-open'))setOpen(false);
    if(e.key==='Tab'&&document.body.classList.contains('drawer-open')){
      var f=focusable();if(!f.length)return;
      var first=f[0],last=f[f.length-1];
      if(e.shiftKey&&document.activeElement===first){e.preventDefault();last.focus()}
      else if(!e.shiftKey&&document.activeElement===last){e.preventDefault();first.focus()}
    }
  });
  if(drawer){
    drawer.querySelectorAll('.drawer__nav a').forEach(function(a){
      a.addEventListener('click',function(){setOpen(false)});
    });
  }
  // Année dynamique (O-8)
  document.querySelectorAll('[data-year]').forEach(function(el){el.textContent=new Date().getFullYear()});

  // ── Lightbox galerie (presentation-app) ──────────────────
  var lb=document.getElementById('lightbox');
  if(lb){
    var lbImg=lb.querySelector('.lightbox__img-wrap img');
    var lbCaption=lb.querySelector('.lightbox__caption');
    var lbDl=lb.querySelector('.lightbox__btn--dl');
    var lbPrint=lb.querySelector('.lightbox__btn--print');
    var lbShare=lb.querySelector('.lightbox__btn--share');
    var lbClose=lb.querySelector('.lightbox__close');
    var lbBackdrop=lb.querySelector('.lightbox__backdrop');
    var lastActive=null;

    function openLightbox(src,alt,caption){
      lbImg.src=src;
      lbImg.alt=alt||'';
      lbCaption.textContent=caption||alt||'';
      lbDl.href=src;
      lbDl.download=src.split('/').pop();
      lb.removeAttribute('hidden');
      document.body.classList.add('no-scroll');
      lastActive=document.activeElement;
      lbClose.focus();
    }
    function closeLightbox(){
      lb.setAttribute('hidden','');
      document.body.classList.remove('no-scroll');
      lbImg.src='';
      if(lastActive&&lastActive.focus)lastActive.focus();
    }

    document.querySelectorAll('.gallery-item').forEach(function(fig){
      fig.setAttribute('tabindex','0');
      fig.setAttribute('role','button');
      fig.setAttribute('aria-haspopup','dialog');
      function trigger(){
        var img=fig.querySelector('img');
        var cap=fig.querySelector('figcaption');
        var downloadSrc=fig.getAttribute('data-download')||img.getAttribute('data-download')||img.src;
        openLightbox(img.src,img.alt,cap?cap.textContent:'');
        lbDl.href=downloadSrc;
        lbDl.download=downloadSrc.split('/').pop();
      }
      fig.addEventListener('click',trigger);
      fig.addEventListener('keydown',function(e){if(e.key==='Enter'||e.key===' '){e.preventDefault();trigger();}});
    });

    lbClose.addEventListener('click',closeLightbox);
    lbBackdrop.addEventListener('click',closeLightbox);
    document.addEventListener('keydown',function(e){
      if(e.key==='Escape'&&!lb.hasAttribute('hidden'))closeLightbox();
    });

    lbPrint.addEventListener('click',function(){
      var w=window.open('');
      w.document.write('<link rel="stylesheet" href="'+location.origin+'/assets/css/print.css"><img src="'+lbImg.src+'">');
      w.document.close();
      w.focus();
      w.print();
      w.close();
    });

    lbShare.addEventListener('click',function(){
      if(navigator.share){
        navigator.share({title:lbImg.alt,text:lbCaption.textContent,url:lbImg.src}).catch(function(){});
      }else{
        var urls={
          facebook:'https://www.facebook.com/sharer/sharer.php?u='+encodeURIComponent(lbImg.src),
          twitter:'https://twitter.com/intent/tweet?url='+encodeURIComponent(lbImg.src)+'&text='+encodeURIComponent(lbImg.alt),
          linkedin:'https://www.linkedin.com/sharing/share-offsite/?url='+encodeURIComponent(lbImg.src),
          whatsapp:'https://api.whatsapp.com/send?text='+encodeURIComponent(lbImg.alt+' '+lbImg.src)
        };
        var menu=document.getElementById('lb-share-menu');
        if(!menu){
          menu=document.createElement('div');
          menu.id='lb-share-menu';
          menu.className='lb-share-menu';
          ['Facebook','Twitter / X','LinkedIn','WhatsApp'].forEach(function(name,i){
            var k=['facebook','twitter','linkedin','whatsapp'][i];
            var btn=document.createElement('a');
            btn.href='#';
            btn.className='lb-share-btn';
            btn.textContent=name;
            btn.addEventListener('click',function(e){e.preventDefault();window.open(urls[k],'_blank','noopener,width=600,height=450');menu.remove();});
            menu.appendChild(btn);
          });
          lb.querySelector('.lightbox__body').appendChild(menu);
        }else{
          menu.remove();
        }
      }
    });
  }
})();
