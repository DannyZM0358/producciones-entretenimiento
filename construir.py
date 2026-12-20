"""Construye el sitio de Producciones para Netlify.

Uso (desde la raíz del repositorio):
    python3 construir.py

Lee la copia de cada artefacto de Claude en fuente/<show>/ (index.html y
data/show.json) y la portada fuente/portada.html, y escribe en sitio/:
    sitio/index.html               portada para elegir el show
    sitio/<show>/index.html        con descargas del navegador y botón «Producciones»
    sitio/<show>/data/show.json
    sitio/_headers
"""
import json
import os
import shutil
import sys

R = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(R, 'fuente')
N = os.path.join(R, 'sitio')

SHOWS = [
    # carpeta, ruta en Netlify (la ruta es también el id de la fila en Supabase)
    ('ilusion', 'ilusion'),
    ('enfiesta2', 'enfiesta2'),
]

# Supabase · proyecto producciones-entretenimiento. La clave publicable es pública por diseño;
# el acceso lo limitan las políticas RLS de public.shows (ver supabase/shows.sql).
SUPA_URL = 'https://airprepghhudokzlbmfy.supabase.co'
SUPA_KEY = 'sb_publishable_SfjpK8OAo1F5HtDpujCxjg_GCFKIm3K'

NUBE_PARCHES = [
    ("shell();ensure();render();", "{NUBE}\nshell();ensure();render();"),
    ("if(!ART){setSave('local');return;}", "if(!ART){NUBE.cambio();return;}"),
    ("async function push(){clearTimeout(saveT);if(!ART||RO)return;", "async function push(){clearTimeout(saveT);if(!ART){NUBE.guardar();return;}if(RO)return;"),
    (".then(j=>{if(j)adopt(j,'srv');", ".then(j=>{setTimeout(()=>NUBE.inicio(),0);if(j)adopt(j,'srv');"),
    ("if(n<30)setTimeout(()=>wait(n+1),200);else setSave('local');", "if(n<30)setTimeout(()=>wait(n+1),200);"),
    ("setSave(ART?(SST==='pend'?'pend':'ok'):'local')", "if(ART)setSave(SST==='pend'?'pend':'ok')"),
]

SAVE_OLD = "async function saveFile(name,data){if(!DL){toast('Las descargas no están disponibles en esta vista');return;}"
SAVE_NEW = ("async function saveFile(name,data){if(!DL){try{const b=data instanceof Blob?data:new Blob([data]);"
            "const u=URL.createObjectURL(b);const a=document.createElement('a');a.href=u;a.download=name;"
            "document.body.appendChild(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(u),4000);}"
            "catch(e){toast('No se pudo descargar el archivo');}return;}")

BACK = """<style>
.prod-back{display:inline-flex;align-items:center;gap:6px;flex:none;min-height:36px;padding:6px 10px;border-radius:8px;
  font:500 13px/1 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;color:inherit;text-decoration:none;opacity:.8;border:1px solid transparent}
.prod-back:hover{opacity:1;border-color:currentColor}
.prod-back:focus-visible{outline:2px solid currentColor;outline-offset:2px}
@media(max-width:720px){.prod-back span{display:none}}
</style>
<script>
(function(){
  function add(){
    var t=document.querySelector('.top');
    if(!t||t.querySelector('.prod-back'))return;
    var a=document.createElement('a');
    a.href='../';a.className='prod-back';a.setAttribute('aria-label','Volver a producciones');
    a.innerHTML='\\u2190 <span>Producciones</span>';
    t.insertBefore(a,t.firstChild);
  }
  add();setTimeout(add,0);document.addEventListener('DOMContentLoaded',add);
})();
</script>
"""


def build_show(folder, route):
    src_dir = os.path.join(P, folder)
    html = open(os.path.join(src_dir, 'index.html'), encoding='utf-8').read()
    if SAVE_OLD not in html:
        sys.exit('No se encontró saveFile en %s: revise el código antes de construir.' % folder)
    html = html.replace(SAVE_OLD, SAVE_NEW, 1)
    html = html.replace("local:'Solo en este dispositivo'", "local:'Conectando…'", 1)
    html = html.replace("busy:'Otra persona guardó: recargue'", "busy:'Otra persona guardó: recargue'", 1)
    nube = open(os.path.join(P, 'nube.js'), encoding='utf-8').read()
    nube = nube.replace('__URL__', SUPA_URL).replace('__KEY__', SUPA_KEY).replace('__ID__', route)
    for viejo, nuevo in NUBE_PARCHES:
        if html.count(viejo) != 1:
            sys.exit('Parche de guardado compartido no aplicable en %s: %s' % (folder, viejo[:50]))
        html = html.replace(viejo, nuevo.replace('{NUBE}', nube), 1)
    i = html.rfind('</body>')
    if i < 0:
        sys.exit('Falta </body> en %s' % folder)
    html = html[:i] + BACK + html[i:]
    out = os.path.join(N, route)
    os.makedirs(os.path.join(out, 'data'), exist_ok=True)
    with open(os.path.join(out, 'index.html'), 'w', encoding='utf-8') as f:
        f.write(html)
    shutil.copyfile(os.path.join(src_dir, 'data', 'show.json'), os.path.join(out, 'data', 'show.json'))
    if os.path.isdir(os.path.join(src_dir, 'data', 'rev')):  # revisiones archivadas del guion (solo lectura)
        shutil.copytree(os.path.join(src_dir, 'data', 'rev'), os.path.join(out, 'data', 'rev'), dirs_exist_ok=True)
    if os.path.isdir(os.path.join(src_dir, 'marca')):  # libro de marca y piezas de identidad del show
        shutil.copytree(os.path.join(src_dir, 'marca'), os.path.join(out, 'marca'), dirs_exist_ok=True)
    data = json.load(open(os.path.join(src_dir, 'data', 'show.json'), encoding='utf-8'))
    print('Listo: sitio/%s/ (%d KB)' % (route, len(html) // 1024))
    return data


def main():
    for folder, route in SHOWS:
        build_show(folder, route)
    shutil.copyfile(os.path.join(P, 'portada.html'), os.path.join(N, 'index.html'))
    shutil.copytree(os.path.join(P, 'fuentes'), os.path.join(N, 'fuentes'), dirs_exist_ok=True)  # tipografías de los PDF
    with open(os.path.join(N, '_headers'), 'w', encoding='utf-8') as f:
        f.write('/*\n  X-Frame-Options: DENY\n  X-Robots-Tag: noindex\n  Referrer-Policy: same-origin\n  X-Content-Type-Options: nosniff\n  Cache-Control: no-cache\n')
    print('Listo: sitio/index.html y sitio/_headers')


if __name__ == '__main__':
    main()
