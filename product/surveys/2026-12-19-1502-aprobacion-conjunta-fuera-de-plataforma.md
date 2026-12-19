# Encuesta: Aprobación conjunta fuera de la plataforma

- **Oportunidad:** product/opportunities/2026-11-01-1823-aprobacion-conjunta-fuera-de-plataforma.md
- **Objetivos de aprendizaje:**
  - **O1 — Costo del problema (creencia 1):** cuántas farmacias con firma conjunta tuvieron, en los últimos 6 meses, una demora por no ubicar a un firmante o una observación de auditoría por falta de evidencia de la decisión conjunta. Decide si se avanza a /explore-solutions o se descarta la oportunidad.
  - **O2 — Alcance (creencia 4):** cuántas de las personas jurídicas exigen firma conjunta, y de qué tamaño son. Decide el tamaño del segmento y si conviene limitarlo a las grandes cadenas. Es un respaldo: la consulta a las bases de onboarding todavía no se hizo.
- **Respondentes:** titulares (representantes legales) de las ≈923 personas jurídicas con esquema de firmas que operan en Farmapay. Screening: sociedad registrada como persona jurídica; rol vinculado a los pagos.
- **Duración estimada:** 11 preguntas, ~4 min.

## Screening

S1. ¿Cómo está registrada la farmacia en Farmapay? [opción única]
   - Como sociedad (SRL, SA u otra)
   - Como persona física
   - No sé
   → descalificar si "Como persona física"

S2. ¿Cuál es tu rol en la farmacia? [opción única]
   - Titular o representante legal que aprueba en Farmapay
   - Socio o firmante sin usuario en Farmapay
   - Administración o tesorería (preparo los pagos)
   - Otro
   → descalificar si "Otro"

## Preguntas

Q1. Según el estatuto o los poderes, ¿cuántas personas pueden firmar para aprobar pagos de la sociedad? [opción única]
   - Una
   - Dos
   - Tres o más
   - No sé
   > Objetivo: O2

Q2. ¿Cómo tienen que aprobarse los pagos? [opción única; solo si Q1 = Dos o Tres o más]
   - Cualquiera de los firmantes puede aprobar solo (firma indistinta)
   - Se necesita la firma de dos o más (firma conjunta)
   - Depende del monto o del tipo de pago
   - No sé
   > Objetivo: O2. Quienes respondan "Una" en Q1 o "firma indistinta" en Q2 saltan a Q9.

Q3. En los últimos 6 meses, ¿cuántas veces tuvieron que postergar la aprobación de un pago en Farmapay porque no lograban ubicar a otro firmante? [opción única]
   - Ninguna
   - 1 o 2
   - 3 a 5
   - 6 o más
   - No sé
   > Objetivo: O1

Q4. ¿Alguna de esas demoras tuvo alguna de estas consecuencias? [opción múltiple; solo si Q3 ≥ 1 o 2]
   - Recargo o interés
   - Pérdida de un descuento o condición con la droguería
   - Reclamo de un proveedor
   - Vencimiento de un préstamo, seguro u otro pago
   - Ninguna
   - Otra: ___
   > Objetivo: O1

Q5. En los últimos 6 meses, ¿alguna auditoría revisó los pagos o las facultades de firma de la sociedad? [opción única]
   - Sí, una interna
   - Sí, una externa
   - Sí, las dos
   - No
   - No sé
   > Objetivo: O1

Q6. En esa auditoría, ¿hubo alguna observación porque no se pudo demostrar que los firmantes aprobaron en conjunto pagos hechos en Farmapay? [opción única; solo si Q5 = Sí]
   - Sí
   - No
   - No sé
   > Objetivo: O1

Q7. Hoy, ¿cómo queda registro de que los otros firmantes estuvieron de acuerdo con un pago? [opción múltiple]
   - No queda registro
   - Un mensaje de WhatsApp o un mail
   - Una planilla o un acta
   - Una firma en papel
   - Otro: ___
   > Objetivo: O1 (falta de evidencia de la decisión conjunta)

Q8. Pensá en la última vez que un pago necesitó la conformidad de otro firmante. ¿Qué fue lo más difícil? [abierta, opcional]
   > Objetivo: O1

Q9. ¿Cuántas sucursales tiene la sociedad? [opción única]
   - 1
   - 2 a 5
   - 6 a 14
   - 15 o más
   > Objetivo: O2 (corte por tamaño: cadenas vs. resto)

## Screening + opt-in (reclutamiento para entrevistas)

R1. ¿Participás vos en las aprobaciones, ya sea aprobando o dando la conformidad? [sí / no]
   → no es candidato si "no", o si respondió "Una" en Q1 o "firma indistinta" en Q2

R2. ¿Aceptarías una charla de 30 minutos sobre este tema? [sí / no]

R3. Si respondiste que sí, ¿cómo te contactamos? [abierta, opcional]

## Distribución

| Canal | A quién llega | Alcance aprox. | Link |
|---|---|---|---|
| Mail a titulares PJ | Titulares de las ≈923 personas jurídicas. Sobrerrepresenta a quienes leen los mails de Farmapay | ≈923 (si todas tienen mail cargado) | link-mail |
| Aviso en el portal al aprobar | Titulares activos. Sobrerrepresenta a quienes operan seguido; subrepresenta a quienes limitaron su operación o se fueron | desconocido | link-portal |

- **n objetivo:** 30 en total. El corte cadenas vs. resto queda como direccional.
- **Primera revisión:** 2027-01-15. Conviene enviarla después del 5 de enero: las fiestas y enero frenan las respuestas.
- **Cierre:** abierta hasta el n objetivo.

**Límites conocidos antes de publicar**

- Las preguntas de costo (Q3–Q8) solo las responden quienes tienen firma conjunta, y no se sabe cuántas son. Con 30 respuestas en total, O1 puede quedar con menos de 30: en ese caso, se lee como direccional.
- Los dos canales son propios y ninguno llega a las farmacias que limitaron su operación o se fueron. Una cifra baja de demoras u observaciones puede ser sesgo de la muestra, no ausencia del problema.
