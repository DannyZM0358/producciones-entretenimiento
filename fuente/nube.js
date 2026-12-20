/* Guardado compartido en Supabase (solo en el sitio de Netlify). Una fila por show en public.shows. */
const NUBE=(()=>{const URL_='__URL__/rest/v1/shows',KEY='__KEY__',ID='__ID__',H={apikey:KEY,Authorization:'Bearer '+KEY,'Content-Type':'application/json'};
  let ver=null,sucio=false,guardando=false,otra=false,t=0,listo=false;
  const req=(q,o)=>fetch(URL_+q,Object.assign({headers:Object.assign({},H,(o&&o.h)||{}),cache:'no-store'},o||{})).then(r=>r.ok?r.json():r.json().catch(()=>({})).then(b=>{throw Object.assign(new Error('nube'),{status:r.status,body:b});}));
  const borrador=()=>{try{return JSON.parse(localStorage.getItem(LK)||'null');}catch(_){return null;}};
  const limpia=()=>{try{localStorage.removeItem(LK);}catch(_){}};
  function toma(row,aviso){ver=row.version;S=row.data;ensure();sucio=false;limpia();render();setSave('ok');if(aviso)toast(aviso);}
  async function inicio(){try{const rows=await req('?id=eq.'+ID+'&select=data,version');
      if(!rows.length){const r=await req('',{method:'POST',h:{Prefer:'return=representation'},body:JSON.stringify({id:ID,data:JSON.parse(JSON.stringify(S,rep))})}).catch(e=>{if(e.status===409)return null;throw e;});if(!r){listo=false;return inicio();}ver=r[0].version;limpia();setSave('ok');}
      else{const row=rows[0],dr=borrador();ver=row.version;if(dr&&(dr.savedAt||0)>((row.data&&row.data.savedAt)||0)){sucio=true;listo=true;toast('Subiendo los cambios guardados en este dispositivo…');return guardar();}toma(row);}
      listo=true;}catch(e){setSave('err');setTimeout(inicio,10000);}}
  function cambio(){sucio=true;setSave('pend');clearTimeout(t);if(listo)t=setTimeout(guardar,1500);}
  async function guardar(){clearTimeout(t);if(!listo||RO)return;if(guardando){otra=true;return;}guardando=true;setSave('saving');
    try{const r=await req('?id=eq.'+ID+'&version=eq.'+ver+'&select=version',{method:'PATCH',h:{Prefer:'return=representation'},body:JSON.stringify({data:JSON.parse(JSON.stringify(S,rep))})});
      if(r.length){ver=r[0].version;if(!otra){sucio=false;limpia();setSave('ok');}}
      else{const rows=await req('?id=eq.'+ID+'&select=data,version');try{localStorage.setItem(LK+'-conflicto',JSON.stringify(S,rep));}catch(_){}otra=false;if(rows.length)toma(rows[0],'Alguien guardó desde otro dispositivo: se cargó esa versión y su último cambio no entró.');}
    }catch(e){setSave('err');t=setTimeout(guardar,10000);}
    guardando=false;if(otra){otra=false;guardar();}}
  async function sondeo(){if(!listo||sucio||guardando||document.hidden)return;try{const v=await req('?id=eq.'+ID+'&select=version');if(v.length&&v[0].version>ver&&!sucio&&!guardando){const rows=await req('?id=eq.'+ID+'&select=data,version');if(rows.length&&!sucio&&!guardando)toma(rows[0]);}}catch(_){}}
  setInterval(sondeo,12000);document.addEventListener('visibilitychange',()=>{if(!document.hidden)sondeo();});
  window.addEventListener('beforeunload',e=>{if(sucio){e.preventDefault();e.returnValue='';}});
  async function revision(rid){const r=await fetch('__URL__/rest/v1/shows_revisiones?show_id=eq.'+ID+'&rev_id=eq.'+encodeURIComponent(rid)+'&select=data',{headers:H,cache:'no-store'});if(!r.ok)return null;const j=await r.json();return j.length?j[0].data:null;}
  return {inicio,cambio,guardar,revision};})();
