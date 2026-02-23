def bresenham_circle(cx, cy, r):
    points = []

    def add_octatants(x, y):
        candidates = [
            (cx + x, cy + y),
            (cx - x, cy + y),
            (cx + x, cy - y),
            (cx - x, cy - y),
            # inverze
            (cx + y, cy + x),
            (cx - y, cy + x),
            (cx + y, cy - x),
            (cx - y, cy - x),
        ]
        for p in candidates:
            points.append(p)

    # fuknce f(x,y) = x*x + y*y - r*r
    # = 0 => bod je na kružnici
    # > 0 => bod leží vně kružnice
    # < 0 => bod leží uvnitř kružnice
    # d = f(x+1, y+1/2) midpoint

    x = 0
    y = r
    # pro druhý oktant d vyjde jako 1.25 - r, chci se zbavit floatu 1-r
    # vzhledem k tomu že x je 0 vůbec s ním nemusíme počítat a y = r...
    d = 1 - r

    add_octatants(x, y)

    while x < y:
        x += 1
        # pro dalšího soused leží midpoint pod kružnicí, vybarvíme tedy buňku (x+1, y)
        if d < 0:
            # přírůstek d = d' - d = f(x+2, y - 1/2) - f(x+1, y - 1/2) = 2x + 3 po zjednodušení
            # musíme ale zohlednit to, že jsme k x už 1 přičítali, proto 2*x + 1
            d += 2 * x + 1
        # pro dalšího souseda leží midpoint nad kružnicí, vybereme tedy buňku (x+1, y-1)
        else:
            # přírůstek d = d' - d = f(x+2, y - 3/2) - f(x+1, y - 1/2) = 2(x-y) + 5 po zjednodušení
            # opět musíme zohlednit, že jsem hodnoty x a y již inkrementovali => 2*(x-y) + 1
            y -= 1
            d += 2 * (x - y) + 1

        # vykreslí další bod
        add_octatants(x, y)

    return points