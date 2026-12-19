---
created: 2026-12-19 16:22
opportunity: aprobacion-conjunta-fuera-de-plataforma
status: chosen
chosen: multifirma-n-de-m
tests: product/tests/2026-12-19-1637-aprobacion-conjunta-fuera-de-plataforma.md
---

# Soluciones para: Aprobación conjunta fuera de la plataforma

## Qué dice la evidencia ahora

- **Creencia 1** (la mayoría sufrió demoras u observaciones): prometedora solo para las cadenas. Encuesta: 8 de 9 cadenas con firma conjunta tuvieron demoras, contra 3 de 14 sociedades chicas (survey, synthetic, product/insights/2026-12-19-1552-aprobacion-conjunta-fuera-de-plataforma.md). Entrevistas: descuentos perdidos con la droguería (synthetic, product/insights/2026-12-19-1613-entrevistas-aprobacion-conjunta.md).
- **Creencia 3** (las auditorías llevan a limitar u irse): debilitada. 7 de 9 casos se resolvieron con un acta o el auditor no mira Farmapay; solo una cadena limitó su operación (synthetic).
- **Creencia 4** (alcance): la firma conjunta es frecuente también en las chicas (14 de 24), pero ahí no duele (survey, synthetic).
- **Creencia 5** (sin costo, se paga con retención y volumen): abierta.
- **Hallazgo no buscado:** en 4 de 12 entrevistas, todas de cadenas, se comparte la credencial del titular para no frenar pagos (synthetic).

Todo lo que movió estas creencias es sintético. Las señales `real` siguen siendo las del brief: aprueba un solo titular y consulta a los demás por fuera de la plataforma.

## Línea de base: qué se hace hoy

El titular consulta por WhatsApp o por teléfono y aprueba solo (real, brief). Cuando no está, alguien de administración aprueba con su código o su token (synthetic, 4 de 12). Cuando el cofirmante no aparece, el pago espera y se pierde el descuento de la droguería (synthetic, 6 de 12). La evidencia de la decisión conjunta se arma después, con capturas de chat, carpetas impresas o un acta (synthetic). Los pagos grandes salen por el banco con firma conjunta, que funciona cuando hay días de margen (synthetic).

## Alternativas

### A1. Multifirma N de M en el portal y la app (`multifirma-n-de-m`)
El pago no sale hasta que aprueben N de los M firmantes del esquema, desde el portal o desde una app que reutiliza las credenciales y la validación de dispositivos del portal. Ataca la falta de evidencia y la consulta por fuera. Para Graciela Ferreyra y Martín Sosa (primary) y Carolina Méndez (tertiary). Reemplaza la llamada y la aprobación individual. Une las dos ideas candidatas del brief.

### A2. Delegación con usuario propio por monto o tipo de pago (`delegacion-usuario-propio`)
El titular delega en administración o tesorería, cada persona con su propio usuario, la aprobación de los pagos operativos (por ejemplo, a droguerías) hasta un monto; lo que supera el límite o es de otro tipo sigue en manos del titular. Ataca la espera de quien prepara el pago y la credencial compartida. Para Graciela Ferreyra (primary), la persona de administración o tesorería (falta en personas/) y Carolina Méndez (tertiary). Reemplaza el código pasado por WhatsApp y el token en el cajón.

### A3. Acta de delegación y guía para la auditoría (`acta-delegacion`)
Sin software: Farmapay ofrece un modelo de acta de directorio que delega los pagos operativos en el titular y una guía de qué evidencia mostrarle al auditor. Ataca la observación de auditoría. Para Carolina Méndez (tertiary) y Graciela Ferreyra (primary). Reemplaza el acta armada a mano después de la observación.

### A4. Conformidad registrada sin bloquear (`conformidad-registrada`)
Lo más chico que podría funcionar: el cofirmante recibe un enlace con el detalle del pago y marca su conformidad, que queda en un registro exportable. El pago no espera esa conformidad. Ataca la falta de evidencia y la firma a ciegas. Para Martín Sosa (primary) y Carolina Méndez (tertiary). Reemplaza las capturas de chat y las carpetas impresas.

## Comparación

| Alternativa | Deseable | Factible | Viable | Creencia más riesgosa |
|---|---|---|---|---|
| A1. Multifirma N de M | mixed: pain evidenced, relief not tested. Una compliance lo quiere para pagos grandes; tres entrevistadas de administración dicen que una doble firma que bloquea haría perder el corte (synthetic, insights 2026-12-19-1613) | to check with tech (el token/OTP actual no se puede modificar, brief) | mixed: podría recuperar pagos grandes que se fueron al banco (un caso, synthetic); la mayor parte del volumen no está en riesgo (synthetic) | En las cadenas, cuando un pago a droguería exige N de M, el último firmante aprueba antes del corte horario en la mayoría de los pagos |
| A2. Delegación con usuario propio | mixed: pain evidenced, relief not tested. Ataca la credencial compartida (4 de 12) y la espera de administración (6 de 12) (synthetic, insights 2026-12-19-1613) | to check with tech (usuarios adicionales sin duplicar el alta, brief) | mixed (assumption): baja el riesgo de que compliance limite Farmapay, como en la cadena de una entrevistada (synthetic) | Los titulares de cadenas delegan los pagos operativos en administración con usuario propio, y su compliance o su auditoría lo acepta con un acta de delegación |
| A3. Acta de delegación y guía | weak: solo ataca la auditoría, que no amenaza la retención, y dos titulares ya armaron su acta solas (synthetic) | strong (assumption: sin desarrollo; legal revisa el modelo) | weak (synthetic, insight 3) | Las farmacias observadas no resuelven el acta por su cuenta y adoptarían el modelo de Farmapay |
| A4. Conformidad registrada sin bloquear | mixed: pain evidenced, relief not tested. Reemplaza carpetas y capturas; un cofirmante pide ver el detalle para aprobar (synthetic) | to check with tech (enlace para quien no tiene usuario; restricción del OTP) | unknown | Compliance y los auditores de cadenas aceptan como evidencia una conformidad registrada que no bloquea el pago |

## Decisión

El usuario eligió **A1, multifirma N de M en el portal y la app**, para testear. **Difiere de la recomendación**, que era A2 (delegación con usuario propio): A2 era la única que atacaba a la vez el corte de la droguería y la credencial compartida sin agregar un paso que bloquee el pago. Motivo del usuario: es lo que piden las grandes cadenas. La diferencia quedó registrada en product/corrections.md.

Cambiaría la decisión: si el test muestra que el último firmante no llega al corte horario en la mayoría de los pagos (vuelve A2, o A1 solo para pagos grandes), o si las cadenas que lo piden no lo usarían para los pagos a droguería.

## A testear

- A1: "En las cadenas, cuando un pago a droguería exige N de M, el último firmante aprueba antes del corte horario en la mayoría de los pagos". Es la que la mata: si la segunda aprobación llega tarde, el multifirma hace perder descuentos y crédito con la droguería, las cadenas lo desactivan o vuelven a compartir el código, y el pedido de las cadenas no se traduce en uso. Se diseña en /design-solution-tests.

## Propuesta de valor: multifirma N de M en el portal y la app

- **Dolor que alivia:** la decisión conjunta ocurre por fuera, no deja evidencia y depende de ubicar a cada firmante (real, brief); el cofirmante aprueba a ciegas por teléfono (synthetic: "aprobar desde una app le parece una firma a ciegas", persona Martín Sosa; "Le dije que sí sin mirar nada", Ramiro Benítez); compliance arma la evidencia a mano (synthetic, Mónica Etchegaray).
- **Ganancia:** cada firmante aprueba desde su propio usuario, en el portal o en el celular, viendo el detalle del pago; la plataforma refleja el esquema de firmas de los estatutos y deja un registro exportable de quién aprobó y cuándo.
- **Reemplaza:** la llamada o el WhatsApp antes de aprobar, el código compartido y el acta armada después. Cambiarían porque hoy eso les cuesta horas de seguimiento, descuentos perdidos y observaciones de auditoría.
- **Deliberadamente no hace:** no cambia el token/OTP actual, no obliga a usar multifirma a las sociedades que aprueban con una sola firma, no duplica el proceso de alta y no le quita el portal a quien prefiere aprobar en la computadora.

## Creencias

- [opportunity: aprobacion-conjunta-fuera-de-plataforma] [value] La mayoría de las farmacias con firma conjunta tuvo, en los últimos 6 meses, al menos una operación demorada por no poder ubicar a un firmante o una observación de auditoría por falta de evidencia de la decisión conjunta.
- [product] [value] Los firmantes coordinan por teléfono porque no tienen otro canal, no porque necesiten conversar la decisión: con la app, la mayoría aprobaría sin llamarse.
- [product] [viability] Se ofrece sin costo y se paga con retención y volumen: las grandes cadenas que lo pidieron operarían más, o dejarían de considerar irse.
- [product] [value] Una parte relevante de los firmantes va a seguir prefiriendo el portal aunque exista la app, así que ambos canales tienen que convivir.
- [feature: multifirma-n-de-m] [value] En las cadenas, cuando un pago a droguería exige N de M, el último firmante aprueba antes del corte horario en la mayoría de los pagos. *(propuesta, pendiente de registro)*
- [feature: multifirma-n-de-m] [viability] Las cadenas que pidieron el multifirma lo activan y pasan a Farmapay pagos que hoy salen por el banco con firma conjunta. *(propuesta, pendiente de registro)*
- [feature: multifirma-n-de-m] [feasibility] El esquema N de M y la app pueden convivir con el token/OTP actual, sin modificarlo y sin duplicar el alta. *(propuesta, pendiente de registro)*

## Descartadas o en espera

- A2 (`delegacion-usuario-propio`): parked. Era la recomendación; queda como alternativa si el test de A1 muestra que el último firmante no llega al corte horario, o como complemento para los pagos operativos.
- A3 (`acta-delegacion`): discarded. Solo ataca la auditoría, que la evidencia sintética no muestra como amenaza de retención, y las farmacias ya arman su acta solas.
- A4 (`conformidad-registrada`): parked. Vuelve como complemento si compliance acepta una conformidad que no bloquea el pago.

## Resultado

{Lo agrega /analyze-solution-tests.}
