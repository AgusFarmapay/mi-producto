---
created: 2026-12-19 16:37
opportunity: aprobacion-conjunta-fuera-de-plataforma
solutions: product/solutions/2026-12-19-1622-aprobacion-conjunta-fuera-de-plataforma.md
status: ready
---

# Tests de solución para: Aprobación conjunta fuera de la plataforma

## Por qué testear

Está en test A1, multifirma N de M en el portal y la app. La evidencia sobre el problema (demoras en las cadenas, el corte horario de la droguería, la credencial compartida) es sintética, salvo las señales `real` del brief. Sobre la solución no hay ninguna: nadie reaccionó todavía a un multifirma. Lo que no sabemos es si una segunda aprobación llega a tiempo para el corte de la droguería, que es el problema que más se repite.

## T1. multifirma-n-de-m: segunda aprobación antes del corte

- **Test status:** ready
- **Designed:** 2026-12-19
- **Belief under test:** "En las cadenas, cuando un pago a droguería exige N de M, el último firmante aprueba antes del corte horario en la mayoría de los pagos." (product/overview.md, creencia 7)
- **Risk:** [value]
- **Test type:** wizard-of-oz
- **What we do:**
  1. En cada cadena se acuerda con el titular quién es el cofirmante (el segundo firmante del esquema) y cuál es el horario de corte de cada droguería.
  2. Cuando administración tiene listo un pago a droguería, avisa al equipo de Farmapay (por WhatsApp o mail), que le manda al cofirmante un enlace a una página con el detalle del pago y los botones Aprobar y Rechazar.
  3. La página registra la hora de la respuesta. El equipo anota la hora en que el pago estuvo listo, la hora del envío y el horario de corte.
  4. **El pago real sale como hoy**, con la aprobación del titular, sin esperar la respuesta del cofirmante: nadie pierde un descuento por el test. Se avisa a los participantes que el botón no mueve plata.
  5. Al cierre, una charla de 15 minutos con cada cofirmante sobre los pagos que rechazó o aprobó tarde (para entender, no para medir).
- **With whom:** 4 cadenas (6 o más sucursales) con firma conjunta: titular, cofirmante y la persona de administración que prepara los pagos. Reclutamiento: los opt-ins de la encuesta que son cadenas con firma conjunta, priorizando a quienes no reportaron demoras (contradicen la creencia), y las cadenas que pidieron el multifirma, vía ejecutivos comerciales. Las tres personas de cada cadena dan su consentimiento.
- **Material needed:** una página por pago, abierta desde un enlace, sin login ni app, que muestre: droguería, monto, facturas incluidas, monto del pago anterior a esa droguería, horario de corte; botones Aprobar y Rechazar (con comentario opcional); registra la hora de la respuesta. Una planilla de captura por pago: cadena, droguería, hora en que el pago estuvo listo, hora de envío del enlace, horario de corte, hora y tipo de respuesta, comentario, hora en que salió el pago real. Queda afuera a propósito: login, OTP, instalar una app, configuración del esquema N de M, notificaciones push, más de un cofirmante por pago.
- **Material:** product/tests/materials/t1-multifirma-n-de-m/
- **Duration:** 2 semanas de pagos, más una semana para reclutar y acordar los horarios de corte.
- **Signal and threshold:** porcentaje de pagos a droguería en los que el cofirmante aprueba antes del corte, sobre un mínimo de 30 pagos en al menos 3 cadenas. Umbral: **80% o más**. Un enlace sin respuesta antes del corte cuenta como "no llegó"; un rechazo no cuenta en contra del umbral, pero se registra y se analiza aparte.
- **Decision rule:** continue si el 80% o más llega antes del corte · change si llega entre el 50% y el 79% (multifirma solo para pagos que no son a droguería o superan un monto, y los pagos operativos vuelven a A2, delegación con usuario propio, que se testea aparte) · discard para los pagos a droguería si llega menos del 50%. Si hay menos de 30 pagos o menos de 3 cadenas, el resultado es `inconclusive` y se extiende una semana.
- **Expected provenance:** real (personas reales de cadenas del segmento). Si se ensaya antes con colegas, ese ensayo es `synthetic` y no decide nada.
- **Next step if it passes:** `usability-test` del flujo de aprobación en la app con cinco cofirmantes de cadenas haciendo una aprobación real, y después la conversación de viabilidad con quienes deciden en las cadenas (creencia 8), que hoy no se testea por decisión del usuario.

## Resultados

### T1, ensayo sintético (2026-12-19)

- **Fuente:** notas/ensayo/tests/t1-segunda-aprobacion-antes-del-corte-resultados.md (simulación de la corrida 2027-02-22 a 2027-03-05)
- **Procedencia:** synthetic. Es un ensayo: sirve para corregir el test, no es evidencia sobre el segmento y no mueve ninguna creencia.
- **Con quién y cuántos:** 4 cadenas, 30 pagos a droguería registrados. 1 rechazo (C2-05), que se excluye del cálculo según el guion: quedan 29 pagos.
- **Observado:** 21 de 29 pagos aprobados antes del corte (72,4%). Por cadena: C1 5 de 9, C2 9 de 10, C3 6 de 7, C4 1 de 3.
- **Lecturas alternativas, ninguna llega al 80%:**
  - C1-05 (respuesta recibida 12:02, el texto decía 11:59) contado como a tiempo: 22 de 29 (75,9%). El guion fija que vale la hora de recepción, así que se cuenta como tarde.
  - Sin C3, que tiene 5 sucursales y queda fuera del segmento: 15 de 22 (68,2%), en 3 cadenas.
  - Sin C4, que dejó de enviar pagos el 2027-02-26: 20 de 26 (76,9%), en 3 cadenas.
- **Cortes que aparecen al cruzar:** los viernes solo 2 de 7 pagos llegaron a tiempo; con corte a las 12:00, 6 de 11. Las dos cadenas más lentas (C1, C4) son las de los cofirmantes que más elogiaron la prueba; el más rápido (C2) fue el más escéptico, y su único rechazo marcó una nota de crédito sin descontar en un pago que salió igual.
- **Resultado:** `inconclusive`. Con los rechazos excluidos hay 29 pagos, menos que el mínimo de 30 del diseño. Contando las filas (30), el 72,4% queda por debajo del umbral, en la franja de `change`.
- **Decisión:** ninguna sobre la alternativa: es un ensayo. Según la regla, una corrida real con este resultado se extendería una semana.

**Qué corregir antes de la corrida real:**
1. Aclarar en el diseño si los rechazos cuentan para el mínimo de 30 pagos (el diseño y el guion dejan lugar a dos lecturas).
2. Verificar en el reclutamiento la cantidad de sucursales (C3 tenía 5).
3. Reclutar 5 cadenas en lugar de 4 y hacer un control con administración al segundo día, para que un abandono como el de C4 no deje la corrida bajo el mínimo.
4. Arreglar el botón de WhatsApp en iPhone, o mostrar el id del pago en la página para que la respuesta a mano lo incluya (C3-01 llegó sin id).
5. Pedir la hora del pago real en el mismo momento del aviso, no al final del día (faltó en 3 pagos).

## Decisión

Pendiente de la corrida real. El ensayo sintético no decide sobre A1.
