#!/usr/bin/env python3
"""Genera resultados_kano.csv, resultados_votacion.csv, resultados_spearman.csv y completa resultados_moscow.csv."""
import csv
from collections import Counter
from pathlib import Path

D = Path(__file__).resolve().parent
ESCALA = {"Me gusta": 0, "Lo espero": 1, "Me da igual": 2, "Lo tolero": 3, "No me gusta": 4}
TABLA = ["QAAAO", "RIIIM", "RIIIM", "RIIIM", "RRRRQ"]  # fila: funcional; columna: disfuncional
NIVEL = {"Must": 4, "Should": 3, "Could": 2, "Won't": 1}


def leer(nombre):
    with open(D / nombre, encoding="utf-8-sig", newline="") as f:
        return list(csv.reader(f))


def escribir(nombre, filas):
    with open(D / nombre, "w", encoding="utf-8-sig", newline="") as f:
        csv.writer(f).writerows(filas)


def rangos(v):
    o = sorted(v, reverse=True)
    return [o.index(x) + (o.count(x) + 1) / 2 for x in v]


def main():
    kano = leer("respuestas_Kano.csv")
    sal = [["caracteristica", "requisito", "A", "O", "M", "I", "R", "Q", "categoria_final"]]
    ini = next(i for i, h in enumerate(kano[0]) if "función. " in h)  # primera pregunta
    for n, i in enumerate(range(ini, len(kano[0]), 2), 1):
        rid = kano[0][i].split("función. ")[1].split(" ")[0]
        c = Counter(TABLA[ESCALA[f[i]]][ESCALA[f[i + 1]]] for f in kano[1:])
        final = max("MOAIRQ", key=lambda x: (c[x], -"MOAIRQ".index(x)))
        sal.append([f"F{n}", rid] + [c[x] for x in "AOMIRQ"] + [final])
    escribir("resultados_kano.csv", sal)

    v = leer("respuestas_Votacion_Ponderada.csv")
    personas = [f[0] for f in v[1:]]
    cols = [i for i, h in enumerate(v[0]) if h.startswith(("RF-", "RC-"))]
    ids = [v[0][i].split(". ")[0] for i in cols]
    puntos = [[int(f[i]) for f in v[1:]] for i in cols]
    total = [sum(p) for p in puntos]
    rv = rangos(total)
    escribir("resultados_votacion.csv",
             [["requisito"] + personas + ["total", "promedio", "rango_votacion"]]
             + [[i] + p + [t, round(t / len(p), 2), r] for i, p, t, r in zip(ids, puntos, total, rv)])

    m = leer("resultados_moscow.csv")
    assert [f[0] for f in m[1:]] == ids
    nivel = [NIVEL[f[1]] for f in m[1:]]
    rm = rangos(nivel)
    esfuerzo = sum(int(f[2]) for f in m[1:])
    for f, r in zip(m[1:], rm):
        f[3], f[4] = round(100 * int(f[2]) / esfuerzo, 2), r
    escribir("resultados_moscow.csv", m)

    mx, my = sum(rm) / len(rm), sum(rv) / len(rv)
    rho = sum((a - mx) * (b - my) for a, b in zip(rm, rv)) / (
        sum((a - mx) ** 2 for a in rm) * sum((b - my) ** 2 for b in rv)) ** 0.5
    escribir("resultados_spearman.csv",
             [["requisito", "moscow", "rango_moscow", "rango_votacion", "d", "d_cuadrado"]]
             + [[i, f[1], a, b, a - b, (a - b) ** 2] for i, f, a, b in zip(ids, m[1:], rm, rv)]
             + [["suma_d_cuadrado", "", "", "", "", sum((a - b) ** 2 for a, b in zip(rm, rv))],
                ["rho_spearman", "", "", "", "", round(rho, 3)]])
    print(f"Spearman MoSCoW-votacion: {rho:.3f}")


if __name__ == "__main__":
    main()
