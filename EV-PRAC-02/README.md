# EV-PRAC-02 — Evaluación parcial de las unidades I y II

## Datos de la actividad

- **Asignatura:** Ingeniería de Requerimientos (ISR-401).
- **Nivel:** Cuarto semestre.
- **Paralelo:** A.
- **Semana:** 7.
- **Tipo:** Evaluación sumativa individual.
- **Modalidad:** Presencial.
- **Fecha de evaluación:** Miércoles, 9 de diciembre de 2026.
- **Ponderación:** 1,50 puntos.

## Descripción

Evaluación parcial correspondiente a las unidades I y II de Ingeniería de Requerimientos. Comprende una evaluación teórica mediante el SGA y una evaluación práctica escrita realizada presencialmente.

## Actividades evaluadas

### T1. Clasificación de requisitos

Clasificar los enunciados según su naturaleza:

- Requisito funcional.
- Requisito no funcional.
- Restricción.
- Requisito de dominio.
- Requisito de proceso.
- No requisito.

En los requisitos no funcionales se debe identificar la característica o subcaracterística correspondiente de ISO/IEC 25010.

### T2. Priorización MoSCoW

Clasificar los requisitos utilizando las categorías:

- **Must:** imprescindible.
- **Should:** importante.
- **Could:** deseable.
- **Won't:** no se implementará en esta versión.

Se debe justificar la prioridad asignada a cada requisito. La categoría Must no debe superar el 60 % de los requisitos.

### T3. Votación ponderada

Aplicar el método de votación ponderada utilizando los pesos establecidos para los interesados. Se deben presentar las operaciones y los resultados obtenidos para cada requisito.

### T4. Conflictos y negociación

Identificar al menos dos conflictos entre los interesados, explicar sus causas y proponer soluciones mediante negociación, buscando acuerdos que beneficien a las partes involucradas.

## Rúbrica de evaluación

| Criterio | Ponderación |
|---|---:|
| D1 | 10 % |
| D2 | 30 % |
| D3 | 30 % |
| D4 | 20 % |
| D5 | 10 % |
| **Total** | **100 %** |

> La información disponible de la actividad indica los porcentajes de D1 a D5, pero no detalla sus nombres ni descriptores. Por ello, no se agregan criterios que no estén especificados.

## Condiciones de entrega

- La evaluación es individual.
- Se deben conservar las hojas originales de la evaluación.
- Se deben incluir fotografías de las hojas desarrolladas en la carpeta `evidencias/`.
- La resolución debe transcribirse fielmente en `main.tex`.
- El documento debe compilarse para generar `main.pdf`.
- El repositorio debe incluir instrucciones para reproducir la compilación.
- La entrega debe estar disponible en GitHub antes de la fecha y hora límite establecidas en el SGA.
- El trabajo debe respetar la integridad académica.

## Estructura de esta carpeta

```text
EV-PRAC-02/
├── evidencias/
│   ├── hoja-01.jpeg
│   ├── hoja-02.jpeg
│   ├── hoja-03.jpeg
│   └── hoja-04.jpeg
├── logo_uteq.png
├── main.tex
├── main.pdf
└── README.md
```

## Compilación del documento

El archivo fuente `main.tex` y el PDF compilado `main.pdf` se encuentran dentro de esta misma carpeta `EV-PRAC-02/`. Por tanto, no es necesario buscar el PDF en la raíz del repositorio.

Con TeXstudio y MiKTeX:

1. Abrir `EV-PRAC-02/main.tex` en TeXstudio.
2. Comprobar en **Opciones → Configurar TeXstudio → Producción** que el compilador por defecto sea `PdfLaTeX`.
3. Pulsar **Compilar y ver** (F5) dos veces para que se actualicen el número total de páginas y las referencias internas.

El logo `logo_uteq.png` debe quedar en la misma carpeta que `main.tex`.

Alternativa desde PowerShell, en esta carpeta:

```powershell
pdflatex main.tex
pdflatex main.tex
```

## Repositorio

- **GitHub:** https://github.com/jsaltost-dev/ISR401-Saltos-Joseph
- **Ubicación de la actividad:** `EV-PRAC-02/`
