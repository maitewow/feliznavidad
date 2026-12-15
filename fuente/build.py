import re,base64
SRC='/mnt/user-data/uploads/Navidad/'
SETS={'crema':('Light','light'),'bordo':('Red','red'),'oliva':('Green','green')}
# archivo de cada pieza por colorway
FILES={
 'titulo':lambda f,s:'Layer_1.svg',
 'feliz':lambda f,s:'Layer_1-1.svg',
 'arbol':lambda f,s:'Layer_1-2.svg',
 'mesa':lambda f,s:f'Ilus-{s}.svg',
}
POS={'titulo':(0,340),'feliz':(1,63),'arbol':(110,777),'mesa':(0,1172)}
CLS={'titulo':'x-titulo','feliz':'x-feliz','arbol':'x-arbol','mesa':'x-mesa'}
# color de fondo y de tinta del dibujo de la mesa, tal como vienen en cada export
BG_INK={'crema':('#F0F2DD','#660000'),'bordo':('#660000','#C4B496'),'oliva':('#454820','#C4B496')}

def svg_block(path, key, setname):
    t=open(path,encoding='utf8').read()
    m=re.search(r'<svg([^>]*)>(.*)</svg>',t,re.S)
    attrs,inner=m.group(1),m.group(2)
    w=re.search(r'width="([\d.]+)"',attrs).group(1); h=re.search(r'height="([\d.]+)"',attrs).group(1)
    vb=re.search(r'viewBox="([^"]+)"',attrs).group(1)
    if key=='mesa':
        bg,ink=BG_INK[setname]
        inner=re.sub(r'fill="%s"'%re.escape(bg),'style="fill:var(--fondo)"',inner,flags=re.I)
        inner=re.sub(r'fill="%s"'%re.escape(ink),'fill="currentColor"',inner,flags=re.I)
    else:
        inner=re.sub(r'fill="#[0-9A-Fa-f]{6}"','fill="currentColor"',inner)
    inner=inner.replace('id="clip0_',f'id="{setname}-clip0_').replace('url(#clip0_',f'url(#{setname}-clip0_')
    x,y=POS[key]
    return f'<svg class="{CLS[key]}" style="left:{x}px;top:{y}px" width="{w}" height="{h}" viewBox="{vb}" fill="none" aria-hidden="true">{inner}</svg>'

img=base64.b64encode(open('stamp_small.png','rb').read()).decode()
sets_html=[]
for setname,(folder,low) in SETS.items():
    blocks=''.join(svg_block(SRC+folder+'/'+FILES[k](folder,low), k, setname) for k in ['titulo','feliz','arbol','mesa'])
    sets_html.append(f'<div class="set" data-set="{setname}">{blocks}</div>')
html=open('template.html',encoding='utf8').read()
def inline_svg(path, prefix):
    t=open(path,encoding='utf8').read()
    m=re.search(r'<svg([^>]*)>(.*)</svg>',t,re.S)
    attrs,inner=m.group(1),m.group(2)
    vb=re.search(r'viewBox="([^"]+)"',attrs).group(1)
    inner=re.sub(r'fill="#[0-9A-Fa-f]{6}"','fill="currentColor"',inner)
    inner=re.sub(r'id="clip0_',f'id="{prefix}-clip0_',inner).replace('url(#clip0_',f'url(#{prefix}-clip0_')
    return f'<svg viewBox="{vb}" fill="none" aria-hidden="true">{inner}</svg>'
G='/mnt/user-data/uploads/Navidad/Light/'
html=html.replace('<!--SETS-->','\n'.join(sets_html)).replace('__STAMP__',img)
html=html.replace('<!--COPA_L-->',inline_svg(G+'left glass.svg','gl'))
html=html.replace('<!--COPA_R-->',inline_svg(G+'right glass.svg','gr'))
html=html.replace('<!--SP1-->',inline_svg(G+'sparkle 1.svg','s1'))
html=html.replace('<!--SP2-->',inline_svg(G+'sparkle 2.svg','s2'))
t=open('menu-light.svg',encoding='utf8').read()
inner=re.search(r'<svg[^>]*>(.*)</svg>',t,re.S).group(1)
inner=re.sub(r'\s*<path d="M377.5 15.5611[^>]*/>','',inner)   # la X va en el botón de cerrar
for hexc,var in {'#454820':'--m-fondo','#D3BE90':'--m-texto','#09170D':'--m-titulo','#AEB97C':'--m-copas'}.items():
    inner=inner.replace(f'fill="{hexc}"',f'style="fill:var({var})"')   # colores del menú por colorway
html=html.replace('<!--MENU_SVG-->',f'<svg class="menu-arte" width="390" height="1559" viewBox="0 0 390 1559" fill="none" aria-hidden="true">{inner.strip()}</svg>')
open('index.html','w',encoding='utf8').write(html)
print('ok',len(html))
