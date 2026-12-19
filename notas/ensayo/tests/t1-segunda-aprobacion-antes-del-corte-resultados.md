---
source: synthetic
test: T1
test_type: wizard-of-oz
belief: "En las cadenas, cuando un pago a droguería exige N de M, el último firmante aprueba antes del corte horario en la mayoría de los pagos."
signal: "porcentaje de pagos a droguería en los que el cofirmante aprueba antes del corte, sobre un mínimo de 30 pagos en al menos 3 cadenas. Umbral: 80% o más."
dates: 2027-02-22 a 2027-03-05
planned: 4 cadenas, mínimo 30 pagos
ran: 4 cadenas (una dejó de enviar pagos desde el 2027-02-26), 30 pagos registrados
---

# Resultados de T1: segunda aprobación antes del corte

## Registros

| pago_id | participante | rol y empresa | cadena | droguería | hora_listo | hora_envio_enlace | horario_corte | hora_respuesta | respuesta | comentario | hora_pago_real | antes_del_corte | demora_operador_mayor_10_min | procedencia | cita | notas del observador |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| C1-01 | Esteban Lucero | Socio y cofirmante, Farmacias Río Dulce SA (8 suc.) | C1 | Droguería Andina | 2027-02-22 09:10 | 2027-02-22 09:14 | 12:00 | 2027-02-22 12:31 | Aprobar |  | 2027-02-22 10:05 |  | no | synthetic | "Está buenísimo, la verdad, es mucho más cómodo que la llamada. Los lunes estoy en la ruta, eso sí." | lunes |
| C1-02 | Esteban Lucero | Socio y cofirmante, Farmacias Río Dulce SA (8 suc.) | C1 | Droguería Norte | 2027-02-23 08:55 | 2027-02-23 09:01 | 13:00 | 2027-02-23 10:20 | Aprobar |  | 2027-02-23 09:40 |  | no | synthetic |  |  |
| C1-03 | Esteban Lucero | Socio y cofirmante, Farmacias Río Dulce SA (8 suc.) | C1 | Droguería Andina | 2027-02-25 09:30 | 2027-02-25 09:52 | 12:00 | 2027-02-25 11:05 | Aprobar |  | 2027-02-25 10:30 |  | sí | synthetic |  | operador tardó 22 min en enviar (estaba con C2) |
| C1-04 | Esteban Lucero | Socio y cofirmante, Farmacias Río Dulce SA (8 suc.) | C1 | Droguería Andina | 2027-02-26 09:05 | 2027-02-26 09:09 | 12:00 | 2027-02-26 15:40 | Aprobar | perdón, recién lo veo | 2027-02-26 09:50 |  | no | synthetic |  | viernes. Anotado como llegó, después del corte |
| C1-05 | Esteban Lucero | Socio y cofirmante, Farmacias Río Dulce SA (8 suc.) | C1 | Droguería Andina | 2027-03-01 09:20 | 2027-03-01 09:24 | 12:00 | 2027-03-01 12:02 | Aprobar |  | 2027-03-01 10:10 |  | no | synthetic |  | el texto del mensaje decía (11:59) |
| C1-06 | Esteban Lucero | Socio y cofirmante, Farmacias Río Dulce SA (8 suc.) | C1 | Droguería Norte | 2027-03-02 10:10 | 2027-03-02 10:13 | 13:00 | 2027-03-02 11:48 | Aprobar |  |  |  | no | synthetic |  |  |
| C1-07 | Esteban Lucero | Socio y cofirmante, Farmacias Río Dulce SA (8 suc.) | C1 | Droguería Andina | 2027-03-03 09:00 | 2027-03-03 09:05 | 12:00 | 2027-03-03 09:40 | Aprobar |  | 2027-03-03 09:55 |  | no | synthetic |  |  |
| C1-08 | Esteban Lucero | Socio y cofirmante, Farmacias Río Dulce SA (8 suc.) | C1 | Droguería Norte | 2027-03-04 09:45 | 2027-03-04 09:49 | 13:00 | 2027-03-04 12:10 | Aprobar |  | 2027-03-04 10:30 |  | no | synthetic |  |  |
| C1-09 | Esteban Lucero | Socio y cofirmante, Farmacias Río Dulce SA (8 suc.) | C1 | Droguería Andina | 2027-03-05 09:15 | 2027-03-05 09:18 | 12:00 |  | Sin respuesta |  | 2027-03-05 10:00 |  | no | synthetic |  | viernes. Respondió el lunes 8, fuera del período |
| C2-01 | Javier Ocampo | Director financiero y cofirmante, Grupo Farmacéutico Delta SA (12 suc.) | C2 | Droguería del Plata | 2027-02-22 08:40 | 2027-02-22 08:44 | 13:00 | 2027-02-22 09:02 | Aprobar |  | 2027-02-22 09:30 |  | no | synthetic | "No me gusta aprobar desde el celular, pero si tengo el detalle lo hago en un minuto y me olvido." |  |
| C2-02 | Javier Ocampo | Director financiero y cofirmante, Grupo Farmacéutico Delta SA (12 suc.) | C2 | Farmacéutica Oeste | 2027-02-22 10:05 | 2027-02-22 10:08 | 11:00 | 2027-02-22 10:21 | Aprobar |  | 2027-02-22 10:40 |  | no | synthetic |  | segundo pago del día |
| C2-03 | Javier Ocampo | Director financiero y cofirmante, Grupo Farmacéutico Delta SA (12 suc.) | C2 | Droguería del Plata | 2027-02-23 08:50 | 2027-02-23 08:53 | 13:00 | 2027-02-23 09:15 | Aprobar |  | 2027-02-23 09:35 |  | no | synthetic |  |  |
| C2-04 | Javier Ocampo | Director financiero y cofirmante, Grupo Farmacéutico Delta SA (12 suc.) | C2 | Farmacéutica Oeste | 2027-02-24 09:10 | 2027-02-24 09:13 | 11:00 | 2027-02-24 09:31 | Aprobar |  | 2027-02-24 09:50 |  | no | synthetic |  |  |
| C2-05 | Javier Ocampo | Director financiero y cofirmante, Grupo Farmacéutico Delta SA (12 suc.) | C2 | Droguería del Plata | 2027-02-25 08:35 | 2027-02-25 08:39 | 13:00 | 2027-02-25 08:58 | Rechazar | falta la nota de crédito de la 4410 | 2027-02-25 09:20 |  | no | synthetic |  | el pago real salió igual, con la NC sin descontar |
| C2-06 | Javier Ocampo | Director financiero y cofirmante, Grupo Farmacéutico Delta SA (12 suc.) | C2 | Droguería del Plata | 2027-02-26 08:45 | 2027-02-26 08:47 | 13:00 | 2027-02-26 10:03 | Aprobar |  | 2027-02-26 09:10 |  | no | synthetic |  |  |
| C2-07 | Javier Ocampo | Director financiero y cofirmante, Grupo Farmacéutico Delta SA (12 suc.) | C2 | Droguería del Plata | 2027-03-01 08:30 | 2027-03-01 08:52 | 13:00 | 2027-03-01 09:20 | Aprobar |  | 2027-03-01 09:05 |  | sí | synthetic |  | operador tardó 22 min |
| C2-08 | Javier Ocampo | Director financiero y cofirmante, Grupo Farmacéutico Delta SA (12 suc.) | C2 | Farmacéutica Oeste | 2027-03-02 09:40 | 2027-03-02 09:44 | 11:00 | 2027-03-02 10:58 | Aprobar |  | 2027-03-02 10:15 |  | no | synthetic |  |  |
| C2-09 | Javier Ocampo | Director financiero y cofirmante, Grupo Farmacéutico Delta SA (12 suc.) | C2 | Droguería del Plata | 2027-03-03 08:40 | 2027-03-03 08:43 | 13:00 | 2027-03-03 09:05 | Aprobar |  | 2027-03-03 09:25 |  | no | synthetic |  |  |
| C2-10 | Javier Ocampo | Director financiero y cofirmante, Grupo Farmacéutico Delta SA (12 suc.) | C2 | Droguería del Plata | 2027-03-04 08:50 | 2027-03-04 08:55 | 13:00 | 2027-03-04 12:40 | Aprobar |  |  |  | no | synthetic |  | en reunión de directorio toda la mañana |
| C2-11 | Javier Ocampo | Director financiero y cofirmante, Grupo Farmacéutico Delta SA (12 suc.) | C2 | Farmacéutica Oeste | 2027-03-05 10:20 | 2027-03-05 10:24 | 11:00 | 2027-03-05 11:15 | Aprobar |  | 2027-03-05 10:45 |  | no | synthetic |  | viernes |
| C3-01 | Inés Barreto | Socia y cofirmante, Farmacias Patagonia Sur SRL (5 suc.) | C3 | Droguería Andina | 2027-02-23 09:00 | 2027-02-23 09:03 | 12:00 | 2027-02-23 09:50 | Aprobar |  | 2027-02-23 09:30 |  | no | synthetic | "A mí no me abría el WhatsApp desde el botón, así que te contestaba a mano." | respondió escribiendo "aprobado", sin id |
| C3-02 | Inés Barreto | Socia y cofirmante, Farmacias Patagonia Sur SRL (5 suc.) | C3 | Droguería Andina | 2027-02-25 09:10 | 2027-02-25 09:14 | 12:00 | 2027-02-25 10:30 | Aprobar |  | 2027-02-25 09:45 |  | no | synthetic |  | a mano |
| C3-03 | Inés Barreto | Socia y cofirmante, Farmacias Patagonia Sur SRL (5 suc.) | C3 | Droguería Sur | 2027-02-26 10:30 | 2027-02-26 10:33 | 14:00 | 2027-02-26 13:10 | Aprobar |  | 2027-02-26 11:00 |  | no | synthetic |  |  |
| C3-04 | Inés Barreto | Socia y cofirmante, Farmacias Patagonia Sur SRL (5 suc.) | C3 | Droguería Andina | 2027-03-01 09:05 | 2027-03-01 09:08 | 12:00 | 2027-03-01 11:20 | Aprobar |  | 2027-03-01 09:40 |  | no | synthetic |  |  |
| C3-05 | Inés Barreto | Socia y cofirmante, Farmacias Patagonia Sur SRL (5 suc.) | C3 | Droguería Sur | 2027-03-02 11:00 | 2027-03-02 11:03 | 14:00 | 2027-03-02 12:15 | Aprobar |  |  |  | no | synthetic |  |  |
| C3-06 | Inés Barreto | Socia y cofirmante, Farmacias Patagonia Sur SRL (5 suc.) | C3 | Droguería Andina | 2027-03-03 09:20 | 2027-03-03 09:24 | 12:00 | 2027-03-03 11:59 | Aprobar |  | 2027-03-03 09:50 |  | no | synthetic |  | a mano |
| C3-07 | Inés Barreto | Socia y cofirmante, Farmacias Patagonia Sur SRL (5 suc.) | C3 | Droguería Andina | 2027-03-05 09:00 | 2027-03-05 09:04 | 12:00 | 2027-03-05 12:25 | Aprobar | estaba en el banco | 2027-03-05 09:35 |  | no | synthetic |  | viernes |
| C4-01 | Raúl Peralta | Socio y cofirmante, Farmacias Sol de Mayo SA (15 suc.) | C4 | Droguería del Plata | 2027-02-22 09:00 | 2027-02-22 09:05 | 13:00 | 2027-02-22 10:10 | Aprobar | genial esto | 2027-02-22 09:30 |  | no | synthetic | "Me encantó la idea, de verdad. Después dejaron de llegar los enlaces y no supe más nada." |  |
| C4-02 | Raúl Peralta | Socio y cofirmante, Farmacias Sol de Mayo SA (15 suc.) | C4 | Droguería del Plata | 2027-02-24 09:30 | 2027-02-24 09:35 | 13:00 | 2027-02-24 13:40 | Aprobar |  | 2027-02-24 10:00 |  | no | synthetic |  |  |
| C4-03 | Raúl Peralta | Socio y cofirmante, Farmacias Sol de Mayo SA (15 suc.) | C4 | Droguería del Plata | 2027-02-26 08:50 | 2027-02-26 08:55 | 13:00 |  | Sin respuesta |  | 2027-02-26 09:20 |  | no | synthetic |  | viernes. Último aviso de administración de C4 |

## Notas de la ejecución

- C4: administración dejó de avisar los pagos después del 2027-02-26; el titular siguió pagando en el portal. No se retomó en la segunda semana.
- C3 tiene 5 sucursales, no 6: en la encuesta el titular contó una sexta que abre en abril. Se detectó en la charla de cierre.
- A Inés Barreto (C3) el botón no le abría WhatsApp en su iPhone; desde el 2027-02-23 respondió escribiendo a mano, como prevé el guion. En C3-01 la respuesta no traía el id; el operador la asignó por la hora.
- El operador superó los 10 minutos de envío dos veces (C1-03 y C2-07).
- Falta la hora del pago real en C1-06, C2-10 y C3-05: administración no la pasó.
- La charla de cierre se hizo con los cuatro cofirmantes; la de Raúl Peralta duró 6 minutos.
- La columna `antes_del_corte` no se completó durante la prueba.
