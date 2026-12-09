# Cómo mirar todo esto desde la ciencia de datos

> Guía operativa para convertir la investigación sobre la burbuja de la IA en un análisis reproducible y, después, en piezas transmedia. No es asesoramiento financiero.

## Principio 0: del relato a la variable

La asignatura exige una **ficha del mundo** y un **dato canónico**. En ciencia de datos eso se traduce así:

| Elemento del ejercicio | Traducción a ciencia de datos |
|---|---|
| Mundo (una frase) | Sistema que se estudia: unidades, relaciones y mecanismo de propagación |
| Dato canónico | Variable respuesta o magnitud de referencia, con fuente y definición operativa |
| Tres audiencias | Tres cortes del mismo dataset, cada uno con su pregunta y su gráfico |
| Pregunta que el dato no responde | Variable latente o brecha de medición que el análisis debe declarar |
| Aporte único de cada pieza | Cada pieza responde a una pregunta distinta con la misma biblia de datos |

**Regla:** si una magnitud no tiene definición operativa y fuente, no entra al análisis.

## Paso 1 — Diccionario de datos

Construir una tabla antes de descargar nada. Ejemplo para este caso:

| Variable | Operacionalización | Fuente | Frecuencia | Transformación | Dimensión |
|---|---|---|---|---|---|
| `sp500` | Índice S&P 500, cierre | FRED `SP500` | Diaria | `log(retorno)` | D5 |
| `nasdaq` | Nasdaq Composite, cierre (proxy tecnológico) | FRED `NASDAQCOM` | Diaria | `log(retorno)` | D2, D5 |
| `ratio_tech` | `nasdaq / sp500` | Derivada | Diaria | Nivel y variación 21d | D2 |
| `vix` | Índice de volatilidad CBOE | FRED `VIXCLS` | Diaria | Nivel vs. media 63d | D5 |
| `dgs10` | Rendimiento bono US 10 años | FRED `DGS10` | Diaria | Variación en pb | D1, D4 |
| `ig_spread` | Spread corporativo investment grade | FRED `BAMLC0A0CM` | Diaria | Nivel vs. media 63d | D4 |
| `hy_spread` | Spread high yield | FRED `BAMLH0A0HYM2` | Diaria | Nivel vs. media 63d | D4 |
| `capex_bigtech` | Capex acumulado proyectado hasta 2030 | BCE 2026 Box 3 / NBER 2026 | Anual, pronóstico | Etiquetar siempre como **proyectado** | D1 |
| `cash_assets` | Caja/activos de hyperscalers | Fed de San Luis 2026 | Anual | Nivel (35 % → 16 %) | D1 |
| `ai_equity_share` | Participación de tecnología/IA en cartera de no bancos | BCE 2026 §4.1 | Point-in-time | Rango 16–26 % | D3 |
| `energy_dc` | Demanda eléctrica de data centers | AIE 2025 / Chen et al. 2026 | Anual, proyección | TWh y % del total | D2 |

**Advertencia de diseño:** mezclar frecuencias (diaria vs. anual vs. pronóstico) exige declarar qué se compara. Un pronóstico no es un dato observado; debe llevar etiqueta.

## Paso 2 — Métricas por dimensión

| Dimensión | Métrica | Fórmula / definición |
|---|---|---|
| D1 | Intensidad de inversión | `capex / flujo de caja operativo`; si > 1, la brecha se cubre con deuda |
| D1 | Apalancamiento del ecosistema | `deuda emitida / capex`; complementar con deuda de proyecto y SPV (NBER) |
| D2 | Concentración | `HHI = Σ s_i²` sobre emisores o proveedores; también `share_top_n` (n = 5, 7) |
| D2 | Dependencia física | % de demanda eléctrica en N clústeres; participación de un proveedor en fundición/litografía |
| D3 | Exposición del ahorro | `ai_equity_share` y tenencia de deuda de IA por tipo de inversor |
| D3 | Fragilidad | `apalancamiento × concentración`; reembolsos netos y llamadas de margen |
| D4 | Estrés de crédito | `spread_ig`, `spread_hy` frente a media móvil de 63 días |
| D4 | Coste de financiación | Variación del 10 años en puntos base |
| D5 | Reprecio | `drawdown_max = min_t(V_t / max_{s≤t} V_s − 1)` en ventana de 63 días |
| D5 | Contagio | Correlación de retornos diarios Nasdaq–S&P en 63 días |
| D5 | Estrés realizado | `VIX` frente a su media de 63 días |

## Paso 3 — Métodos (y qué no hacer con ellos)

1. **Series temporales**: trabajar con retornos logarítmicos, no niveles, para comparar activos de distinta escala. Ajustar por fines de semana y días festivos (FRED ya entrega solo días observados).
2. **Estudio de eventos**: definir la fecha del evento *antes* de mirar los datos (por ejemplo, publicación de resultados o anuncio de restricción a chips). Ventana típica `[-5, +5]`. Sin fecha declarada no hay causalidad.
3. **Análisis de red**: modelo de Eisenberg–Noe para propagación de pérdidas entre no bancos, bancos y emisores. Necesita matriz de exposiciones; si no está disponible, **no simular números**: usar el modelo solo como esquema conceptual.
4. **NLP de narrativa**: el relato («burbuja», «productividad», «circular financing») se puede medir con frecuencia de términos en comunicados y noticias. Requiere corpus y diccionario declarados; los resultados son correlaciones, no causas.
5. **Inferencia causal**: con los datos actuales solo se pueden afirmar asociaciones.Para decir «X causó Y» hacen falta contrafactuales, instrumentos o diseño experimental. Decirlo explícitamente es parte del rigor.

## Paso 4 — Visualización (regla del curso)

Usar la `tabla_graficos.md` que ya está en `Descargas/Telegram Desktop`:

| Si quieres ver… | Gráfico | Aplicación aquí |
|---|---|---|
| Cambio en el tiempo | **Línea** | Evolución del ratio Nasdaq/S&P y del VIX |
| Comparar magnitudes | **Barra** | Capex de 7 hyperscalers; 5,5 billones vs. 9 B (distinto alcance) |
| Reparto de un total | **Pie/dona** | Composición de la financiación (caja, deuda, arrendamientos, SPV) — solo si hay datos |
| Distribución | **Histograma** | Distribución de retornos diarios del Nasdaq |
| Relación entre variables | **Dispersión** | `apalancamiento` vs. `drawdown` por fondo |
| Subconjuntos de un total | **Línea + grupos** | Spreads IG y HY en el mismo eje |

Regla de oro de la asignatura aplicada a gráficos: **si dos gráficos dicen lo mismo, uno sobra**. Cada pieza elige el suyo.

## Paso 5 — Reproducibilidad

- El monitor `mercados/monitor.py` descarga FRED, calcula métricas y escribe `market-monitor-YYYY-MM-DD.md` y `market-data-YYYY-MM-DD.csv`.
- Volver a ejecutarlo con otra fecha: `python3 monitor.py 2026-12-18`.
- Guardar siempre: fecha de descarga, URL exacta, unidad y transformación.
- Controles: valores faltantes (`"."` en FRED), fechas desalineadas entre series, `'look-ahead bias'` (usar un pronóstico de 2030 como si fuera dato de 2026), sesgo de supervivencia (solo mirar fondos que no quebraron).

## Paso 6 — Ética y límites

- Distinguir **hecho**, **pronóstico**, **percepción** y **opinión**. Ejemplo: 5,5 billones es pronóstico; 16–26 % es medición; 23 % es percepción de gestores.
- No presentar el escenario de quiebra como predicción: el BCE describe condiciones, no desenlaces.
- No atribuir causas a noticias sin cita.
- No dar recomendaciones de inversión; el producto es comunicación de datos, no análisis financiero.
- Proteger datos personales: ninguna ficha de audiencia debe incluir información identificable.

## Paso 7 — Del análisis al producto transmedia

| Pieza | Pregunta de datos | Métrica estrella | Gráfico | Fuente en la pieza |
|---|---|---|---|---|
| 1. Infografía para ahorristas | ¿Cuánto de mi dinero está expuesto? | `ai_equity_share` (16–26 %) | Barra + pie | BCE 2026 §4.1 |
| 2. Dashboard para supervisores | ¿Dónde está el punto de ruptura? | HHI, `ratio_tech`, spreads | Línea + dispersión | BCE 2026, FSB 2026 |
| 3. Pódcast para ciudadanía | ¿Cómo llega un shock a la economía real? | `drawdown`, correlación 0,97, caso Situational Awareness | Línea + narrativa | BCE 2026 notas 12 y 50 |

**Biblia mínima:** todas las piezas usan el mismo dato canónico (5,5 billones proyectados), la misma fuente (BCE Box 3) y la misma pregunta abierta (¿quién paga?). Cambia el corte, no la verdad.

## Ejemplo reproducible (pandas)

```python
import pandas as pd
df = pd.read_csv("mercados/market-data-2026-12-06.csv", parse_dates=["fecha"])
wide = df.pivot(index="fecha", columns="serie", values="valor").dropna()
ret = wide[["SP500", "NASDAQCOM"]].pct_change().dropna()
print("Correlación 63d:", ret.tail(63).corr().iloc[0, 1].round(3))
print("Ratio Nasdaq/S&P:", (wide.NASDAQCOM / wide.SP500).iloc[-1].round(3))
```

## Checklist final

- [ ] Cada variable tiene definición operativa, fuente y unidad.
- [ ] Los pronósticos están etiquetados como pronósticos.
- [ ] Las correlaciones no se presentan como causalidad.
- [ ] Cada pieza responde una pregunta distinta con la misma biblia de datos.
- [ ] El gráfico elegido corresponde a la pregunta (tabla del curso).
- [ ] El análisis se puede repetir con `monitor.py` y una fecha nueva.
