# Hiraoka – Solución de Business Intelligence y Análisis de Datos

![Power BI](https://img.shields.io/badge/Power%20BI-F2C811?style=for-the-badge&logo=powerbi&logoColor=black)
![Power Query](https://img.shields.io/badge/Power%20Query-217346?style=for-the-badge)
![DAX](https://img.shields.io/badge/DAX-5C2D91?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white)

## Descripción General

Proyecto académico de Inteligencia de Negocios orientado al análisis del desempeño comercial, financiero y operativo de una empresa del sector retail de tecnología y electrodomésticos. La solución integra datos sintéticos, modelamiento dimensional, indicadores estratégicos y reportes interactivos en Power BI para respaldar decisiones de negocio.

> Caso de estudio independiente desarrollado con fines académicos. Los datos y resultados son simulados; no provienen de los sistemas de Importaciones Hiraoka S.A.C. ni representan su desempeño real. El proyecto no implica una relación laboral, comercial ni institucional con la empresa.

**Alcance:** 133,208 registros de origen · 40 KPI estratégicos · 7 páginas de Power BI · 36 meses simulados (2024–2026).

[Dashboards](#dashboards-de-power-bi) · [Hallazgos](#principales-hallazgos-del-escenario-simulado) · [Modelo dimensional](#estructura-del-modelo-dimensional) · [Ejecución local](#instalación-y-ejecución-local)

---

## Dashboards de Power BI

El PBIX (`dashboard/ProyectoFinal_Hiraoka.pbix`) contiene siete páginas con 106 objetos visuales en total, incluyendo gráficos, tarjetas, segmentadores, matrices, textos y formas. La navegación permite pasar del seguimiento general a análisis específicos por proceso:

### 1. Resumen Ejecutivo BSC

![Resumen ejecutivo BSC](screenshots/01-resumen-ejecutivo-bsc.png)

*10 objetos visuales.*

Consolida el número de KPI asignados, cumplidos, incumplidos y evaluables, junto con la evolución del cumplimiento estratégico y la matriz de desempeño.

**Cumplimiento consolidado (2026)**: **61.54 %** (24 cumplidos, 15 no cumplidos y 1 no evaluable —`K13`— sobre 40 KPI asignados), con avance progresivo desde **38.89 %** en 2024 y **48.72 %** en 2025.

<details>
<summary><strong>Ver indicadores y análisis detallado</strong></summary>

- **Desempeño por proceso (2026)**: **Marketing y publicidad** (75.00 %, 6/8) y **Tecnología y sistemas de información** (75.00 %, 6/8) lideran el cumplimiento; **Fijación de precios y rentabilidad** alcanza **57.14 %** (4/7 evaluables), mientras que **Importación y abastecimiento** (50.00 %, 4/8) y **Control de inventarios y almacenes** (50.00 %, 4/8) concentran las mayores brechas.
- **Lectura analítica**: Aunque la tendencia global es positiva, la mejora está impulsada principalmente por los procesos de soporte (TI y Marketing) y por la capacitación interna (perspectiva de Aprendizaje y crecimiento en 70 %), mientras que la perspectiva Financiera registra el menor cumplimiento (50 %, 5/10), evidenciando que los avances operativos aún no se traducen en control de costos ni rotación eficiente de capital.

</details>

---

### 2. Importación y Abastecimiento

![Importación y abastecimiento](screenshots/02-importacion-y-abastecimiento.png)

*17 objetos visuales.*

Analiza los costos adicionales de importación (fletes, aranceles y seguros), tiempos de tránsito, estacionalidad de costos, cumplimiento de proveedores y disponibilidad de stock.

**Cumplimiento del proceso (2026)**: **50.00 %** (4 de 8 KPI cumplidos).

<details>
<summary><strong>Ver indicadores y análisis detallado</strong></summary>

- **Cumplen**: Tiempo promedio de importación (`K04`: **19.16 días** vs. ≤ 30 días), desviación de costos estimados vs. reales (`K06`: **0.45 %** vs. ≤ 5 %), capacitación en compras (`K07`: **95.83 %** vs. ≥ 80 %) y nivel de stock por producto (`K03`: **245.38 %** vs. ≥ 95 %).
- **No cumplen**: Costo promedio adicional de importación (`K01`: **S/ 77.64** vs. S/ 67.65), variación de costos por temporada (`K02`: **30.60 %** vs. ≤ 8 %), cumplimiento de proveedores (`K05`: **82.55 %** vs. ≥ 90 %) y rotación de personal en compras (`K08`: **37.50 %** vs. ≤ 10 %).
- **Lectura analítica**: Aunque `K03` aparece en estado **Cumple** con **245.38 %**, superar más del doble del stock planificado no refleja eficiencia sino un indicio de **sobrestock y capital inmovilizado**, coherente con las brechas del proceso de inventarios. En estructura de costos adicionales, los **fletes** concentran el **54.92 %** (S/ 849.10 mil), seguidos por aranceles (**35.07 %**) y seguros (**10.01 %**). En desempeño de proveedores existe alta dispersión: **Electrolux** alcanza **94.74 %**, mientras que **HP Inc.** (63.64 %), **LG Electronics** (72.22 %) y **Sony Corporation** (72.73 %) operan muy por debajo del umbral del 90 %, agravado por una rotación de personal en compras del **37.50 %**.

</details>

---

### 3. Fijación de Precios y Rentabilidad

![Fijación de precios y rentabilidad](screenshots/03-fijacion-de-precios-y-rentabilidad.png)

*18 objetos visuales.*

Compara el desempeño comercial de Miray frente a marcas importadas y evalúa márgenes por tienda, participación en ventas, satisfacción y rentabilidad promocional.

**Cumplimiento del proceso (2026)**: **57.14 %** (4 de 7 KPI evaluables cumplidos; `K13 - Productos con margen actualizado` figura como **No evaluable** por ausencia de historial de actualización de costos/márgenes). *(En la captura adjunta el filtro `Año` se muestra en `Todas`, presentando el acumulado 2024–2026: rentabilidad Miray 23.98 %, importadas 21.50 %, margen por tienda 17.05 % y participación Miray 21.84 %).*

<details>
<summary><strong>Ver indicadores y análisis detallado</strong></summary>

- **Cumplen (2026)**: Rentabilidad real por marca (`K09`: Miray **25.22 %** vs. ≥ 25 %; importadas **22.94 %** vs. ≥ 20 %), margen consolidado por tienda (`K10`: **18.44 %** vs. ≥ 15 %), promociones rentables (`K14`: **94.31 %** en 2026; **91.33 %** acumulado vs. ≥ 70 %) y rotación de personal comercial (`K16`: **7.41 %** vs. ≤ 10 %).
- **No cumplen (2026)**: Satisfacción de clientes de Miray (`K11`: **4.19** vs. ≥ 4.50), participación de Miray en ventas (`K12`: **22.01 %** vs. ≥ 30 %) y capacitación comercial (`K15`: **60.49 %** vs. ≥ 80 %).
- **Lectura analítica**: Se identifica una oportunidad comercial desatendida: Miray supera consistentemente en rentabilidad a las marcas importadas en los tres años (22.77 % → 23.81 % → 25.22 % frente a 19.97 % → 21.48 % → 22.94 %), pero su participación en ventas permanece estancada alrededor del **22 %**, casi 8 puntos porcentuales por debajo de la meta. Asimismo, el margen por tienda es muy homogéneo entre locales y canal online (16.91 %–17.35 % acumulado, todos por encima del 15 %), lo que indica que el apalancamiento del margen total depende de mejorar el mix comercial hacia marca propia y cerrar la brecha de satisfacción (`K11`) y capacitación comercial (`K15`).

</details>

---

### 4. Control de Inventarios y Almacenes

![Control de inventarios y almacenes](screenshots/04-control-de-inventarios-y-almacenes.png)

*18 objetos visuales.*

Examina la brecha entre stock disponible y planificado, productos de lento movimiento por subcategoría, rotación ajustada, exactitud de inventario, costos de almacenaje y tiempos de entrega por canal.

**Cumplimiento del proceso (2026)**: **50.00 %** (4 de 8 KPI cumplidos).

<details>
<summary><strong>Ver indicadores y análisis detallado</strong></summary>

- **Cumplen**: Nivel de stock de productos Top (`K19`: **250.93 %** vs. ≥ 95 %), tiempo promedio de entrega (`K20`: **18.29 h** vs. ≤ 24 h), capacitación en logística (`K23`: **97.06 %** vs. ≥ 80 %) y rotación de personal logístico (`K24`: **0.00 %** vs. ≤ 10 %).
- **No cumplen**: Costo de almacenaje por producto (`K17`: **S/ 9.71** vs. S/ 8.77), productos de lento movimiento (`K18`: **38.00 %** vs. ≤ 15 %), rotación ajustada de inventario (`K21`: **0.89 veces/año** vs. ≥ 5 veces/año) y exactitud de inventario (`K22`: **96.33 %** vs. ≥ 98 %).
- **Lectura analítica**: Constituye el cuello de botella estructural más crítico del escenario simulado. Aunque `K19` marca **Cumple** con **250.93 %**, la serie mensual muestra que el stock disponible (~14,000–16,000 unidades) casi triplica de forma sostenida al stock planificado (~5,000 unidades), alcanzando un pico de **10,804 unidades excedentes** en septiembre y **8,579** al cierre de 2026. Este sobrestock inmoviliza capital de trabajo, presiona el costo de almacenaje (`K17`), deteriora la rotación de forma continua (**0.97 → 0.94 → 0.89**) y concentra el lento movimiento en **Impresoras** (66.67 %), **Wearables** (66.67 %), **Accesorios** (61.54 %), **Tablets** (50.00 %) y **Laptops** (48.28 %). Adicionalmente, el promedio global de entrega (`K20`: 18.29 h) oculta una brecha operativa por canal: **Tienda física** entrega en **15.03 h**, mientras que **E-commerce** llega a **23.85 h**, al límite de la meta de 24 horas.

</details>

---

### 5. Marketing y Publicidad

![Marketing y publicidad](screenshots/05-marketing-y-publicidad.png)

*18 objetos visuales.*

Evalúa inversión, ventas atribuidas, tasa de conversión, alcance de campañas y posicionamiento de la marca propia Miray.

**Cumplimiento del proceso (2026)**: **75.00 %** (6 de 8 KPI cumplidos).

<details>
<summary><strong>Ver indicadores y análisis detallado</strong></summary>

- **Cumplen**: ROI de campañas (`K25`: **1,994.06 %** vs. ≥ 150 %), eficiencia del gasto publicitario (`K26`: **0.28 %** vs. ≤ 10 %), tasa de conversión digital (`K29`: **3.07 %** vs. ≥ 3.00 %), alcance de campañas (`K30`: **58.63 %** vs. ≥ 50 %), capacitación en marketing (`K31`: **100.00 %** vs. ≥ 80 %) y rotación de personal (`K32`: **0.00 %** vs. ≤ 10 %).
- **No cumplen**: Notoriedad espontánea de Miray (`K27`: **18.24 %** vs. ≥ 20 %) y participación de Miray en ventas (`K28`: **22.01 %** vs. ≥ 30 %).
- **Lectura analítica**: El cumplimiento del 75 % requiere dos matices clave de interpretación. Primero, el ROI de campañas (`K25`: **1,994.06 %**) está definido sobre ingresos atribuidos y no sobre utilidad neta, por lo que representa un retorno basado en ingresos, no un ROI financiero sobre utilidad neta. Tampoco equivale al ROAS estricto: si se usa (ventas atribuidas − inversión) / inversión, el ROAS se obtiene como ventas atribuidas / inversión. Segundo, la tasa de conversión agregada (**3.07 %**) apenas supera el umbral del 3 % y esconde una dispersión marcada entre campañas estacionales de alto rendimiento (`Campaña Escolar`: **5.35 %**, `Cyber y Black Friday`: **4.88 %**) frente a promociones mensuales regulares (**0.81 %–1.60 %**). Al mismo tiempo, la notoriedad de Miray retrocedió de **21 %** (2025) a **18 %** (2026), lo que indica que las campañas generan ventas generales pero no están consolidando el posicionamiento de marca propia.

</details>

---

### 6. Tecnología y Sistemas de Información

![Tecnología y sistemas de información](screenshots/06-tecnologia-y-sistemas-de-informacion.png)

*17 objetos visuales.*

Monitorea disponibilidad de sistemas críticos, incidentes, tiempos de resolución (MTTR), integración tecnológica, calidad de datos, costos por usuario y retorno estimado de herramientas BI.

**Cumplimiento del proceso (2026)**: **75.00 %** (6 de 8 KPI cumplidos).

<details>
<summary><strong>Ver indicadores y análisis detallado</strong></summary>

- **Cumplen**: ROI de herramientas BI (`K34`: **52.21 %** vs. ≥ 50 %), disponibilidad de sistemas críticos (`K35`: **99.60 %** vs. ≥ 99.50 %), tiempo promedio de resolución MTTR (`K36`: **1.68 h** vs. ≤ 2.00 h), integración de sistemas (`K37`: **100.00 %** vs. ≥ 90 %), calidad de datos (`K38`: **97.67 %** vs. ≥ 95 %) y capacitación en TI (`K39`: **97.62 %** vs. ≥ 80 %).
- **No cumplen**: Costo TI por usuario (`K33`: **S/ 112.17** vs. S/ 109.71) y rotación de personal en TI (`K40`: **14.29 %** vs. ≤ 10 %).
- **Lectura analítica**: TI opera como habilitador confiable de la solución analítica, alcanzando **100 %** de integración desde 2025 y una mejora sostenida en calidad de datos (95.64 % → 96.68 % → 97.67 %). Sin embargo, el desglose por sistema revela riesgos puntuales que el promedio oculta: **CRM Clientes** es el único sistema por debajo del SLA del 99.50 % (**99.35 %**) y registra uno de los mayores tiempos de resolución (**1.87 h**), junto con **BI Power BI** (**2.00 h**, en el límite exacto de la meta). Además, la rotación de personal en TI (**14.29 %**) y el ligero sobrecosto por usuario (`K33`, brecha de S/ 2.45) son factores a controlar para sostener la continuidad operativa.

</details>

---

### 7. Análisis Exploratorio

*8 objetos visuales.*

- Explora patrones y asociaciones entre indicadores comerciales y operativos.
- Complementa la lectura descriptiva y la formulación de hipótesis del informe.
- En el PBIX original esta página figura como `Página 1`; se recomienda renombrarla antes de publicar.

---

## Principales Hallazgos del Escenario Simulado

Resultados reportados en el informe académico para 2026; no constituyen resultados empresariales reales ni una nueva validación de DAX.

| Indicador | Resultado | Meta o referencia |
| --- | ---: | --- |
| Cumplimiento estratégico | 61.54 % | 24 de 39 KPI evaluables (40 asignados) |
| Rentabilidad estimada de Miray | 25.22 % | ≥ 25 % |
| Participación de Miray en ventas | 22.01 % | ≥ 30 % |
| Productos de lento movimiento | 38 % | ≤ 15 % |
| Rotación ajustada de inventarios | 0.89 veces/año | ≥ 5 veces/año |
| Disponibilidad de sistemas críticos | 99.60 % | ≥ 99.50 % |
| Calidad de datos | 97.67 % | ≥ 95 % |

Los hallazgos sustentan propuestas de optimización de costos de importación, reposición de inventario, posicionamiento comercial y mantenimiento de controles tecnológicos. El cumplimiento estratégico reportado pasó de 38.89 % en 2024 a 61.54 % en 2026 dentro de la simulación.

### Análisis estadístico

El informe documenta un análisis de correlación de Pearson entre exceso de inventario y productos de lento movimiento, usando 36 observaciones mensuales. Reporta r = 0.3662 y p nominal = 0.0281. Los resultados son ilustrativos: la dependencia temporal, los supuestos estadísticos y el carácter sintético de los datos limitan la inferencia. No se establece causalidad ni se generaliza a operaciones reales.

La reproducción exacta de este cálculo requiere la serie mensual utilizada y el código de análisis, que deben recuperarse o reconstruirse y contrastarse antes de considerar la prueba reproducida.

---

## Resumen del proyecto

| Indicador de alcance | Valor |
| --- | ---: |
| Período simulado | 2024–2026 (36 meses) |
| Registros de origen | 133,208 |
| Registros de hechos | 132,860 |
| Archivos CSV | 12 |
| Tablas de hechos | 8 |
| Dimensiones principales | 9 |
| Procesos de negocio | 5 |
| KPI asignados al Balanced Scorecard | 40 |
| Páginas del reporte Power BI | 7 |

---

## Problemática y objetivos

El escenario de estudio plantea información dispersa entre ventas, compras internacionales, inventarios, marketing y tecnología, lo que dificulta evaluar márgenes, costos y desempeño estratégico de forma consolidada.

La solución busca:

- Integrar información de los procesos críticos del negocio en un modelo analítico común.
- Analizar ventas, rentabilidad, costos de importación, disponibilidad y rotación de inventarios.
- Evaluar campañas publicitarias, satisfacción de clientes y desempeño tecnológico.
- Monitorear objetivos, metas y brechas a través de un Balanced Scorecard (BSC).
- Identificar patrones y oportunidades de mejora mediante análisis descriptivo, exploratorio e inferencial.

---

## Tecnologías Utilizadas

### Business Intelligence y Visualización

- **Power BI Desktop**: Reportes interactivos, tarjetas KPI, gráficos de evolución, segmentadores y matrices de desempeño.
- **Power Query**: Extracción, transformación y carga (ETL) de archivos CSV al modelo analítico.
- **DAX (Data Analysis Expressions)**: Cálculo de métricas, metas, brechas, estados de cumplimiento y semaforización de indicadores.

### Preparación y Análisis de Datos

- **Python**: Generación reproducible de datos sintéticos y análisis estadístico documentado en el informe.
- **Pandas**: Manipulación, agrupación, depuración y exportación de datos tabulares.
- **NumPy**: Simulación de valores y distribuciones mediante una semilla aleatoria fija.
- **CSV**: Formato de intercambio para los 12 archivos de origen.

### Modelamiento y Gestión Estratégica

- **Modelamiento dimensional**: Esquema constelación con ocho tablas de hechos y nueve dimensiones principales.
- **Balanced Scorecard (BSC)**: Seguimiento de objetivos y 40 indicadores asignados a cinco procesos y cuatro perspectivas estratégicas.
- **Análisis descriptivo, exploratorio e inferencial**: Identificación de brechas, patrones y asociaciones dentro del escenario simulado.

---

## Arquitectura y Flujo de Datos

```mermaid
flowchart LR
    A[12 archivos CSV] --> B[Power Query: ETL]
    B --> C[Modelo dimensional en Power BI]
    C --> D[Medidas DAX y BSC]
    D --> E[Reportes interactivos]
    E --> F[Hallazgos y recomendaciones]
    C --> G[Análisis estadístico en Python]
    G --> F
```

1. **Fuentes de datos (`datasets/CSV/`)**: Catálogos, transacciones de ventas, importaciones, inventarios, despachos, campañas, encuestas, monitoreo TI y personal.
2. **Capa ETL (Power Query)**: Preparación y carga de las fuentes, con revisión de tipos, claves y consistencia.
3. **Capa de modelamiento**: Integración de hechos con dimensiones compartidas, respetando los distintos niveles de granularidad.
4. **Capa semántica (DAX)**: Medidas de negocio, comparación frente a metas y cálculo de cumplimiento del BSC.
5. **Capa de presentación**: Siete páginas de Power BI para explorar indicadores desde el resumen ejecutivo hasta el detalle por proceso.
6. **Capa analítica y toma de decisiones**: Análisis descriptivo, exploratorio e inferencial y formulación de recomendaciones para la gestión.

El almacenamiento y modelo analítico se encuentran en Power BI; no se presupone una conexión real a SAP, POS, bases de datos empresariales o servicios en la nube.

---

## Estructura del Modelo Dimensional

![Modelo dimensional en Power BI](screenshots/00-modelo-dimensional.jpg)

Se utiliza un esquema constelación con ocho tablas de hechos y nueve dimensiones principales, a diferentes niveles de granularidad. Las dimensiones compartidas permiten analizar varios procesos por fecha, producto, marca, tienda y otros atributos relevantes. El diseño documenta relaciones uno a varios con filtrado desde las dimensiones hacia los hechos. El reporte también contempla tablas auxiliares para medidas y gestión de KPI.

| Tabla de hechos | Granularidad documentada | Registros CSV |
| --- | --- | ---: |
| FactVentas | Línea de venta | 50,000 |
| FactImportacion | Línea de orden de importación | 2,000 |
| FactInventario | Producto, tienda y mes | 54,000 |
| FactDespacho | Entrega de pedido | 20,000 |
| FactCampania | Campaña por día | 1,500 |
| FactEncuesta | Respuesta de encuesta | 5,000 |
| FactTI | Sistema por mes | 180 |
| FactPersonal | Área de negocio por mes | 180 |
| **Total** | | **132,860** |

### Dimensiones principales

| Dimensión | Clave | Contexto analítico |
|---|---|---|
| `DimFecha` | `IdFecha` | Año, trimestre, mes y temporada. |
| `DimProducto` | `IdProducto` | Producto, categoría, subcategoría y marca. |
| `DimMarca` | `IdMarca` | Marca propia o importada. |
| `DimTienda` | `IdTienda` | Local, distrito y tipo de ubicación. |
| `DimCanal` | `IdCanal` | Canal comercial. |
| `DimProveedor` | `IdProveedor` | Proveedor, país y moneda. |
| `DimCampania` | `IdCampania` | Campaña y canal publicitario. |
| `DimSistema` | `IdSistema` | Sistema tecnológico y criticidad. |
| `DimArea` | `IdArea` | Área organizacional y proceso asociado. |

### Relaciones del modelo

- `FactVentas`: Fecha, producto, tienda y canal.
- `FactImportacion`: Producto, proveedor y fechas de orden, promesa y recepción.
- `FactInventario`: Fecha, producto y tienda.
- `FactDespacho`: Fechas de pedido y entrega, tienda y canal.
- `FactCampania`: Fecha, campaña y marca.
- `FactEncuesta`: Fecha, marca y tienda.
- `FactTI`: Fecha y sistema.
- `FactPersonal`: Fecha y área.

El diseño también relaciona `DimProducto` con `DimMarca`. Las relaciones de fechas alternativas requieren comprobar su estado activo o inactivo dentro de Power BI Desktop. Las tablas auxiliares `Medidas` y `BSC_KPI` complementan el modelo de 17 tablas principales.

---

## Datos, Generación y Validación

Los datasets abarcan enero de 2024 a diciembre de 2026. Se generaron con reglas de simulación y semilla aleatoria 41692, a partir de catálogos académicos de una práctica previa. Los archivos incluyen:

- Catálogos: `catalogo_marcas.csv`, `catalogo_productos.csv`, `locales_hiraoka.csv`, `dim_canales.csv`.
- Operaciones: `transacciones_ventas.csv`, `importaciones_costos.csv`, `logistica_inventario.csv`, `despachos_pedidos.csv`, `marketing_campanas.csv`, `encuestas_mercado.csv`, `monitoreo_ti.csv`, `rrhh_personal.csv`.

Los cuatro catálogos de origen contienen 348 filas en total. El resto corresponde a los ocho archivos de hechos. Las dimensiones derivadas dentro del modelo no se suman nuevamente a este conteo.

La documentación de validación (`docs/Validacion.txt`) registra controles de unicidad de claves, valores nulos, integridad referencial, consistencia temporal, balances de inventario y rangos de valores. Las verificaciones sobre los CSV no equivalen a una auditoría de todas las medidas DAX.

---

## Balanced Scorecard y Medidas DAX

El BSC asigna **40 KPI** distribuidos en cinco procesos de negocio, con ocho indicadores por proceso. Cada perspectiva estratégica contiene diez indicadores asignados; un indicador compartido entre procesos puede reutilizar una misma medida.

| Perspectiva | Ejemplos de indicadores | KPI asignados |
|---|---|---:|
| Financiera | Costos de importación, rentabilidad, márgenes, retorno publicitario | 10 |
| Clientes | Disponibilidad de productos, satisfacción, entregas y participación comercial | 10 |
| Procesos internos | Proveedores, rotación de inventario, conversión e integración tecnológica | 10 |
| Aprendizaje y crecimiento | Capacitación y rotación de personal | 10 |
| **Total** | | **40** |

### Medidas principales

| Medida | Función documentada |
|---|---|
| `ValorKPI` | Devuelve el valor del indicador seleccionado. |
| `MetaKPI` | Recupera la meta estratégica. |
| `BrechaKPI` | Calcula la brecha orientada respecto a la meta. |
| `EstadoKPI` | Determina el estado de cumplimiento. |
| `ColorSemaforoKPI` | Asigna el color del estado. |
| `KPICumplidos` | Contabiliza los indicadores cumplidos. |
| `KPIEvaluables` | Contabiliza los indicadores con información suficiente. |
| `PorcentajeCumplimientoBSC` | Calcula la proporción de KPI cumplidos respecto a los evaluables. |

Los estados de semaforización son **Cumple** (verde), **No cumple** (rojo) y **No evaluable** (gris). La evaluación considera la dirección de cada meta (maximizar o minimizar). En 2026, el informe registra 24 KPI cumplidos, 15 incumplidos y uno no evaluable: 24 / 39 = 61.54 %.

---

## Instalación y Ejecución Local

### Requisitos Previos

- Windows y Power BI Desktop compatible con el archivo PBIX.
- Git (opcional, para clonar el repositorio cuando esté publicado).
- Python con pandas y NumPy (solo si se desea regenerar los datos).

### Pasos de Ejecución

1. Descarga o clona el repositorio cuando esté publicado.
2. Instala Power BI Desktop en Windows.
3. Abre `dashboard/ProyectoFinal_Hiraoka.pbix`.
4. Si necesitas actualizar los datos, entra en **Transformar datos** y revisa los orígenes de las consultas. Ajusta las rutas al directorio local `datasets/CSV/` o al parámetro de ruta base si ya se ha implementado.
5. Aplica los cambios, actualiza el modelo y comprueba que los indicadores, relaciones y filtros funcionan correctamente.

El PBIX contiene el modelo importado y puede servir para explorar los resultados guardados, sujeto a la compatibilidad de la versión de Power BI Desktop. GitHub no renderiza el reporte PBIX de forma interactiva. No se ha certificado en este entorno la actualización completa del modelo.

### Regeneración de datos (opcional)

Los 12 CSV incluidos en `datasets/CSV/` permiten utilizar el proyecto sin regenerarlos. El script `scripts/generar_datasets.py` requiere los CSV originales de la práctica anterior, que no están incluidos como conjunto independiente en el repositorio.

Con los archivos originales recuperados, desde la raíz del repositorio:

```bash
python -m pip install pandas numpy
python scripts/generar_datasets.py "ruta/a/CSV_originales" "datasets/CSV_regenerados"
```

Genera los nuevos datos en una carpeta separada para evitar sobrescribir los datasets publicados. Verifica los resultados y compara esquemas y conteos antes de sustituir cualquier archivo.

### Solución de Problemas Comunes

- **No se encuentran los CSV al actualizar**: Revisa las rutas de origen en Power Query y selecciona la carpeta local `datasets/CSV/`.
- **Archivo PBIX incompatible**: Comprueba que Power BI Desktop tenga una versión compatible con la que guardó el reporte.
- **Indicadores vacíos o inesperados**: Revisa el período seleccionado, los filtros, la propagación de relaciones y la disponibilidad de datos; no conviertas automáticamente los valores no evaluables en cero.
- **Error al regenerar datos**: Verifica que los CSV originales de la práctica previa estén disponibles y tengan los nombres y columnas que requiere `generar_datasets.py`.

---

## Estructura del Proyecto

```text
hiraoka-business-intelligence/
├── .gitignore
├── README.md
├── dashboard/
│   └── ProyectoFinal_Hiraoka.pbix
├── datasets/
│   └── CSV/                         # 12 archivos CSV de origen
├── scripts/
│   └── generar_datasets.py
├── docs/
│   ├── ProyectoFinal_Hiraoka.docx
│   ├── LEEME.txt
│   └── Validacion.txt
└── screenshots/
    ├── 00-modelo-dimensional.jpg
    ├── 01-resumen-ejecutivo-bsc.png
    ├── 02-importacion-y-abastecimiento.png
    ├── 03-fijacion-de-precios-y-rentabilidad.png
    ├── 04-control-de-inventarios-y-almacenes.png
    ├── 05-marketing-y-publicidad.png
    └── 06-tecnologia-y-sistemas-de-informacion.png
```

---

## Próximas Mejoras

- [ ] Validar las medidas DAX, las relaciones activas e inactivas y el comportamiento de los filtros en Power BI Desktop.
- [ ] Parametrizar los orígenes para que el modelo pueda actualizarse en otros equipos.
- [ ] Separar los análisis cambiarios por moneda y revisar las definiciones de ROI, ROAS y exceso de inventario.
- [ ] Incorporar la serie mensual y el script exacto del análisis inferencial, o documentar cualquier diferencia obtenida al reproducirlo.
- [ ] Incorporar la captura de la página de Análisis Exploratorio (`Página 1`) y, opcionalmente, una demostración en video.
