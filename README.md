# Producto transmedia — Burbuja de la IA, ahorro y concentración geoeconómica

Proyecto de la asignatura **Comunicación en Ciencia de Datos** (Universidad de La Habana, 2026). Autor: **Carlos Antonio Acea Jimenez**. Trabajo individual.

## Consigna

La tarea original está en [`consigna/ejercicio_un_hallazgo_un_mundo_transmedia_aula.pdf`](consigna/ejercicio_un_hallazgo_un_mundo_transmedia_aula.pdf): diseñar un sistema de **tres piezas autónomas** a partir de una ficha del mundo, con una hoja de trabajo individual. **No hay que producir las piezas: se diseñan en papel.**

## Decisión de contenido

Medios elegidos: **Audiovisual** (video explicativo de 2–3 min), **Audio** (pódcast de datos de 5 min), **Distribución** (hilo social de cinco mensajes) y **Sistema** (coordinación de las tres). El menú completo de medios evaluado está en `documentos/MEDIOS_POSIBLES.md`.

## Estructura

| Ruta | Contenido |
|---|---|
| `consigna/` | PDF original de la tarea |
| `documentos/HOJA_DE_ENTREGA.md` | Hoja individual: mundo, dato canónico, tres fichas, mapa y controles |
| `documentos/INVESTIGACION_VIDEOS_PLATAFORMAS.md` | Investigación de productos similares en YouTube, Instagram, Facebook y X |
| `documentos/BANCOS_Y_DATOS_SIN_TECNICISMOS.md` | Bancos, porcentajes verificables y glosario en lenguaje corriente |
| `documentos/EMPLEO_Y_ECONOMIA_IA.md` | Empleo, ramificación de data centers, economistas y auditoría con Sherlock |
| `documentos/FONDOS_IA_PORCENTAJES.md` | Fondos temáticos y porcentajes verificables de exposición a IA |
| `documentos/GUIA_PARA_GUIONES.md` | Guía de guiones: Parte 1 (video) y Parte 2 (short de 60 s extraído) |
| `documentos/DECISION_PRODUCCION_VIDEO.md` | Decisión de producción del video: estilo, formato y controles |
| `documentos/KIT_DATOS_GUION.md` | Todos los datos verificados para escribir el guion (el texto lo escribe el autor) |
| `documentos/DATOS_PARA_GUION_SENCILLO.md` | Los mismos datos, contados sin palabras técnicas |
| `documentos/PUNTOS_POR_PRODUCTO.md` | Qué toca cada pieza: video, pódcast, hilo y coordinación |
| `documentos/HILO_SOCIAL_BORRADOR.md` | Hilo de 5 mensajes: datos, fuentes y borrador de trabajo |
| `documentos/EMPRESAS_Y_CONTRATOS.md` | Mapa de empresas de IA y contratos anunciados con fecha y fuente |
| `documentos/DONDE_PUBLICAN_GASTOS_PUBLICOS.md` | Dónde se publica el gasto público por sector (COFOG) y bases internacionales |
| `documentos/COMPARACION_GASTO_PUBLICO_VS_IA.md` | IA vs. gasto público, PIB y dinero mundial, con cálculos y fuentes |
| `documentos/REPOS_GENERACION_VIDEO_IA.md` | Repos de GitHub para generación de video con IA y animación programática |
| `documentos/GUIA_PARA_GUIONES.md` | Guía de diseño de guiones — Parte 1: video |
| `documentos/PIEZA_1_VIDEO_GUION.md` | Guion y storyboard del video (borrador) |
| `documentos/ESTADO_DEL_ARTE.md` | Estado del arte v2, reorientado a las tres piezas (D1–D5 como capas de evidencia) |
| `documentos/MEDIOS_POSIBLES.md` | Tipología completa de medios y criterios de elección |
| `documentos/OPINIONES_EXPERTOS.md` | Declaraciones fechadas de Burry, Dalio, Marks, Wood, Huang y otros |
| `documentos/CIENCIA_DE_DATOS.md` | Diccionario de variables, métricas y métodos reproducibles |
| `documentos/LITERATURA_CIENTIFICA.md` | Literatura académica seleccionada por rigor |
| `PLAN_DE_TRABAJO_INDIVIDUAL.md` | Plan de una sola autora: cuatro sesiones, tres piezas y autorevisión |
| `fuentes/` | Nueve fuentes primarias archivadas con procedencia (BCE, FMI, BIS, FSB, AIE, NBER) |
| `mercados/` | Monitor reproducible con datos públicos de FRED |
| `versiones/` | Plan SOTA y versión 1 del informe (trazabilidad) |
| `entregable/FICHA_PIEZA_HILO.md` | Ficha de pieza del hilo, lista para convertir a PDF |

## Dato canónico

**5,5 billones de USD** de gasto de capital acumulado de grandes tecnológicas EE. UU. **proyectado hasta 2030**. Fuente: BCE, *Financial Stability Review*, noviembre 2026, Box 3. Etiqueta obligatoria: **proyectado**.

## Reproducir el monitor

```bash
python3 mercados/monitor.py 2026-12-06
```

Descarga series públicas de FRED (S&P 500, Nasdaq, VIX, rendimiento del 10 años y spreads IG/HY), calcula retornos, concentración, correlaciones y drawdowns, y escribe un informe Markdown y un CSV. Uso académico/descriptivo; **no es asesoramiento financiero**.

## Seguridad

No incluir tokens, credenciales ni datos personales en este repositorio. Si una credencial se expone, revocarla y generar una nueva.
