# COMUNICACIÓN EN CIENCIA DE DATOS

## Un hallazgo, un mundo transmedia — Producto: *La apuesta de la IA y el ahorro de todos*

**Nombre:** Carlos Antonio Acea Jimenez  **Materiales:** papel, lápiz y pizarra  **Producto:** una hoja de trabajo individual

**Medios elegidos:** Audiovisual (video explicativo) · Audio (pódcast de datos) · Distribución (hilo social) · Sistema (coordinación)

---

## El caso

En 2026 la inversión en IA sostiene el crecimiento global, pero las valoraciones dependen de expectativas de beneficios muy ambiciosas. El gasto de capital acumulado de las grandes tecnológicas estadounidenses se proyecta en **5,5 billones de USD hasta 2030**, y una parte creciente se financia con deuda. Esa deuda ya está en manos de fondos de inversión y fondos de pensiones. El mundo que se quiere comunicar no es la cifra: es **cómo una apuesta financiera concentrada en unas pocas empresas puede llegar al ahorro de las personas**.

**Regla de oro:** si dos piezas dicen lo mismo, una sobra. Cada pieza debe aportar algo que las otras no aportan.

---

## Ficha del mundo

| Campo | Respuesta |
|---|---|
| **Mundo (una frase)** | La financiación de la IA se ha vuelto una apuesta sistémica: un ciclo de inversión sin precedentes, concentrado en unas pocas empresas, que ya forma parte del ahorro de fondos y pensiones y puede revalorizarse de golpe en un entorno geoeconómico frágil. |
| **Dato canónico** | 5,5 billones de USD de capex acumulado de grandes tecnológicas EE. UU. **proyectado** hasta 2030. |
| **Fuente** | Banco Central Europeo, *Financial Stability Review*, noviembre 2026, Box 3. |
| **Tres audiencias** | ① Ciudadanía y estudiantes; ② partícipes de fondos y pensiones; ③ supervisores, periodistas y comunidades profesionales. |
| **Una pregunta que el dato no responde** | Si esos 5,5 billones no producen los beneficios esperados, ¿quién paga: el partícipe del fondo, el jubilado, el contribuyente o el banco? |

> La cifra mide la inversión; el mundo es la estructura de deuda, concentración y ahorro que la sostiene.

---

## Ficha de pieza 1 — Audiovisual

**Pieza y formato / medio:** Video explicativo de 2–3 min, 16:9, con subtítulos y transcripción.

**Audiencia:** Ciudadanía y estudiantes (entrada amplia).

**Qué aporta que las otras no:**
- Muestra en un orden controlado la cadena completa: dato → deuda → concentración → ahorro.
- Escenas: (1) el dato con la etiqueta «proyectado» y la fuente visible; (2) caja/activos 35 % → 16 % y ~600 000 M USD de deuda ligada a IA; (3) siete emisores, 16–26 % de renta variable de no bancos y dependencia de chips y electricidad; (4) la pregunta abierta y el enlace al pódcast.

**Acción:** Comprender el mecanismo y saber qué preguntar.

**Fuente:** BCE nov 2026 (Box 3, §4.1) y Howard Marks, *A Layman Thinks About AI* (11 nov 2026).

**Video maestro: 5:00. Short extraído: 60 s en vertical 9:16** — tres bloques del video (gancho, dato del ahorro y cierre). Sin datos nuevos. Ver `GUIA_PARA_GUIONES.md`, Parte 2.

---

## Ficha de pieza 2 — Audio

**Pieza y formato / medio:** Pódcast de datos de 5 min, con transcripción y notas con enlaces.

**Audiencia:** Partícipes de fondos de inversión y pensiones; trabajadores.

**Qué aporta que las otras no:**
- Da escala humana y hace oír el desacuerdo: Marks (estructura), Dalio («wealth is not the same as money»), Wood («I do not believe AI is in a bubble») y Huang («incredibly profitable», con su conflicto de interés declarado).
- Cuenta el caso real del fondo *Situational Awareness*: de ~45 000 a ~10 000 M USD en julio de 2026, con venta de emergencia al ~10 % de descuento.

**Acción:** Revisar la composición del propio fondo; no comprar por FOMO.

**Fuente:** BCE nov 2026 (§4.1, notas 12 y 50), FMI 2024 y `opiniones_expertos.md`.

---

## Ficha de pieza 3 — Distribución

**Pieza y formato / medio:** Hilo social de cinco mensajes con gráfico, límite y enlaces al video y al pódcast.

**Audiencia:** Supervisores, periodistas y comunidades profesionales.

**Qué aporta que las otras no:**
- Es el único medio con algoritmo y el que **fija la fuente y el límite en el mismo mensaje donde circula la cifra**.
- Estructura: (1) gancho con la cifra etiquetada como proyección; (2) gráfico caja/activos → deuda; (3) hallazgo 16–26 %; (4) límite: el BCE describe escenarios, no predice la quiebra; (5) fuente y enlaces.

**Acción:** Abrir las otras dos piezas; citar con fuente.

**Fuente:** BCE nov 2026 + notebook reproducible (`mercados/monitor.py`).

> Su función es avisar y dirigir, no explicar. Si empieza a explicar la arquitectura, se vuelve redundante con el video.

---

## Sistema (coordinación)

- **Biblia única:** mismo dato canónico, misma fuente y misma pregunta abierta en las tres piezas.
- **Punto de entrada por audiencia:** video → ciudadanía; pódcast → ahorristas; hilo → profesionales.
- **Comprensión aditiva:** el video da la estructura, el pódcast las voces y el límite, el hilo la trazabilidad.
- **Infraestructura (no cuenta como pieza):** página institucional con la biblia de datos y el monitor.
- **Actualización:** si el monitor cambia ratio Nasdaq/S&P, VIX o spreads, se revisan las tres piezas a la vez.

---

## Mapa del mundo

```
                       CIUDADANÍA Y ESTUDIANTES
                         │ (flecha de entrada)
                         ▼
                 [ PIEZA 1: video 2–3 min ]
                         │
   SUPERVISORES ──► [ PIEZA 3: hilo social ] ──► [ PIEZA 2: pódcast ]
   PERIODISTAS            │                        PARTÍCIPES
                          │
             MUNDO: «La financiación de la IA como
               apuesta sistémica y su canal hacia
                          el ahorro»
```

---

## Preparación de la exposición

1. **Pieza de entrada por audiencia:** cuál abre el sistema para cada público.
2. **Aporte de cada pieza:** arquitectura / voces / trazabilidad.
3. **¿Qué pieza sobra?** El hilo social, si se pone a explicar la estructura —repite al video—.
4. **¿Cuál falta?** Un dashboard para supervisores (concentración y spreads), descartado por la decisión de medios. Declararlo en la exposición.

## Organización del trabajo individual

Una sola persona diseña las tres piezas y expone. En la sesión 3 se hace la autorevisión: comprobar que no haya redundancia, que la fuente esté en las tres y que «proyectado» aparezca siempre. Detalle en `PLAN_DE_TRABAJO_INDIVIDUAL.md`.

## Controles

- [ ] El mundo está en una frase y no es solo la cifra.
- [ ] Cada pieza se entiende sola y aporta algo distinto.
- [ ] La fuente aparece en las tres piezas.
- [ ] La cifra canónica se presenta como **proyectada**.
- [ ] La quiebra se plantea como escenario condicional.
- [ ] Los conflictos de interés de las voces están declarados.
- [ ] Video con subtítulos y pódcast con transcripción.

---

## Voces para el pódcast (con fuente y fecha)

- **Howard Marks** (Oaktree, 11 nov 2026): «*disproportionate reliance on a single sector makes the economy and stock market more vulnerable*». Aporta ~600 000 M USD de deuda ligada a IA en 2026.
- **Ray Dalio** (Fortune, 4 ago 2026): «*wealth is not the same as money*».
- **Cathie Wood** (CNBC, 28 oct 2025): «*I do not believe AI is in a bubble*».
- **Jensen Huang** (Yahoo Finance, 5 ago 2026): la IA es «*incredibly profitable*» (declarar que es CEO de Nvidia).

Regla: dos voces que digan lo mismo, una sobra. Cita siempre medio y fecha. Ver `opiniones_expertos.md`.

---

## Fuentes

- BCE (2026). *Financial Stability Review, November 2026*. https://www.ecb.europa.eu/press/financial-stability-publications/fsr/html/ecb.fsr202611~e03b919d36.en.html
- Marks, H. (2026). *A Layman Thinks About AI*. https://www.oaktreecapital.com/insights/memo/a-layman-thinks-about-ai
- FMI (2024). *GFSR octubre 2024, cap. 3* y blog de 15 oct 2024. https://www.imf.org/en/blogs/articles/2024/10/15/artificial-intelligence-can-make-markets-more-efficient-and-more-volatile
- Van Nieuwerburgh, S. (2026). *Financing the AI Buildout*. https://doi.org/10.3386/w35865
- FSB (2026). *Sound Practices for Responsible Adoption of AI*. https://www.fsb.org/2026/10/sound-practices-for-responsible-adoption-of-artificial-intelligence-ai-final-report/
- AIE (2025). *Energy and AI*. https://www.iea.org/reports/energy-and-ai
