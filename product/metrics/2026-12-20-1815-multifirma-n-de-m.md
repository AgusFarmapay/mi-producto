---
created: 2026-12-20 18:15
spec: product/specs/2026-12-20-1650-multifirma-n-de-m.md
exposure-plan: product/exposure-plans/2026-12-20-1715-multifirma-n-de-m.md
level: 1, Segunda firma desde el celular
status: designed
---

# Métricas de: Multifirma N de M en el portal y la app

## Audiencia objetivo

Los cofirmantes habilitados en los esquemas N de M de las seis cadenas del nivel 1: Farmatodo, Farmaplus, Farma365, Farmacia SGF, Farmacias del Pueblo y Farmacias del Plata (fuente: segmento del overview y audiencia del nivel 1 del plan). Se cuenta por persona, no por cuenta. Tamaño: depende de cuántos firmantes cargue cada cadena, como mínimo 6.

Es una función colaborativa: el titular inicia (configura el esquema y aprueba primero) y el cofirmante participa. Las métricas AARS se leen sobre los **cofirmantes**, que son quienes cambian de comportamiento. La configuración de los titulares se lee aparte en la adquisición.

## Frecuencia esperada

Diaria: los pagos a droguería son diarios y representan al menos el 40% de las ventas de cada cadena (informado por el equipo de producto, product/exposure-plans/2026-12-20-1715-multifirma-n-de-m.md). La ventana de retención es **semanal**, para tener varios pagos por persona sin que un mal día pese demasiado.

## Acquisition

- **Signal:** el cofirmante abre la pantalla de un pago pendiente de su firma, en la app o el portal.
- **Expanded definition:** cuenta cada cofirmante habilitado en un esquema activo de una de las seis cadenas que abre al menos una vez la pantalla de aprobación de un pago pendiente de su firma. Lectura aparte: titulares que configuraron el esquema con al menos un cofirmante y el horario de corte de al menos una droguería.
- **Calculation:** cofirmantes que abrieron al menos una pantalla de aprobación / audiencia objetivo, en la primera semana del nivel.
- **Target:** 90% · **Why:** sin su firma el pago no sale; quien no llega en una semana tiene un problema de alta o de notificación, no de interés.
- **Events needed:** `esquema_configurado` (sociedad, N, M, firmantes, cortes por droguería, usuario, timestamp); `pago_pendiente_firma` (pago_id, sociedad, droguería, firmante notificado, horario de corte, timestamp); `pantalla_aprobacion_abierta` (pago_id, usuario, rol, canal app o portal, timestamp).

## Activation

- **Signal:** el cofirmante aprueba o rechaza un pago a droguería antes del corte.
- **Expanded definition:** cuenta cada cofirmante de la audiencia que decide (aprueba, o rechaza con o sin comentario) al menos un pago a droguería pendiente de su firma antes del horario de corte cargado para esa droguería.
- **Signal threshold:** su primer pago a droguería decidido antes del corte · **Why:** decisión del equipo: activa quien pudo hacerlo una vez a tiempo; la regularidad la mide la retención · **Excludes:** abrir la pantalla sin decidir; decidir después del corte; pagos a droguerías sin horario de corte cargado.
- **Calculation:** cofirmantes con al menos un pago decidido antes del corte / audiencia objetivo, en las 3 semanas del nivel.
- **Target:** 80% · **Why:** con un umbral de un solo pago, quien no activa en 3 semanas de pagos diarios no está usando la función.
- **Events needed:** los de acquisition, más `firma_registrada` (pago_id, usuario, rol, resultado aprobar o rechazar, comentario sí o no, canal, timestamp) y el horario de corte de la droguería del pago.

## Retention

- **Signal:** el cofirmante firma a tiempo la mayoría de sus pagos a droguería cada semana.
- **Expanded definition:** cuenta cada cofirmante activado que, en cada semana posterior a la de su activación (semanas 2 y 3 del nivel), decide antes del corte el 80% o más de los pagos a droguería que esperaron su firma, y cuya cadena mantiene el esquema activo toda la semana.
- **Retention curve:** cohortes por semana de activación, seguidas semana a semana hasta el final del nivel. Con seis cadenas y pocas cohortes, la lectura es direccional.
- **Calculation:** cofirmantes que cumplen la condición en todas sus semanas posteriores a la activación / audiencia objetivo.
- **Target:** 80% · **Why:** el mismo umbral de la hipótesis aplicado a cada semana. Como firmar es obligatorio, esta métrica mide sobre todo que no se vuelva atrás: que nadie desactive el esquema ni deje de llegar a tiempo.
- **Events needed:** los de activation, más `esquema_desactivado` (sociedad, usuario, motivo si lo da, timestamp) y `pago_ejecutado` (pago_id, timestamp).

## Satisfaction

- **Instrument:** encuesta CSAT dentro de la app y del portal · **Question:** "¿Qué tan conforme estás con aprobar los pagos desde acá?" (1 a 5) · **When it shows:** después de la quinta firma del cofirmante · **Cut:** 4 o más.
- **Expanded definition:** cuenta cada cofirmante de la audiencia que respondió 4 o 5. Quien no respondió no cuenta como satisfecho; la tasa de respuesta se informa aparte.
- **Calculation:** cofirmantes con 4 o más / audiencia objetivo (tasa de respuesta y proporción entre quienes respondieron, informadas aparte).
- **Target:** 70% · **Why:** el uso es obligatorio, así que alguien puede firmar siempre a tiempo y estar disconforme. La meta es exigente pero deja margen para quienes firman por obligación.
- **Events needed:** `csat_mostrada` (usuario, canal, número de firma, timestamp); `csat_respondida` (usuario, puntaje, comentario opcional, timestamp).

## Métricas de negocio

Según el overview y el brief de la oportunidad, tal como están declaradas:
- Retención de las farmacias con firma conjunta y volumen que operan en Farmapay (creencia 5, `[viability]`). Sin línea base todavía.
- Pagos que hoy salen por el banco con firma conjunta y pasan a Farmapay (creencia 8, `[viability]`). Sin línea base todavía.

## Conciliación con el plan de exposición

- **Avanzar: "el 80% o más de los pagos a droguería recibe la última firma antes del corte, sobre al menos 30 pagos en al menos 3 cadenas":** ninguna métrica AARS lo mide tal cual, porque es una cuenta por pago y no por persona. Se calcula aparte, con `pago_pendiente_firma`, `firma_registrada` y los horarios de corte, como indicador del nivel. La activación (un pago) es más laxa que este criterio; la retención (80% por semana) es la que más se le parece.
- **Avanzar: "ninguna cadena desactiva el esquema":** lo mide `retention`, con `esquema_desactivado`.
- **Frenar: "alguna cadena vuelve a compartir el código del titular":** ninguna métrica lo mide. Por decisión del equipo, se pregunta en una charla al cierre del nivel con cada cadena. El plan del nivel 1 no tiene esa charla todavía: hay que sumarla.
