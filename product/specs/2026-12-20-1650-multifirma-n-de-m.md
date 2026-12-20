# Multifirma N de M en el portal y la app
created: 2026-12-20 16:50

## Problema

En las cadenas de farmacias con firma conjunta, solo el titular aprueba en Farmapay y la decisión con los demás firmantes ocurre por fuera: por teléfono o WhatsApp, sin evidencia y dependiendo de poder ubicar a cada persona (real, brief). Cuando el cofirmante no aparece, el pago se demora y se pierde el descuento de la droguería, o alguien aprueba con el código del titular. Cuando llega una auditoría, la evidencia se arma a mano con capturas y actas. Las grandes cadenas lo están pidiendo.

> Evidencia: "El reloj lo pone la droguería, no nosotros." Ramiro Benítez, product/insights/2026-12-19-1613-entrevistas-aprobacion-conjunta.md (synthetic)
> Evidencia: "Si hay doble firma pero los dos códigos los tiene la misma persona en un cajón, estamos igual que antes." Mónica Etchegaray, mismo archivo (synthetic)
> Evidencia: en la encuesta, 8 de 9 cadenas con firma conjunta tuvieron al menos una demora en 6 meses, contra 3 de 14 sociedades chicas. product/insights/2026-12-19-1552-aprobacion-conjunta-fuera-de-plataforma.md (survey, synthetic)

## Para quién

- **Martín Sosa** (primary): cofirmante sin usuario en Farmapay. Es quien cambia de comportamiento: deja de aprobar por teléfono, a ciegas, y aprueba con su propio usuario viendo el detalle.
- **Graciela Ferreyra** (primary): titular y representante legal de una cadena. Hoy carga sola con una decisión que es conjunta y persigue a su socio antes de cada pago importante.
- **Carolina Méndez** (tertiary): compliance de una cadena. Necesita demostrar quién aprobó cada pago sin reconstruirlo.
- **Administración o tesorería** (falta en personas/): prepara los pagos y es quien vive la espera hasta el corte.

## Recorrido del usuario

Recorrido de Martín Sosa, el cofirmante:

1. **Disparador:** administración arma el lote de la droguería a la mañana; el corte para el descuento es al mediodía.
2. El titular aprueba primero en el portal, como hoy. El pago queda pendiente de la segunda firma.
3. Martín recibe una notificación en el celular, esté en una reunión o en la calle.
4. Abre la app y ve el detalle: droguería, monto, facturas incluidas, monto del pago anterior a esa droguería y horario de corte.
5. Aprueba, o rechaza con un comentario si algo no cierra (por ejemplo, una nota de crédito sin descontar).
6. **Resultado:** el pago sale antes del corte sin una llamada, y queda registrado que Martín aprobó, con su usuario, a qué hora y desde qué canal. Si un auditor pregunta meses después, el registro ya está.

Los pasos 3 a 6 se apoyan en entrevistas sintéticas y en el ensayo de T1; el paso en que un pago espera la segunda firma antes de salir no fue observado con pagos reales.

## Historias críticas

### Configurar el esquema de firmas de la sociedad
Como Graciela Ferreyra, quiero cargar en Farmapay cuántas firmas exige el estatuto y quiénes pueden firmar, para que la plataforma refleje la firma conjunta de la sociedad.

Criterios de aceptación:
- [ ] El titular puede definir N (firmas requeridas) y M (firmantes habilitados) para su sociedad.
- [ ] Cada firmante habilitado tiene su propio usuario; no se puede habilitar a alguien sin usuario.
- [ ] No se puede guardar un esquema con N mayor que M.
- [ ] El titular puede cargar el horario de corte de cada droguería con la que opera; si una droguería no tiene horario cargado, la pantalla de aprobación lo indica.
- [ ] Sumar un firmante reutiliza el alta y el token/OTP actuales, sin un segundo proceso de alta.
- [ ] Una sociedad que no configura el esquema sigue aprobando con una sola firma, sin cambios.

Se apoya en: señal real del brief (aprueba un solo titular); creencia 9 (factibilidad).

### Aprobar un pago desde el celular viendo el detalle
Como Martín Sosa, quiero aprobar o rechazar desde el celular un pago que espera mi firma, viendo su detalle, para no tener que decir que sí por teléfono sin mirar nada.

Criterios de aceptación:
- [ ] Cuando un pago queda pendiente de su firma, Martín recibe una notificación.
- [ ] La pantalla muestra droguería, monto, facturas incluidas, monto del pago anterior a esa droguería y horario de corte.
- [ ] Puede aprobar o rechazar; al rechazar puede dejar un comentario.
- [ ] Un pago rechazado no sale, y quien lo preparó ve el rechazo con el comentario.
- [ ] La misma aprobación se puede hacer desde el portal, con el mismo resultado.

Se apoya en: product/insights/2026-12-19-1613-entrevistas-aprobacion-conjunta.md, insight 2 (synthetic); persona Martín Sosa ("una firma a ciegas"); T1 (C2-05: el rechazo marcó una nota de crédito sin descontar).

### Ver qué firma falta antes del corte
Como persona de administración, quiero ver qué firmas tiene y cuáles le faltan a un pago, y cuánto falta para el corte, para saber a quién avisar sin perseguir a todos.

Criterios de aceptación:
- [ ] Cada pago pendiente muestra quién aprobó, a qué hora, y quién falta.
- [ ] Muestra el horario de corte de la droguería y el tiempo que queda.
- [ ] Si faltan 60 minutos para el corte y el pago no tiene todas las firmas, quien lo preparó y el titular reciben un aviso.
- [ ] Si el corte pasa sin todas las firmas, el pago sigue pendiente y queda marcado como "fuera de corte".

Se apoya en: product/insights/2026-12-19-1613-entrevistas-aprobacion-conjunta.md, insight 2 (synthetic: "La mañana entera", Norma Ibarra).

### Exportar quién aprobó cada pago
Como Carolina Méndez, quiero exportar el registro de aprobaciones de un período, para mostrarle al auditor quién aprobó cada pago sin juntar capturas ni mails.

Criterios de aceptación:
- [ ] Se puede exportar, por rango de fechas, cada pago con sus firmantes, hora de cada aprobación o rechazo y canal (portal o app).
- [ ] El registro muestra el esquema de firmas vigente al momento de cada pago.
- [ ] Un pago aprobado con menos firmas que las del esquema no puede aparecer como aprobado.
- [ ] La exportación sale en un formato que se abre en una planilla.

Se apoya en: product/insights/2026-12-19-1613-entrevistas-aprobacion-conjunta.md, insights 1 y 3 (synthetic); persona Carolina Méndez.

## Hipótesis

Creemos que, en las cadenas con firma conjunta, los cofirmantes van a aprobar con su propio usuario los pagos a droguería antes del corte, porque tener el detalle en el celular reemplaza la llamada.
Estamos equivocados si, en la primera exposición, menos del 80% de los pagos a droguería recibe la última firma antes del corte, o si las cadenas desactivan el esquema o vuelven a compartir el código del titular.

## Alternativas consideradas

Explorado en: product/solutions/2026-12-19-1622-aprobacion-conjunta-fuera-de-plataforma.md
- Delegación con usuario propio por monto o tipo de pago (A2): parked. Era la recomendación; vuelve si el multifirma no llega al corte.
- Acta de delegación y guía para la auditoría (A3): discarded. Solo ataca la auditoría, que no amenaza la retención.
- Conformidad registrada sin bloquear (A4): parked. Vuelve como complemento si compliance la acepta.

## Testeado antes de la spec

Testeado en: product/tests/2026-12-19-1637-aprobacion-conjunta-fuera-de-plataforma.md
- T1 Segunda aprobación antes del corte: `inconclusive` (synthetic, ensayo, n=29 pagos en 4 cadenas) · creencia 7. El 72,4% llegó antes del corte, contra un umbral del 80%. La regla indicaba `change` (multifirma solo para pagos grandes o que no son a droguería); el usuario decidió especificar la versión testeada, con droguería incluida, y tratar el ensayo como real para este ejercicio. Registrado en product/corrections.md.
- La creencia más riesgosa sigue sin evidencia real: el resultado del ensayo no la confirma.

## Fuera de alcance

- No cambia el token/OTP actual.
- No obliga a usar el multifirma a las sociedades que aprueban con una sola firma.
- No le quita el portal a quien prefiere aprobar en la computadora.
- No incluye delegación por monto (A2) ni conformidades que no bloquean (A4).

## Supuestos

Referencias a product/overview.md:
- [opportunity: aprobacion-conjunta-fuera-de-plataforma] [value] La mayoría de las farmacias con firma conjunta tuvo, en los últimos 6 meses, al menos una operación demorada por no poder ubicar a un firmante o una observación de auditoría por falta de evidencia de la decisión conjunta.
- [product] [value] Los firmantes coordinan por teléfono porque no tienen otro canal, no porque necesiten conversar la decisión: con la app, la mayoría aprobaría sin llamarse.
- [product] [value] Una parte relevante de los firmantes va a seguir prefiriendo el portal aunque exista la app, así que ambos canales tienen que convivir.
- [product] [viability] Se ofrece sin costo y se paga con retención y volumen: las grandes cadenas que lo pidieron operarían más, o dejarían de considerar irse.
- [feature: multifirma-n-de-m] [value] En las cadenas, cuando un pago a droguería exige N de M, el último firmante aprueba antes del corte horario en la mayoría de los pagos.
- [feature: multifirma-n-de-m] [viability] Las cadenas que pidieron el multifirma lo activan y pasan a Farmapay pagos que hoy salen por el banco con firma conjunta.
- [feature: multifirma-n-de-m] [feasibility] El esquema N de M y la app pueden convivir con el token/OTP actual, sin modificarlo y sin duplicar el alta.
- [feature: multifirma-n-de-m] [usability] Los firmantes con alfabetización técnica baja, como Rubén Quiroga, pueden aprobar desde el portal o la app sin ayuda.
