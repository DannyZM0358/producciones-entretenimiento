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
    # carpeta, ruta en Netlify
    ('ilusion', 'ilusion'),
    ('la-mezcla-perfecta', 'la-mezcla-perfecta'),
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
    html = html.replace("local:'Solo en este dispositivo'", "local:'Guardado en este navegador'", 1)
    i = html.rfind('</body>')
    if i < 0:
        sys.exit('Falta </body> en %s' % folder)
    html = html[:i] + BACK + html[i:]
    out = os.path.join(N, route)
    os.makedirs(os.path.join(out, 'data'), exist_ok=True)
    with open(os.path.join(out, 'index.html'), 'w', encoding='utf-8') as f:
        f.write(html)
    shutil.copyfile(os.path.join(src_dir, 'data', 'show.json'), os.path.join(out, 'data', 'show.json'))
    data = json.load(open(os.path.join(src_dir, 'data', 'show.json'), encoding='utf-8'))
    print('Listo: sitio/%s/ (%d KB)' % (route, len(html) // 1024))
    return data


def main():
    for folder, route in SHOWS:
        build_show(folder, route)
    shutil.copyfile(os.path.join(P, 'portada.html'), os.path.join(N, 'index.html'))
    with open(os.path.join(N, '_headers'), 'w', encoding='utf-8') as f:
        f.write('/*\n  X-Frame-Options: DENY\n  X-Robots-Tag: noindex\n  Referrer-Policy: same-origin\n  X-Content-Type-Options: nosniff\n  Cache-Control: no-cache\n')
    print('Listo: sitio/index.html y sitio/_headers')


if __name__ == '__main__':
    main()
