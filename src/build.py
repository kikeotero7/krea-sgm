import base64, os, json, shutil
from PIL import Image
os.chdir(os.path.dirname(os.path.abspath(__file__)))
b=lambda f:'data:image/webp;base64,'+base64.b64encode(open(f,'rb').read()).decode()
src=open('src.html',encoding='utf-8').read()
for k,f in (('__LOGO_FULL__','logo-full-s.webp'),('__LOGO_MARK__','logo-mark-s.webp'),('__LOGO_LOGIN__','logo-login.webp'),('__KV_ARQUITECTURA__','photos/kv-arquitectura.webp')):
    src=src.replace(k,b(f))
# Datos del titular (Sergio) para el aviso legal: vienen de los secretos de GitHub al publicar, nunca se guardan en el repo
import html
def dato(n):
    v=(os.environ.get(n) or '').strip() or '(se muestra en la app publicada)'
    return html.escape(v).replace('`','&#96;').replace('$','&#36;').replace('\\','&#92;')
for k,n in (('__SGM_NIF__','SGM_NIF'),('__SGM_DOMICILIO__','SGM_DOMICILIO'),('__SGM_CORREO__','SGM_CORREO')):
    src=src.replace(k,dato(n))
# letras y librerías desde el propio hosting (fonts/ y vendor/), nunca de Google ni de un CDN: verían la IP de quien abre la app
open('sgm-presupuestos.html','w',encoding='utf-8').write(src.replace('__BASE__',''))   # demo (artifact)
demo_src=src.replace('__BASE__','../')   # la demo vive en dist/demo/
src=src.replace('__BASE__','')
# real app
real=src.replace('const DEMO=true;','const DEMO=false;',1)
title_end=real.index('</title>')+len('</title>')
head_extra='''
<link rel="manifest" href="manifest.webmanifest">
<link rel="icon" type="image/png" sizes="192x192" href="sgm-icono2-192.png">
<link rel="apple-touch-icon" href="sgm-icono2-apple.png">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="default">
<meta name="apple-mobile-web-app-title" content="SGM">
<meta name="robots" content="noindex, nofollow">
<meta name="description" content="Presupuestos, facturas, clientes y obras de Construcciones SGM.">'''
reset='<style>:root{color-scheme:light;padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}body{margin:0;font:14px system-ui,sans-serif}img{max-width:100%}[hidden]{display:none!important}</style>'
doc='<!doctype html>\n<html lang="es">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">\n'+reset+'\n'+real[:title_end]+head_extra+'\n'
rest=real[title_end:]
# move <link>/<script src>/<style> that precede the app div into head
cut=rest.index('<div class="app" id="app"></div>')
doc+=rest[:cut]+'\n</head>\n<body>\n'+rest[cut:]+'\n</body>\n</html>\n'
d='dist'; shutil.rmtree(d,ignore_errors=True); os.makedirs(d,exist_ok=True)  # en Windows la carpeta puede quedar abierta por el servidor local
open(f'{d}/index.html','w',encoding='utf-8').write(doc)
# public demo (sample data, own login, not installable)
dm=demo_src.replace('<title>SGM Presupuestos</title>','<title>SGM Presupuestos · Demo</title>',1)
te=dm.index('</title>')+len('</title>')
dhead='\n<link rel="icon" type="image/png" sizes="192x192" href="../sgm-icono2-192.png">\n<meta name="robots" content="noindex, nofollow">\n<meta name="description" content="Demo de la app de presupuestos de Construcciones SGM, por KREAVANCE.">'
drest=dm[te:];dc=drest.index('<div class="app" id="app"></div>')
ddoc='<!doctype html>\n<html lang="es">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">\n'+reset+'\n'+dm[:te]+dhead+'\n'+drest[:dc]+'\n</head>\n<body>\n'+drest[dc:]+'\n</body>\n</html>\n'
os.makedirs(f'{d}/demo',exist_ok=True);open(f'{d}/demo/index.html','w',encoding='utf-8').write(ddoc)
for c in ('fonts','vendor'): shutil.copytree(c,f'{d}/{c}')   # también las usa el portafolio (../fonts/)
# icons
mark=Image.open('logo-mark.png').convert('RGBA')
def icon(size,pad,name,bg=(255,255,255,255),radius=0):
    im=Image.new('RGBA',(size,size),bg)
    w=int(size*(1-2*pad)); h=int(mark.size[1]*w/mark.size[0]); m=mark.resize((w,h),Image.LANCZOS)
    im.alpha_composite(m,((size-w)//2,(size-h)//2))
    im.convert('RGB').save(f'{d}/{name}',optimize=True)
icon(192,.17,'sgm-icono2-192.png'); icon(512,.17,'sgm-icono2-512.png'); icon(512,.17,'sgm-icono2-512-maskable.png'); icon(180,.12,'sgm-icono2-apple.png')
json.dump({"name":"SGM · Presupuestos","short_name":"SGM","description":"Presupuestos, facturas, clientes y obras de Construcciones SGM.","lang":"es","start_url":"./","scope":"./","display":"standalone","orientation":"any","background_color":"#f2f5f0","theme_color":"#14741a",
 "icons":[{"src":"sgm-icono2-192.png","sizes":"192x192","type":"image/png"},{"src":"sgm-icono2-512.png","sizes":"512x512","type":"image/png"},{"src":"sgm-icono2-512-maskable.png","sizes":"512x512","type":"image/png","purpose":"maskable"}]},
 open(f'{d}/manifest.webmanifest','w',encoding='utf-8'),ensure_ascii=False,indent=1)
open(f'{d}/sw.js','w').write('''// SGM · app sin conexión: guarda la app, las letras y las librerías (todo del propio hosting) para abrirla sin internet
const CACHE='sgm-v12';
const SHELL=['./','./index.html','./manifest.webmanifest','./sgm-icono2-192.png','./sgm-icono2-512.png','./sgm-icono2-apple.png','./fonts/fonts.css','./vendor/html2canvas.min.js','./vendor/jspdf.umd.min.js'];
self.addEventListener('install',e=>{e.waitUntil(caches.open(CACHE).then(c=>c.addAll(SHELL)).then(()=>self.skipWaiting()))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==CACHE).map(k=>caches.delete(k)))).then(()=>self.clients.claim()).then(()=>self.clients.matchAll({type:'window'})).then(cs=>cs.forEach(c=>{try{c.navigate(c.url)}catch(e){}})))});
self.addEventListener('fetch',e=>{
  const r=e.request;if(r.method!=='GET')return;
  const u=new URL(r.url);
  const own=u.origin===location.origin&&(u.pathname==='/'||u.pathname==='/index.html');
  if(u.origin!==location.origin)return;
  if(!own&&!/\\.(png|webmanifest)$/.test(u.pathname)&&!/^\\/(fonts|vendor)\\//.test(u.pathname))return;
  if(r.mode==='navigate'){e.respondWith(fetch(r).then(res=>{const c=res.clone();caches.open(CACHE).then(x=>x.put('./index.html',c));return res}).catch(()=>caches.match('./index.html')));return}
  e.respondWith(caches.match(r).then(hit=>{const net=fetch(r).then(res=>{if(res.ok){const c=res.clone();caches.open(CACHE).then(x=>x.put(r,c))}return res}).catch(()=>hit);return hit||net}))
});
''')
open(f'{d}/.htaccess','w').write('''# Forzar HTTPS (necesario para instalar la app y compartir archivos)
RewriteEngine On
RewriteCond %{HTTPS} off
RewriteRule ^ https://%{HTTP_HOST}%{REQUEST_URI} [L,R=301]
# Que el navegador compruebe siempre si hay versión nueva
<FilesMatch "\\.(html|js|webmanifest)$">
  Header set Cache-Control "no-cache"
</FilesMatch>
AddType application/manifest+json .webmanifest
''')
print(os.listdir(d), os.path.getsize(f'{d}/index.html'))
