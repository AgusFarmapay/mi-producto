---
source: synthetic
corpus: notas/ensayo/datos/feedback-real.csv
metrics-analysis: none
period: 2027-03-15 to 2027-04-30
---

# Análisis de feedback: Multifirma N de M en el portal y la app

Spec: product/specs/2026-12-20-1650-multifirma-n-de-m.md. El corpus es sintético (generado para practicar), aunque el nombre del archivo diga "real": no es evidencia sobre el segmento y no anota ninguna creencia. No hay análisis de métricas, porque el nivel 1 no se reveló; el feedback se analiza solo. El conteo se hizo con código: product/insights/2026-12-20-1834-feedback-multifirma-n-de-m.py.

## Corpus

- **120 entradas**, del 2027-03-15 al 2027-04-30: 70 comentarios in-app (58%), 25 tickets, 9 reseñas, 9 notas de Customer Success, 7 menciones en redes.
- **Fuera de alcance: 14** (acreditaciones, comisiones, liquidaciones, acceso al portal, prospectos en redes). Quedan **106 en alcance**. Una entrada puede contar en dos temas.
- **Sesgo:** los comentarios in-app son más de la mitad del corpus, así que los temas se inclinan hacia los cofirmantes que usan la función a diario y vieron la encuesta. Los tickets sobrerrepresentan a los más trabados (administración); las notas de CS, a titulares y compliance, que deciden la compra más que usar la función. Quien abandonó en silencio no aparece en ninguna fuente.
- **Hitos que aparecen en el corpus:** el nivel 2 (estado de firmas y aviso de 60 minutos) aparece desde el 2027-04-05; la versión 2.3 de la app para Android, desde el 2027-04-12.

## Temas

### F1. Las notificaciones llegan tarde o no llegan
- **Entradas:** 26 (25%) · **Fuentes:** comentario in-app 19, ticket 3, nota CS 2, reseña 1, redes 1 · **Segmentos:** cofirmantes 20, administración 3, titulares 2; seis cuentas
- **Parte de la función:** notificación del pago pendiente de firma
- **Tipo:** complaint (y bug desde la versión 2.3)
- **Severidad:** alta: frecuente, y cada caso es un pago que puede perder el corte; en una cuenta terminó en abandono (F8)
- **Tendencia:** growing: 9 entradas antes del 2027-04-05, 15 desde el 2027-04-12, con la versión 2.3 en Android. Desde el 2027-04-19, 4 comentarios dicen que volvieron a llegar.
- > "La notificación me llegó 40 minutos después. Con el corte a las 12 no da"
- > "Notificaciones dejaron de llegar desde la versión 2.3 | Desde ayer ningún cofirmante recibe las notificaciones en Android. Javier y Matías tienen la 2.3. En iPhone sí llegan"

### F2. Elogios a aprobar desde el celular con el detalle
- **Entradas:** 23 (22%) · **Fuentes:** comentario in-app 18, reseña 5 · **Segmentos:** cofirmantes 17, administración 5, titular 1
- **Parte de la función:** pantalla de aprobación (detalle, pago anterior, rechazo con comentario) y estado de firmas
- **Tipo:** praise (4 con un pedido adentro: notas de crédito, historial, filtrar, tablet)
- **Severidad:** n/a
- **Tendencia:** stable
- > "Genial poder hacerlo desde el celu"
- > "Por fin mi socio firma desde su celular y yo dejo de perseguirlo. Ojalá agreguen un historial más fácil de buscar"

### F3. Pide el código OTP en cada aprobación desde el celular
- **Entradas:** 21 (20%) · **Fuentes:** comentario in-app 17, reseña 2, nota CS 1, redes 1 · **Segmentos:** cofirmantes 19; concentrado en Sol de Mayo (9) y Delta (5)
- **Parte de la función:** acceso a la aprobación (sesión y token/OTP)
- **Tipo:** complaint
- **Severidad:** media: muy frecuente y molesta; algunos aprueban más tarde o desde la computadora, y un cofirmante pidió volver a la llamada
- **Tendencia:** stable (11 en las primeras tres semanas, 10 en las últimas tres)
- > "Entre paciente y paciente no tengo tiempo de poner usuario, clave y el codigo. Para eso que me llamen"
- > "El titular comenta que dos de sus cofirmantes se quejan de tener que poner el OTP en cada aprobación y que uno ya le pidió volver a la llamada. Lo plantea como un riesgo para seguir con el esquema."

### F4. Pedido de exportar el registro de aprobaciones
- **Entradas:** 12 (11%) · **Fuentes:** comentario in-app 5, ticket 3, nota CS 3, reseña 1 · **Segmentos:** compliance 6, titulares 5, cofirmante 1
- **Parte de la función:** exportación del registro (nivel 3, todavía no revelado)
- **Tipo:** request
- **Severidad:** media: no bloquea el uso diario, pero sin el registro la auditoría sigue pidiendo evidencia por fuera; las notas de CS lo traen como pedido del comprador para junio
- **Tendencia:** stable
- > "Reunión con Mónica Etchegaray (compliance). Comenta que el multifirma resuelve la observación de la auditoría pero que sin un reporte exportable no puede mostrarlo al auditor."
- > "Lo pide el director financiero, no los usuarios del portal."

### F5. El aviso de 60 minutos llega mal
- **Entradas:** 11 (10%) · **Fuentes:** comentario in-app 5, ticket 4, nota CS 2 · **Segmentos:** administración 9
- **Parte de la función:** aviso de 60 minutos antes del corte (nivel 2)
- **Tipo:** bug
- **Severidad:** media: llega con el pago ya aprobado, con el corte de otra droguería o a la persona equivocada, y confunde a los cofirmantes sobre si su firma quedó registrada
- **Tendencia:** new: aparece desde el 2027-04-05, con el nivel 2
- > "Me llegó el aviso de que faltaba mi firma pero ya había firmado hace 10 minutos"
- > "El aviso de 60 min llega a las 11 aunque el corte sea a las 13. Parece que toma el corte de otra droguería"

### F6. El horario de corte no se puede cargar como es
- **Entradas:** 7 (7%) · **Fuentes:** ticket 6, redes 1 · **Segmentos:** administración 4, titulares 2
- **Parte de la función:** configuración del horario de corte por droguería
- **Tipo:** request (con efecto de bug: pagos marcados "fuera de corte" que no lo están)
- **Severidad:** media
- **Tendencia:** stable
- > "La droguería Andina los viernes corta a las 11 y el resto de la semana a las 12. El campo me deja un solo horario por droguería."
- > "Oeste cambió el corte a las 10:30 y el esquema no me deja poner horarios con media hora, solo horas en punto"

### F7. Un pago rechazado reaparece duplicado con la firma anterior
- **Entradas:** 5 (5%) · **Fuentes:** ticket 4, nota CS 1 · **Segmentos:** administración 5; tres cuentas
- **Parte de la función:** rechazo y reenvío del pago
- **Tipo:** bug
- **Severidad:** alta: poco frecuente pero bloqueante: un pago puede salir dos veces y figura aprobado por alguien que no lo vio
- **Tendencia:** stable
- > "Ahora aparecen dos pagos, el viejo y el nuevo, y el viejo figura con la firma de Javier aprobada. Casi sale dos veces, lo frené llamando al titular"
- > "Pide prioridad: dice que con plata no se pueden tener estos errores."

### F8. Una cuenta abandona el esquema
- **Entradas:** 4 (4%) · **Fuentes:** comentario in-app 2, ticket 1, nota CS 1 · **Segmentos:** las cuatro de Farmacias Cuyanas SA
- **Parte de la función:** el esquema en su conjunto
- **Tipo:** complaint
- **Severidad:** alta: es la salida que el plan de exposición define como criterio para frenar
- **Tendencia:** new: todas desde el 2027-04-12, después de que dejaron de llegar las notificaciones (F1)
- > "Llamado del titular. Comenta que desde la actualización el doctor Pizarro no recibe avisos y que perdieron dos descuentos de Andina esta semana. Pregunta si pueden desactivar el esquema hasta que se arregle."
- > "Volvimos a la llamada"

## Contra las hipótesis de métricas

No hay análisis de métricas: el nivel 1 no se reveló. Contra la hipótesis de la spec y el plan de exposición, el feedback dice:

- **Llegar antes del corte (creencia 7):** F1 (26) y F3 (21) son las dos causas que los propios usuarios dan para firmar tarde: no se enteran a tiempo, o entrar a firmar les cuesta.
- **"Las cadenas desactivan el esquema" (criterio para frenar del nivel 1):** F8 muestra una cuenta que lo hizo, después de la versión 2.3. El resto de las cuentas no habla de abandonar, pero quien abandona en silencio no escribe: esto se ve en las métricas, no en el feedback.
- **"Vuelven a compartir el código":** ninguna entrada habla de eso.
- **Tema que no está en la spec ni en el plan:** F3, el OTP en cada aprobación. La spec dejó el token/OTP fuera de alcance ("no cambia el token/OTP actual"), y es el tercer tema más grande.

## Señales débiles

- Ver el saldo de la cuenta antes de aprobar: "Bien, aunque me gustaria ver el saldo de la cuenta antes de aprobar"
- Un firmante dado de baja sigue recibiendo avisos: "Sacamos a un firmante del esquema la semana pasada y sigue recibiendo los avisos de pagos pendientes en su celular"
- Aprobar en lote: "Me gustaría aprobar los 3 pagos de la mañana juntos y no uno por uno"
- Usarlo en la tablet: "Que se pueda usar en la tablet también"
