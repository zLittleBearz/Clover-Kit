/* Clover Kit shim: ทำให้ปุ่มดาวน์โหลด (blob) ใช้ได้ในแอพ Android + เปิดลิงก์ออก Chrome */
(function(){
  var C=window.Capacitor;
  var native=!!(C&&C.isNativePlatform&&C.isNativePlatform());
  function call(plugin,method,opts){
    var P=C&&C.Plugins&&C.Plugins[plugin];
    if(P&&typeof P[method]==='function')return P[method](opts);
    if(C&&typeof C.nativePromise==='function')return C.nativePromise(plugin,method,opts||{});
    return Promise.reject(new Error('plugin '+plugin+' ไม่พร้อม'));
  }
  window.MimeeApp={
    native:native,
    openExternal:function(url){
      return call('AppLauncher','openUrl',{url:url}).catch(function(){window.open(url,'_blank')});
    }
  };
  if(!native)return;

  function toast(msg,bad){
    var d=document.createElement('div');
    d.textContent=msg;
    d.style.cssText='position:fixed;left:50%;top:calc(16px + env(safe-area-inset-top,0px));transform:translateX(-50%);max-width:90vw;'+
      'z-index:2147483647;padding:10px 16px;border-radius:14px;font:600 14px/1.4 system-ui,sans-serif;color:#fff;text-align:center;'+
      'box-shadow:0 4px 16px rgba(0,0,0,.3);background:'+(bad?'#c0261d':'#12804f');
    document.body.appendChild(d);
    setTimeout(function(){d.remove()},bad?6000:4500);
  }
  function blobToB64(blob){
    return new Promise(function(res,rej){
      var r=new FileReader();
      r.onload=function(){var s=String(r.result);res(s.slice(s.indexOf(',')+1))};
      r.onerror=function(){rej(r.error)};
      r.readAsDataURL(blob);
    });
  }
  async function saveBlobUrl(url,name){
    name=String(name||'file').replace(/[\\\/:*?"<>|]+/g,'_');
    var blob=await (await fetch(url)).blob();
    var b64=await blobToB64(blob);
    try{                                   // 1) บันทึกลง Documents/Clover Kit
      try{await call('Filesystem','requestPermissions')}catch(e){}
      await call('Filesystem','writeFile',{path:'Clover Kit/'+name,data:b64,directory:'DOCUMENTS',recursive:true});
      toast('บันทึกแล้ว: Documents/Clover Kit/'+name);
      return;
    }catch(e){console.warn('Documents write failed',e)}
    var r=await call('Filesystem','writeFile',{path:name,data:b64,directory:'CACHE'});   // 2) สำรอง: เปิดหน้าต่างแชร์
    await call('Share','share',{title:name,files:[r.uri]});
  }
  function isDl(a){return a&&a.hasAttribute&&a.hasAttribute('download')&&/^(blob:|data:)/.test(a.href)}
  function handle(a){
    saveBlobUrl(a.href,a.getAttribute('download')).catch(function(e){toast('บันทึกไม่สำเร็จ: '+((e&&e.message)||e),true)});
  }
  var origClick=HTMLAnchorElement.prototype.click;
  HTMLAnchorElement.prototype.click=function(){
    if(isDl(this)){handle(this);return}
    return origClick.apply(this,arguments);
  };
  document.addEventListener('click',function(e){
    var a=e.target&&e.target.closest&&e.target.closest('a[download]');
    if(isDl(a)){e.preventDefault();e.stopPropagation();handle(a)}
  },true);
})();
