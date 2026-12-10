# Dónde publican los países su gasto por sectores

**Para:** Carlos Antonio Acea Jimenez · **Fecha:** 9 de diciembre de 2026

> Respuesta corta: casi todos los países usan la misma lista de sectores, llamada **COFOG**, y publican el gasto en tres sitios distintos: el **presupuesto** (lo que planean gastar), la **ejecución** (lo que gastaron) y la **contabilidad nacional** (la cifra comparable entre países). Para comparar países, conviene usar la contabilidad nacional, no el presupuesto.

---

## 1. El idioma común: COFOG

La ONU define la **Clasificación de las Funciones del Gobierno (COFOG)**. Es la lista de «sectores de la sociedad» que usan casi todos los países y las bases de datos internacionales:

1. Servicios públicos generales
2. Defensa
3. Orden público y seguridad
4. Asuntos económicos
5. Protección medioambiental
6. Vivienda y servicios comunitarios
7. Salud
8. Ocio, cultura y religión
9. Educación
10. Protección social

Fuente verificada: UN Statistics Division, `https://unstats.un.org/unsd/classifications/Econ/COFOG/Pages/default.aspx`.

**Consecuencia para el producto:** no existe una partida llamada «IA». El dinero público relacionado con IA suele estar repartido entre «asuntos económicos» (ayudas a la investigación y a la industria), «servicios públicos generales» (intereses de la deuda) y contratación pública. Hay que buscarlo, no suponer que aparece como una línea propia.

---

## 2. Dónde mirar en cada país

### España
| Dónde | Qué publica |
|---|---|
| Ministerio de Hacienda — `www.hacienda.gob.es` | Presupuestos Generales del Estado: créditos por programa y por departamento |
| IGAE (Intervención General) — `www.igae.pap.hacienda.gob.es` | Ejecución presupuestaria, contabilidad nacional y estadísticas de comunidades autónomas y entidades locales |
| INE — `www.ine.es` | Contabilidad Nacional: gasto de las administraciones por función (COFOG) |
| BOE — `www.boe.es` | Leyes de presupuestos y normas que crean ayudas o incentivos |
| Portal de Transparencia — `www.transparencia.gob.es` | Presupuestos ejecutados y contratación pública |

### Estados Unidos
| Dónde | Qué publica |
|---|---|
| `www.usaspending.gov` | Contratos, subvenciones y pagos federales; permite buscar por agencia, contratista y sector |
| Oficina de Gestión y Presupuesto (OMB) — `www.whitehouse.gov/omb/budget/` | Presupuesto del presidente, anexos y circulares (A-11) |
| Census Bureau — oficina de finanzas públicas (`www.census.gov`, programa *Government Finances*) | Finanzas de estados y administraciones locales |
| Tesoro — `home.treasury.gov/policy-issues/tax-policy/tax-expenditures` | **Gastos fiscales**: incentivos y deducciones que no aparecen como gasto |

### Reino Unido
| Dónde | Qué publica |
|---|---|
| HM Treasury, serie **PESA** (*Public Expenditure Statistical Analyses*) — `www.gov.uk/government/collections/public-expenditure-statistical-analyses-pesa` | Gasto por función, datos ejecutados, estimaciones y planes. Última edición: 16 jul 2026 |
| ONS — `www.gov.uk/government/organisations/office-for-national-statistics` | Contabilidad nacional y gasto consolidado del sector público |

### Unión Europea
- **Presupuesto de la UE**: Comisión Europea, título «Budget» en `commission.europa.eu`.
- **Eurostat**, estadísticas de finanzas públicas: `https://ec.europa.eu/eurostat/web/government-finance-statistics/`. La base de gasto por función se llama `gov_10a_exp`; se puede consultar por API, por ejemplo:
  `https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/gov_10a_exp?format=JSON&lang=en&geo=ES&time=2023`
  (verificado: la etiqueta del conjunto de datos es *General government expenditure by function (COFOG)*).

### Alemania y Francia
- Alemania: **Destatis** (oficina estadística federal) y el documento *Bundeshaushalt* del Ministerio de Finanzas.
- Francia: **Insee** (comptes nationaux) y los documentos presupuestarios anuales (*Projet de loi de finances*) en `economie.gouv.fr`.
- En ambos casos, el patrón es el mismo que en España: ministerio para el presupuesto, oficina estadística para la cifra comparable.

### Otros países
El patrón se repite: **ministerio de economía/hacienda** (presupuesto) + **instituto nacional de estadística** (ejecución y contabilidad nacional) + **parlamento** (documentos presupuestarios). En América Latina, las oficinas presupuestarias suelen estar dentro del ministerio de hacienda (por ejemplo, DIPRES en Chile, SHCP en México, MHCP en Colombia, MEF en Perú).

---

## 3. Bases de datos internacionales (para comparar países)

| Base | Quién la publica | Para qué sirve |
|---|---|---|
| **GFS** (*Government Finance Statistics*) — `data.imf.org` | Fondo Monetario Internacional | Ingresos, gastos y financiación del sector público con el mismo formato en todos los países |
| **Eurostat `gov_10a_exp`** | Unión Europea | Gasto por las 10 funciones COFOG, con series temporales y API abierta |
| **OECD National Accounts / *Government at a Glance*** — `oecd.org` | OCDE | Comparación de gasto público entre países desarrollados |
| **World Development Indicators** — `data.worldbank.org` | Banco Mundial | Indicadores por sector, por ejemplo gasto en educación como % del PIB |
| **UNdata / base de indicadores de la ONU** | Naciones Unidas | Indicadores de los Objetivos de Desarrollo Sostenible por país |

> Nota práctica: algunas de estas webs bloquean descargas automáticas (devuelven 403 a un script). Se pueden consultar en el navegador normal; eso no significa que el enlace esté roto.

---

## 4. Cuatro trampas al leer estas cifras

1. **Presupuesto ≠ ejecución ≠ contabilidad nacional.** El presupuesto es un plan; la ejecución es lo que se pagó; la contabilidad nacional es la cifra comparable entre países, con criterios devengados. Una misma partida puede tener tres números distintos y los tres ser correctos.
2. **Gobierno central ≠ administraciones públicas.** Spain o EE. UU. publican por separado el nivel central, el autonómico/estatal y el local. Para comparar con el BCE hay que usar el total consolidado del sector público.
3. **Los incentivos fiscales no son gasto.** Una deducción por invertir en tecnología reduce los ingresos, no aparece como gasto. Se llama **gasto fiscal** (*tax expenditure*) y se publica en informes separados (Tesoro de EE. UU., JCT, bases de la Comisión Europea).
4. **La compra pública no siempre está clasificada por sector «IA».** Un contrato de computación en la nube puede aparecer como «servicios informáticos» dentro de cualquier ministerio. Hay que buscar por contratista o por palabra clave en las bases de contratación.

---

## 5. Cómo usar esto en el producto

- **Video (bloque 2 y 3):** sirve para separar quién gasta. La obra de IA la pagan sobre todo **empresas privadas**; el Estado aparece como comprador, regulador y proveedor de incentivos, no como el gran inversor. No mezcles las dos cifras.
- **Pódcast:** pregunta útil para el invitado: «¿debería contar el apoyo público con impuestos como parte del coste de esta obra?». Es una pregunta, no una acusación.
- **Hilo:** no llevar gastos públicos; su función es el dato canónico con su fuente.
- **Si citas una cifra de gasto público**, escribe siempre: país, año, si es presupuesto o ejecución, y si es gobierno central o sector público completo.
