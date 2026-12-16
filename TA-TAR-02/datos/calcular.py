#!/usr/bin/env python3
"""Kano, votación ponderada y Spearman (TA-TAR-02). Solo biblioteca estándar."""
import csv
from collections import Counter
from pathlib import Path

D = Path(__file__).resolve().parent
G = D.parent / "generado"
# Tabla de evaluación Kano: fila = funcional (1-5), columna = disfuncional (1-5)
TABLA = {1: "QAAAO", 2: "RIIIM", 3: "RIIIM", 4: "RIIIM", 5: "RRRRQ"}
MOSCOW = {"M": 4, "S": 3, "C": 2, "W": 1}


def leer(n):
    with open(D / n, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def respuestas():
    """Lee los CSV en formato de encuesta (una fila por participante)."""
    n = {"Me gusta": "1", "Lo espero": "2", "Me da igual": "3", "Lo tolero": "4", "No me gusta": "5"}

    def filas(a):
        with open(D / a, encoding="utf-8-sig", newline="") as f:
            return list(csv.reader(f))

    k, v = filas("respuestas_Kano.csv"), filas("respuestas_Votacion_Ponderada.csv")
    kano = []
    for i in range(3, len(k[0]), 2):
        rid, nom = k[0][i].split("función. ")[1].split(" ", 1)
        kano += [{"participante": f[0], "requisito": rid, "caracteristica": nom,
                  "funcional": n[f[i]], "disfuncional": n[f[i + 1]]} for f in k[1:]]
    votos = [{"requisito": v[0][i].split(". ")[0], **{f[0]: f[i] for f in v[1:]}}
             for i in range(3, len(v[0]) - 1)]
    return votos, kano


def esc(s):
    for a, b in (("%", r"\%"), ("&", r"\&"), ("_", r"\_")):
        s = s.replace(a, b)
    return s


def rangos(v):
    """Rango 1 = valor más alto; empates con rango promedio."""
    o = sorted(v, reverse=True)
    return [o.index(x) + (o.count(x) + 1) / 2 for x in v]


def spearman(a, b):
    """Pearson sobre rangos promedio (válido con empates)."""
    x, y = rangos(a), rangos(b)
    mx, my = sum(x) / len(x), sum(y) / len(y)
    num = sum((i - mx) * (j - my) for i, j in zip(x, y))
    return num / (sum((i - mx) ** 2 for i in x) * sum((j - my) ** 2 for j in y)) ** 0.5


def num(x, d=1):
    return f"{x:.{d}f}".replace(".", "{,}")


def tabla(nombre, cols, cab, filas, titulo, etiqueta):
    t = [r"\begin{longtable}{" + cols + "}",
         rf"\caption{{{titulo}}}\label{{{etiqueta}}}\\", r"\toprule", cab + r" \\", r"\midrule",
         r"\endfirsthead", r"\toprule", cab + r" \\", r"\midrule", r"\endhead",
         r"\bottomrule", r"\endlastfoot"]
    t += [" & ".join(map(str, f)) + r" \\" for f in filas]
    t.append(r"\end{longtable}")
    (G / nombre).write_text("\n".join(t) + "\n", encoding="utf-8")


def guardar(nombre, cab, filas):
    with open(D / nombre, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f, quoting=csv.QUOTE_ALL)
        w.writerow(cab)
        w.writerows(filas)


def main():
    G.mkdir(exist_ok=True)
    reqs = leer("requisitos.csv")
    votos, kano = respuestas()
    ids = [r["id"] for r in reqs]
    assert len(ids) == 20 and [v["requisito"] for v in votos] == ids
    personas = [k for k in votos[0] if k != "requisito"]
    for p in personas:
        assert sum(int(v[p]) for v in votos) == 100, f"{p} no suma 100"
    puntos = [sum(int(v[p]) for p in personas) for v in votos]
    total = sum(int(r["esfuerzo"]) for r in reqs)

    tabla("requisitos.tex", r"@{}l p{0.56\textwidth} p{0.30\textwidth}@{}",
          "ID & Requisito & Verificación",
          [[r["id"], esc(r["texto"]), esc(r["verificacion"])] for r in reqs],
          "Requisitos funcionales (RF) y de calidad (RC)", "tab:req")
    tabla("moscow.tex", r"@{}l c c p{0.70\textwidth}@{}", "ID & Cat. & PH & Justificación",
          [[r["id"], r["moscow"], r["esfuerzo"], esc(r["justificacion"])] for r in reqs],
          "Categoría MoSCoW y esfuerzo en puntos de historia (PH)", "tab:moscow")
    res = []
    for c in "MSCW":
        e = sum(int(r["esfuerzo"]) for r in reqs if r["moscow"] == c)
        res.append([c, sum(r["moscow"] == c for r in reqs), e, num(100 * e / total) + r"\,\%"])
    res.append([r"\textbf{Total}", 20, total, r"100{,}0\,\%"])
    tabla("esfuerzo.tex", "@{}crrr@{}", "Categoría & Requisitos & PH & Esfuerzo", res,
          "Distribución del esfuerzo", "tab:esf")

    # Kano
    carac = list(dict.fromkeys((k["requisito"], k["caracteristica"]) for k in kano))
    crudas, clas, det = [], [], {}
    for rid, nom in carac:
        rs = [k for k in kano if k["requisito"] == rid]
        crudas.append([rid] + [f'{k["funcional"]}/{k["disfuncional"]} '
                               f'{TABLA[int(k["funcional"])][int(k["disfuncional"]) - 1]}' for k in rs])
        c = Counter(TABLA[int(k["funcional"])][int(k["disfuncional"]) - 1] for k in rs)
        cl = max("MOAIRQ", key=lambda x: (c[x], -"MOAIRQ".index(x)))
        base = sum(c[x] for x in "MOAI")
        mas, menos = (c["A"] + c["O"]) / base, (c["O"] + c["M"]) / base
        det[rid] = (nom, cl, mas, menos)
        clas.append([rid, nom] + [c[x] for x in "MOAI"] + [cl, num(mas, 2), num(-menos, 2)])
    tabla("kano_crudo.tex", "@{}l" + "c" * 6 + "@{}", "ID & P1 & P2 & P3 & P4 & P5 & P6", crudas,
          "Respuestas Kano (funcional/disfuncional y evaluación)", "tab:crudo")
    tabla("kano.tex", r"@{}l p{0.31\textwidth} ccccc rr@{}",
          "ID & Característica & M & O & A & I & Clase & CS+ & CS$-$", clas,
          "Clasificación Kano por característica", "tab:kano")
    guardar("calculo_Kano.csv", ["Requisito", "Característica", "Básica (M)", "Desempeño (O)", "Atractiva (A)",
                                 "Indiferente (I)", "Clase final", "CS+", "CS-"],
            [[str(x).replace("{,}", ",") for x in f] for f in clas])

    # Votación
    rv = rangos(puntos)
    filas = [[v["requisito"]] + [v[p] for p in personas] + [pt, num(r)]
             for v, pt, r in zip(votos, puntos, rv)]
    filas.sort(key=lambda f: -f[-2])
    tabla("votos.tex", "@{}l" + "r" * 7 + "@{}",
          "ID & " + " & ".join(personas) + " & Total & Rango", filas,
          "Votación ponderada ordenada por puntaje", "tab:votos")
    (G / "grafico.tex").write_text(
        "\\def\\idsvoto{" + ",".join(f[0] for f in filas) + "}\n"
        "\\def\\coordvoto{" + " ".join(f"({f[0]},{f[-2]})" for f in filas) + "}\n", encoding="utf-8")

    # Spearman MoSCoW vs votos
    om = [MOSCOW[r["moscow"]] for r in reqs]
    rm = rangos(om)
    sp = [[i, r["moscow"], num(a), num(b), num(a - b), num((a - b) ** 2, 2)]
          for i, r, a, b in zip(ids, reqs, rm, rv)]
    tabla("spearman.tex", "@{}lcrrrr@{}",
          "ID & MoSCoW & $R_M$ & $R_V$ & $d=R_M-R_V$ & $d^2$", sp,
          "Rangos de MoSCoW y de la votación", "tab:sp")
    rho = spearman(om, puntos)
    d2 = sum((a - b) ** 2 for a, b in zip(rm, rv))
    simple = 1 - 6 * d2 / (20 * 399)

    # Tres órdenes sobre las 8 características
    sub = [c[0] for c in carac]
    m8 = [om[ids.index(i)] for i in sub]
    v8 = [puntos[ids.index(i)] for i in sub]
    peso = {"M": 4, "O": 3, "A": 2, "I": 1}
    k8 = [peso[det[i][1]] * 100 + det[i][3] * 10 + det[i][2] for i in sub]
    tres = [[i, det[i][0], ids and reqs[ids.index(i)]["moscow"], num(a), det[i][1], num(b), v, num(c)]
            for i, a, b, v, c in zip(sub, rangos(m8), rangos(k8), v8, rangos(v8))]
    tres.sort(key=lambda f: float(f[-1].replace("{,}", ".")))
    tabla("tres.tex", r"@{}l p{0.32\textwidth} cr cr rr@{}",
          r"ID & Característica & MoS. & $R$ & Kano & $R$ & Votos & $R$", tres,
          "Tres órdenes sobre las ocho características", "tab:tres")
    r_mk, r_mv, r_kv = spearman(m8, k8), spearman(m8, v8), spearman(k8, v8)

    v1 = sum(int(r["esfuerzo"]) for r in reqs if r["v1"] == "S")
    must = 100 * sum(int(r["esfuerzo"]) for r in reqs if r["moscow"] == "M") / total
    macros = {"rhovalor": num(rho, 3), "sumad": num(d2, 2), "rhosimple": num(simple, 3),
              "rhomk": num(r_mk, 3), "rhomv": num(r_mv, 3), "rhokv": num(r_kv, 3),
              "mustpct": num(must), "vuno": str(v1), "vunopct": num(100 * v1 / total),
              "total": str(total)}
    (G / "macros.tex").write_text(
        "".join(f"\\newcommand{{\\{k}}}{{{v}}}\n" for k, v in macros.items()), encoding="utf-8")
    guardar("calculo_Votacion_Spearman.csv", ["Requisito", "MoSCoW", "Puntos totales", "Rango MoSCoW",
                                              "Rango votación", "d", "d al cuadrado"],
            [[i, r["moscow"], p, a, b, a - b, (a - b) ** 2] for i, r, p, a, b in zip(ids, reqs, puntos, rm, rv)])
    guardar("calculo_Correlaciones.csv", ["Comparación", "Spearman rho"],
            [["MoSCoW-votos (20)", round(rho, 3)], ["MoSCoW-Kano (8)", round(r_mk, 3)],
             ["MoSCoW-votos (8)", round(r_mv, 3)], ["Kano-votos (8)", round(r_kv, 3)]])
    for k, v in macros.items():
        print(k, v.replace("{,}", "."))
    for f in filas:
        print(f[0], f[-2], end="; ")
    print()
    for f in tres:
        print(f)


if __name__ == "__main__":
    main()
