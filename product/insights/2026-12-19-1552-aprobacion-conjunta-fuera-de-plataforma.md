# Análisis de encuesta: Aprobación conjunta fuera de la plataforma

- **Diseño:** product/surveys/2026-12-19-1502-aprobacion-conjunta-fuera-de-plataforma.md
- **Resultados:** product/data/respuestas_encuesta.csv
- **n:** 40 respuestas: 34 completas, 2 parciales, 4 descalificadas
- **source:** survey
- **procedencia: synthetic.** Las 40 filas son simuladas, para practicar el análisis. Nada de lo que sigue es evidencia sobre las farmacias reales, y no confirma ni contradice ninguna creencia.

## Denominador y límites

| Canal | Alcance (diseño) | Respuestas | Completas | Tasa de respuesta |
|---|---|---|---|---|
| Mail a titulares PJ | ≈923 | 25 | 22 | ≈2,7% |
| Aviso en el portal al aprobar | desconocido | 15 | 12 | no calculable |

- **n objetivo: 30 en total. Se alcanzó** (34 completas). Pero las preguntas de costo solo cuentan a quienes tienen firma conjunta, y ahí hay **23 completas**: O1 queda por debajo de 30 y **todo lo que sigue sobre O1 es direccional**. El corte por tamaño (14 chicas, 9 cadenas) también es direccional.
- Descalificadas: 3 personas físicas (S1) y 1 con rol "Otro" (S2).
- Los dos canales son propios. Ninguno llega a las farmacias que limitaron su operación o se fueron, así que una cifra baja de demoras puede ser sesgo de muestra.
- **Calidad de datos:** R018 marca a la vez "No queda registro" y "Un mensaje de WhatsApp o un mail" en Q7, y respondió en 79 s. R020 responde "No sé" en todo. Se mantienen, marcadas.

## O2: Alcance de la firma conjunta (creencia 4)

**Qué creíamos:** la necesidad va más allá de las grandes cadenas; buena parte de las ≈738 PJ que no son cadenas usa firma conjunta.

**Qué muestran los datos** (36 calificadas, 34 con sucursales informadas):

| Q2: cómo se aprueban los pagos | n |
|---|---|
| Firma conjunta | 20 |
| Depende del monto o del tipo de pago | 5 |
| Firma indistinta | 4 |
| Un solo firmante (Q1 = Una) | 4 |
| No sé (Q1 o Q2) | 3 |

| Tamaño (Q9) | n | Firma conjunta o "depende" | Un firmante o indistinta |
|---|---|---|---|
| Chicas (1 o 2 a 5 sucursales) | 24 | 14 | 7 |
| Cadenas (6 o más) | 10 | 9 | 1 |

- La firma conjunta no es solo de cadenas: **14 de 24 sociedades chicas** la tienen. En las cadenas es casi universal (9 de 10).
- Tamaño de la muestra por canal: el aviso del portal trajo más cadenas que el mail (5 de 9 contra 4 de 14 entre quienes tienen firma conjunta). El portal sobrerrepresenta a las grandes que operan seguido.

**Decisión que se desprende (si fuera real):** no limitar el segmento a las cadenas. Igual hace falta la consulta a las bases de onboarding, que da el número real sin sesgo de respuesta.

## O1: Costo del problema (creencia 1)

**Qué creíamos:** la mayoría de las farmacias con firma conjunta tuvo, en los últimos 6 meses, al menos una demora por no ubicar a un firmante o una observación de auditoría por falta de evidencia.

**Qué muestran los datos** (23 completas con firma conjunta o "depende"):

- **11 de 23 (48%)** tuvieron una demora o una observación. No es "la mayoría". Todas las que tuvieron observación también tuvieron demoras, así que el número sale de las demoras.
- **La demora se concentra en las cadenas:**

| Tamaño | n | Con al menos una demora | Distribución de Q3 |
|---|---|---|---|
| Cadenas (6 o más) | 9 | 8 | 3 a 5: 4 · 6 o más: 3 · 1 o 2: 1 · Ninguna: 1 |
| Chicas (1 o 2 a 5) | 14 | 3 | Ninguna: 11 · 1 o 2: 2 · 3 a 5: 1 |

- **Quién responde importa:** las 4 personas de administración o tesorería reportan demoras (4 de 4); los titulares, 7 de 17. En sociedades chicas, 2 de 2 en administración contra 1 de 10 titulares. Con n tan chico es solo una pista, pero sugiere que el titular no ve la espera que vive quien prepara el pago.
- **Consecuencias de las demoras** (Q4, 13 respuestas): pérdida de descuento o condición con la droguería 7, recargo o interés 7, vencimiento de préstamo o seguro 1, reclamo de proveedor 1, "Ninguna" 1, otras 2 ("se nos cayo un pedido urgente de oncologicos", "tuvimos que pedirle a la drogueria que espere"). El costo es plata concreta, sobre todo con la droguería.

**Auditorías (Q5–Q6): inconcluso.**

- 9 de 27 tuvieron una auditoría que revisó pagos o firmas; 15 no; 3 no saben.
- De esas 9, solo **2 recibieron una observación** por no demostrar la aprobación conjunta; 4 no; 3 no saben. Las 2 observaciones son de sociedades con auditoría interna y externa.
- Con 9 auditadas y un tercio de "No sé", no se puede decir si las observaciones son frecuentes.

**Cómo queda registro hoy (Q7, 26 respuestas):** WhatsApp o mail 13, no queda registro 11, planilla o acta 7, firma en papel 0.

- **"No queda registro" aparece solo en quienes no tuvieron auditoría** (11 de 11: Q5 = No o No sé). Las 7 que usan planilla o acta fueron todas auditadas. La evidencia se arma cuando la piden, no antes.

**Decisión que se desprende (si fuera real):** la creencia 1, tal como está escrita, no se sostiene para todo el segmento, pero sí para las cadenas. Conviene reescribirla por tamaño antes de pasar a explorar soluciones. Las auditorías no se pueden evaluar con esta encuesta: van a las entrevistas.

## Preguntas abiertas (Q8)

15 de 26 respondieron (11 la dejaron vacía).

| Tema | Menciones | Cita |
|---|---|---|
| Esperar a un firmante que no aparece (viajes, campo, horarios) | 7 | "Los viernes, que nadie atiende despues de las 14" (R039) |
| Sin dificultad | 4 | "nada en particular, mi socio esta siempre en la farmacia" (R014) |
| Armar evidencia para la auditoría | 3 | "tengo que buscar capturas de chat de hace meses" (R012) |
| No saber si el otro ya lo vio | 1 | "Pregunto tres veces y ya queda mal." (R032) |
| Exigencia de un tercero (contador) | 1 | "el contador nos pidio que siempre firmemos los dos y eso aca no se puede" (R027) |

- Los 4 "sin dificultad" son de sociedades chicas o de una cadena cuya auditoría "pidio las actas y con eso cerramos" (R026). El de R038 no contesta la pregunta ("yo solo firmo cuando me llaman").

## Insights (por impacto)

1. **El dolor del costo está en las cadenas, no en todo el segmento.** 8 de 9 cadenas con firma conjunta tuvieron demoras, contra 3 de 14 chicas, y las consecuencias son descuentos perdidos y recargos con la droguería. Si se avanza, empezar por las cadenas.
2. **La firma conjunta es frecuente también en las chicas (14 de 24), pero ahí casi no duele.** El alcance es amplio; el costo, no. Una solución pensada para las chicas tendría poco empuje.
3. **Quien prepara el pago ve la demora; el titular, menos.** Administración reporta demoras siempre; los titulares chicos casi nunca. La persona que falta en los docs (administración o tesorería) puede ser la que mejor mide el problema.
4. **La evidencia de la decisión conjunta se arma solo cuando hay auditoría.** Quien no fue auditado no deja registro; quien fue auditado usa actas o planillas.

## "Por qué" para las entrevistas

- ¿Por qué en las cadenas hay demoras y en las chicas no? ¿Es la cantidad de firmantes, la distancia o el volumen de pagos?
- ¿El titular no percibe la espera, o administración la exagera?
- ¿Qué pasó después de las 2 observaciones de auditoría? ¿Cambió algo en el uso de Farmapay? (creencia 3, objetivo O1 de la guía de entrevistas)
- ¿Por qué R026 resolvió la auditoría con actas sin problema y R012 tuvo que buscar capturas de chat?

## Pool de reclutamiento

Opt-ins (R2 = sí), contradictores primero:

| ID | Por qué | Rol | Tamaño | Contacto |
|---|---|---|---|---|
| R007 | **Contradice:** auditoría externa sin observación, sin demoras | Titular | 2 a 5 | Héctor Villalba - hvillalba@example.com |
| R021 | **Contradice:** firma conjunta sin demoras | Titular | 2 a 5 | Lorena Bustos - lbustos@example.com |
| R026 | **Contradice:** auditoría resuelta con actas, sin observación | Titular | 15 o más | sin contacto: no se puede reclutar |
| R003 | Confirma: demoras y observación | Titular | 15 o más | Graciela Funes - gfunes@example.com |
| R010 | Confirma: demoras frecuentes, descuento perdido | Titular | 6 a 14 | Pablo Rinaldi - prinaldi@example.com |
| R034 | Confirma: demoras frecuentes, evidencia armada a mano | Titular | 6 a 14 | Ricardo Albornoz - ralbornoz@example.com |
| R012 | Confirma: demoras y observación | Administración | 15 o más | Daniela Correa - dcorrea@example.com |
| R032 | Confirma: demoras en sociedad chica | Administración | 2 a 5 | Martín Gauna - mgauna@example.com |

- R012 y R032 respondieron "no" en R1 (no aprueban), así que la encuesta los dejaba fuera. Pero la guía de entrevistas incluye a administración o tesorería como rol: se recomienda contactarlos para ese rol.
- R016 aceptó, pero tiene firma indistinta: no es candidato.

## Contraste con las creencias del overview

Los datos son sintéticos, así que **no se propone anotar ninguna creencia** en product/overview.md. Si estos resultados vinieran de farmacias reales, la propuesta sería:

- Creencia 1 (la mayoría sufrió demoras u observaciones): `weakened`. Se sostiene para las cadenas, no para todo el segmento.
- Creencia 4 (la necesidad va más allá de las cadenas): prometedora en la parte de alcance (la firma conjunta es frecuente en las chicas), pero no en la de costo.
- Creencia 3 (las observaciones llevan a limitar o irse): sin datos suficientes.
