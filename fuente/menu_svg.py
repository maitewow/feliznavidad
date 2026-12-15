"""Arma el SVG del menú con colores por variable CSS (uno por rol), a partir de menu-light.svg.
Los colores de cada colorway salen de menu-light / menu-red / menu-green (mismo orden de elementos)."""
import re, os
AQUI = os.path.dirname(os.path.abspath(__file__))
X_START = '<path d="M377.5 15.5611'

def menu_svg():
    t = open(os.path.join(AQUI, 'menu-light.svg'), encoding='utf8').read()
    inner = re.search(r'<svg[^>]*>(.*)</svg>', t, re.S).group(1)
    # ilustración de abajo (grupo clip5): color propio por colorway
    inner = re.sub(r'(<g clip-path="url\(#clip5_[^"]*\)">)(.*?)(</g>)',
                   lambda m: m.group(1) + re.sub(r'fill="#[0-9A-Fa-f]{6}"', 'style="fill:var(--m-ilus)"', m.group(2)) + m.group(3),
                   inner, count=1, flags=re.S)
    idx = [0]
    def rol(m):
        i = idx[0]; idx[0] += 1
        color = m.group(1).upper()
        if i == 0: var = '--m-fondo'                 # fondo
        elif i in (1, 2): var = '--m-logo'           # "Menu" y su subrayado
        elif i == 3: return m.group(0)              # X (se quita abajo)
        elif color == '#09170D': var = '--m-titulo'  # PICOTEO, PRINCIPALES, POSTRE, BEBIDAS
        elif color == '#AEB97C': var = '--m-copas'   # copas y destellos
        else: var = '--m-texto'                      # platos, bebidas y estrellas
        return f'style="fill:var({var})"'
    inner = re.sub(r'(?<!clipPath )fill="(#[0-9A-Fa-f]{6})"', rol, inner)
    inner, n = re.subn(r'\s*' + re.escape(X_START) + r'[^>]*/>', '', inner)
    assert n == 1
    return f'<svg class="menu-arte" width="390" height="1559" viewBox="0 0 390 1559" fill="none" aria-hidden="true">{inner.strip()}</svg>'
