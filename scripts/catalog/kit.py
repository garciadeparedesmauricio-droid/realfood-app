"""Utilidades comunes del generador de recetas por familias."""
import re
import unicodedata
import zlib

AOVE = 'aceite-de-oliva-virgen-extra'


def slug(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z0-9]+', '-', s).strip('-')


def y(items):
    """Une con comas y 'y' (o 'e' delante de i-/hi-)."""
    items = [i for i in items if i]
    if not items:
        return ''
    if len(items) == 1:
        return items[0]
    last = items[-1]
    low = unicodedata.normalize('NFKD', last).encode('ascii', 'ignore').decode().lower()
    conj = 'e' if (low.startswith('i') or (low.startswith('hi') and not low.startswith(('hie', 'hia')))) else 'y'
    return ', '.join(items[:-1]) + f' {conj} ' + last


def cap(s):
    return s[:1].upper() + s[1:]


def pick(options, key):
    """Elige siempre la misma opción para la misma clave (determinista)."""
    return options[zlib.crc32(key.encode()) % len(options)]


def I(slug_, qty, unit='g', prep=None, opt=False):
    return (slug_, qty, unit, prep, opt)


def r5(x):
    """Redondea gramos a múltiplos de 5 (o de 10 por encima de 200)."""
    step = 10 if x > 200 else 5
    return max(step, int(round(x / step)) * step)


def half(x):
    """Redondea piezas a medias unidades."""
    return max(0.5, round(x * 2) / 2)


def scale(ings, serv):
    """Ingredientes por ración → ingredientes de la receta."""
    out = []
    for s, q, u, p, o in ings:
        if u in ('g', 'ml'):
            q = r5(q * serv)
        elif u == 'unit':
            q = half(q * serv)
            if q == int(q):
                q = int(q)
        elif u in ('tbsp', 'tsp'):
            q = max(0.5, round(q * serv * 2) / 2)
            if q == int(q):
                q = int(q)
        else:  # pinch
            q = 1
        out.append((s, q, u, p, o))
    return merge(out)


def merge(ings):
    """Junta ingredientes repetidos con la misma unidad."""
    seen = {}
    out = []
    for s, q, u, p, o in ings:
        k = (s, u)
        if k in seen:
            i = seen[k]
            s0, q0, u0, p0, o0 = out[i]
            if u == 'pinch':
                continue
            out[i] = (s0, q0 + q, u0, p0 or p, o0 and o)
        else:
            seen[k] = len(out)
            out.append((s, q, u, p, o))
    # Una receta no puede repetir ingrediente aunque cambie la unidad.
    final, names = [], set()
    for row in out:
        if row[0] in names:
            continue
        names.add(row[0])
        final.append(row)
    return final


def recipe(title, desc, steps, tip, prep, cook, serv, diff, meals, eq, ings, family, photo=None):
    return dict(title=title, desc=desc, steps=steps, tip=tip, prep=prep, cook=cook,
                serv=serv, diff=diff, meals=meals, eq=eq, ings=ings, family=family,
                photo=photo or title)


SEASON = [I(AOVE, 0.5, 'tbsp'), I('sal', 1, 'pinch'), I('pimienta-negra-molida', 1, 'pinch', None, True)]
