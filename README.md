# ISR-401: Repositorio personal

Repositorio personal de **Saltos Tello Joseph Orlando** para la asignatura Ingeniería de Requerimientos (ISR-401), cuarto semestre de Software, paralelo A, Universidad Técnica Estatal de Quevedo (UTEQ).

## Contenido

| **Carpeta** | **Actividad** | **Descripción** |
| --- | --- | --- |
| [`TA-TAR-02`](https://github.com/jsaltost-dev/ISR401-Saltos-Joseph/tree/main/TA-TAR-02) | TA-TAR-02: Priorización de requisitos | MoSCoW, Kano y votación ponderada para una peluquería y barbería, con correlación de Spearman |
| [`EV-PRAC-02`](https://github.com/jsaltost-dev/ISR401-Saltos-Joseph/tree/main/EV-PRAC-02) | EV-PRAC-02: Evaluación parcial U I y II (caso «El Progreso») | Transcripción fiel de la prueba escrita a mano: T1 clasificación, T2 MoSCoW, T3 votación ponderada y T4 conflictos y negociación |
| [`GA-EXP-02`](https://github.com/jsaltost-dev/ISR401-Saltos-Joseph/tree/main/GA-EXP-02) | GA-SUM-02 (EXP-1): Evaluación de pares de exposición | Informes de evaluación del equipo CES a los equipos AALM, BCCH y FNR |
| [`EV-PRAC-01`](https://github.com/jsaltost-dev/ISR401-Saltos-Joseph/tree/main/EV-PRAC-01) | EV-PRAC-01: Transcripción fiel (caso FRÍOVAC) | Guía-rúbrica con la transcripción fiel de la prueba escrita a mano (T1 y T2) y anexo de fotografías |
| [`TA-IND-01`](https://github.com/jsaltost-dev/ISR401-Saltos-Joseph/tree/main/TA-IND-01) | TA-IND-01 | Actividad individual sobre tipos de requisitos: aplicación móvil Eneba para Android |
| [`FORM-TL-01`](https://github.com/jsaltost-dev/ISR401-Saltos-Joseph/tree/main/FORM-TL-01) | FORM-TL-01 | Taller de clasificación y análisis de requisitos: plataforma de gestión de citas médicas |
| [`formativas/GA-SIM-01`](https://github.com/jsaltost-dev/ISR401-Saltos-Joseph/tree/main/formativas/GA-SIM-01) | GA-SIM-01 | Ejercicio de priorización y negociación entre roles (caso de inscripciones universitarias) |

## TA-TAR-02: Priorización de requisitos (peluquería y barbería)

Trabajo individual sumativo de la semana 6 (unidad 2). Prioriza 20 requisitos (12 funcionales y 8 de calidad) de un sistema de turnos, servicios y caja mediante MoSCoW, Kano y votación ponderada, compara los tres órdenes, calcula la correlación de Spearman entre MoSCoW y la votación ($\rho = 0,384$) y propone la primera versión. El documento es `TA-TAR-02/main.tex` y el PDF compilado es `TA-TAR-02/main.pdf`.

**Origen de los datos:** las respuestas Kano y las votaciones fueron recopiladas de forma anónima a partir de seis perfiles representativos del negocio (propietario, barbero, estilista, cajera-recepcionista, cliente frecuente y cliente ocasional). Ver `TA-TAR-02/evidencias/MANIFIESTO.md`.

| **Carpeta o archivo** | **Contenido** |
| --- | --- |
| `datos/respuestas_*.csv` | Respuestas Kano y reparto de los 100 puntos |
| `datos/resultados_*.csv` | Resultados de Kano, MoSCoW, votación y Spearman |
| `datos/calcular.py` | Genera los resultados a partir de las respuestas y de la clasificación MoSCoW (`python3 datos/calcular.py`) |
| `evidencias/` | Manifiesto e instrumentos en blanco |
| `referencias.bib` | Bibliografía (estilo `IEEEtran`) |

## EV-PRAC-02: Evaluación parcial (caso «El Progreso»)

`EV-PRAC-02/main.tex` es la transcripción de la evaluación parcial de las unidades I y II, escrita a mano el 9 de diciembre de 2026, sobre el caso de recolección de leche de la Asociación de Ganaderos «El Progreso» (Quevedo). Las fotografías de las hojas están en `EV-PRAC-02/evidencias/` (`hoja-01.jpeg` a `hoja-04.jpeg`) y el PDF compilado es `EV-PRAC-02/main.pdf`. El detalle de la actividad, la rúbrica y la compilación están en [`EV-PRAC-02/README.md`](https://github.com/jsaltost-dev/ISR401-Saltos-Joseph/blob/main/EV-PRAC-02/README.md).

## GA-EXP-02: Evaluación de pares de exposición

Informes individuales de evaluación de las exposiciones de GA-SUM-02 (EXP-1, S5), realizadas el 1 de diciembre de 2026. Hay un informe por cada equipo observado, cada uno en su propia carpeta con su `main.tex` y su `main.pdf`:

| **Equipo** | **Tema de la exposición** |
| --- | --- |
| `AALM` | Herramienta TraceCloud para la gestión de requisitos |
| `BCCH` | IA generativa como apoyo a la elicitación |
| `FNR` | Técnicas de elicitación y herramientas automatizadas: demostración con StrictDoc sobre el PFC Pauly Creative's Craft |

Los tres informes usan el logo compartido `GA-EXP-02/imagenes/uteq.png` (ruta `../imagenes/uteq.png`), por lo que cada informe se compila desde su propia carpeta.

## EV-PRAC-01: Transcripción fiel (caso FRÍOVAC)

`EV-PRAC-01/main.tex` es la guía-rúbrica del docente con la transcripción fiel de la prueba escrita a mano el 18 de noviembre de 2026, debajo de cada tarea respondida (T1 y T2). Las fotografías de las hojas están en `EV-PRAC-01/evidencias/` (`hoja-1.jpg` a `hoja-4.jpg`) y se incluyen en el anexo del PDF.

## TA-IND-01 y FORM-TL-01

* **TA-IND-01** (entrega 11/11/2026): requisitos de la aplicación Eneba v1.90.40 para Android, con capturas de pantalla en `TA-IND-01/Evidencias/` y bibliografía en `referencias.bib` (estilo `IEEEtran`, se procesa con BibTeX).
* **FORM-TL-01** (entrega 07/11/2026): clasificación de enunciados de una plataforma de citas médicas, con las figuras `1.png`, `2.png` y `3.png` en la misma carpeta. El PDF compilado se llama `FORM_TL_01.pdf`.

## Estructura

```
ISR401-Saltos-Joseph/
├── README.md
├── TA-TAR-02/
│   ├── README.md          instrucciones de compilación
│   ├── main.tex           archivo principal
│   ├── main.pdf           PDF compilado
│   ├── referencias.bib    bibliografía (IEEEtran)
│   ├── datos/             respuestas, resultados y calcular.py
│   └── evidencias/        MANIFIESTO.md y encuestas en blanco
├── EV-PRAC-02/
│   ├── README.md          detalle de la evaluación parcial
│   ├── main.tex           transcripción fiel
│   ├── main.pdf           PDF compilado
│   ├── logo_uteq.png      logo de la portada
│   └── evidencias/        hoja-01.jpeg, hoja-02.jpeg, hoja-03.jpeg, hoja-04.jpeg
├── GA-EXP-02/
│   ├── imagenes/          uteq.png (logo compartido)
│   ├── AALM/              main.tex, main.pdf
│   ├── BCCH/              main.tex, main.pdf
│   └── FNR/               main.tex, main.pdf
├── EV-PRAC-01/
│   ├── main.tex           archivo principal
│   ├── main.pdf           PDF compilado
│   ├── referencias.bib    referencias
│   └── evidencias/        hoja-1.jpg, hoja-2.jpg, hoja-3.jpg, hoja-4.jpg
├── TA-IND-01/
│   ├── main.tex
│   ├── main.pdf
│   ├── referencias.bib    bibliografía (IEEEtran)
│   └── Evidencias/        capturas de pantalla de Eneba
├── FORM-TL-01/
│   ├── main.tex
│   ├── FORM_TL_01.pdf
│   ├── referencias.bib
│   └── 1.png, 2.png, 3.png
└── formativas/
    └── GA-SIM-01/
        ├── main.tex
        ├── main.pdf
        └── imagenes/      uteq.png
```

## Cómo compilar con TeXstudio y MiKTeX

Configuración usada:

| **Herramienta** | **Valor** |
| --- | --- |
| Editor | TeXstudio |
| Distribución LaTeX | MiKTeX (actualizada) |
| Compilador | PdfLaTeX |
| Bibliografía | BibTeX (TA-IND-01 y TA-TAR-02) |
| Archivo principal | `main.tex` de cada carpeta |

Todos los paquetes usados (inputenc, fontenc, babel, helvet, geometry, graphicx, array, tabularx, longtable, booktabs, colortbl, xcolor, enumitem, fancyhdr, lastpage, titlesec, tcolorbox, caption, float, amsmath, setspace, pdflscape, needspace, url, xurl, hyperref) vienen en MiKTeX. Si falta alguno, MiKTeX ofrece instalarlo la primera vez que se compila: aceptar la ventana de instalación.

### Pasos

1. Clonar el repositorio o descargarlo con **Code → Download ZIP** y descomprimirlo.
2. Abrir TeXstudio y, en **Opciones → Configurar TeXstudio → Producción**, comprobar que:
   * **Compilador por defecto** sea `PdfLaTeX`.
   * **Bibliografía por defecto** sea `BibTeX`.
3. Abrir con **Archivo → Abrir** el `main.tex` de la carpeta que se quiere compilar (por ejemplo `EV-PRAC-02/main.tex`). No mover el archivo: las imágenes se buscan con rutas relativas a su carpeta.
4. Pulsar **Compilar y ver** (F5).
5. En **TA-IND-01** y **TA-TAR-02**, que tienen bibliografía: pulsar **Herramientas → Bibliografía** (F8) y luego **Compilar y ver** (F5) dos veces.
6. En los demás documentos basta con pulsar F5 dos veces para que se actualicen el total de páginas y las referencias internas.

El PDF se genera en la misma carpeta que el `main.tex`.

### Si algo falla

* **`File '...png' not found` o `...jpg' not found`:** comprobar que las carpetas `evidencias`, `Evidencias` o `imagenes` estén en el mismo lugar que en la estructura de arriba. Los nombres distinguen mayúsculas y extensión (`.jpg` y `.jpeg` no son lo mismo).
* **En GA-EXP-02 no aparece el logo:** la carpeta `imagenes` debe estar dentro de `GA-EXP-02/`, al mismo nivel que `AALM`, `BCCH` y `FNR`.
* **`Package babel Error: Unknown option 'spanish'`:** falta el idioma español en MiKTeX. Abrir **MiKTeX Console → Packages**, instalar `babel-spanish` y compilar de nuevo.
* **Las citas salen como \[?\] en TA-IND-01 o TA-TAR-02:** ejecutar F8 (BibTeX) y luego F5 dos veces. Si sigue igual, borrar los archivos auxiliares con **Herramientas → Limpiar archivos auxiliares** y repetir.
* **Error con XeLaTeX o LuaLaTeX:** cambiar el compilador a `PdfLaTeX` en **Opciones → Configurar TeXstudio → Producción**.
* **MiKTeX no instala paquetes:** abrir **MiKTeX Console**, pulsar **Check for updates**, actualizar y activar **Always install missing packages on-the-fly** en **Settings**.

## Compilar desde la terminal (alternativa)

Con MiKTeX instalado, desde PowerShell en la carpeta del repositorio:

```powershell
cd EV-PRAC-02
pdflatex main
pdflatex main
```

Para TA-IND-01, que usa bibliografía:

```powershell
cd TA-IND-01
pdflatex main
bibtex main
pdflatex main
pdflatex main
```

Para TA-TAR-02, que también usa bibliografía:

```powershell
cd TA-TAR-02
pdflatex main
bibtex main
pdflatex main
pdflatex main
```

Para un informe de GA-EXP-02 (desde su propia carpeta):

```powershell
cd GA-EXP-02\FNR
pdflatex main
pdflatex main
```