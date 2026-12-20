# Esquema de firmas y App para titulares en Farmapay

mode: existing · commercial

Portal donde las farmacias operan y aprueban transferencias. Hoy aprueba un solo titular, aunque la sociedad tenga firma conjunta. La próxima apuesta es dar un esquema de aprobación con múltiples firmantes, más seguro y trazable, y una app como canal alternativo que evite la coordinación manual. Todo sin duplicar procesos de alta ni agregar fricción a quienes prefieren el portal.

## Para quién

Farmacias personas jurídicas con esquema de firmas, en especial las grandes cadenas con firma conjunta: el representante legal que hoy aprueba y los demás firmantes, que hoy quedan fuera de la plataforma.

## Lo que sabemos

- 3693 farmacias aprobadas — bases de datos y reportes de onboarding
- 25% (≈923) son personas jurídicas con esquema de firmas — bases de datos y reportes de onboarding
- Hoy aprueba un solo titular, el representante legal de la razón social — funcionamiento actual del portal
- La firma conjunta es exigencia de una norma del BCRA y de auditorías internas y externas — informado por el equipo; falta citar la norma
- El titular consulta a los demás firmantes por fuera de la plataforma antes de aprobar — reuniones y confirmaciones de las farmacias

## Creencias no verificadas

Ordenadas por impacto × incertidumbre. La primera es la próxima a atacar.

1. [opportunity: aprobacion-conjunta-fuera-de-plataforma] [value] La mayoría de las farmacias con firma conjunta tuvo, en los últimos 6 meses, al menos una operación demorada por no poder ubicar a un firmante o una observación de auditoría por falta de evidencia de la decisión conjunta.
2. [product] [value] Los firmantes coordinan por teléfono porque no tienen otro canal, no porque necesiten conversar la decisión: con la app, la mayoría aprobaría sin llamarse.
3. [product] [viability] Mientras no exista el multifirma, las farmacias con firma conjunta reciben observaciones de sus auditorías que las llevan a limitar su operación en Farmapay o a considerar irse.
4. [product] [value] La necesidad va más allá de las grandes cadenas: además de ese ≈20% de las personas jurídicas (≈185, estimación; señal informal de charlas entre ejecutivos comerciales y gerencias, sin pedido formal), buena parte de las otras ≈738 usa firma conjunta y adoptaría el multifirma.
5. [product] [viability] Se ofrece sin costo y se paga con retención y volumen: las grandes cadenas que lo pidieron operarían más, o dejarían de considerar irse.
6. [product] [value] Una parte relevante de los firmantes va a seguir prefiriendo el portal aunque exista la app, así que ambos canales tienen que convivir.
7. [feature: multifirma-n-de-m] [value] En las cadenas, cuando un pago a droguería exige N de M, el último firmante aprueba antes del corte horario en la mayoría de los pagos.
8. [feature: multifirma-n-de-m] [viability] Las cadenas que pidieron el multifirma lo activan y pasan a Farmapay pagos que hoy salen por el banco con firma conjunta.
9. [feature: multifirma-n-de-m] [feasibility] El esquema N de M y la app pueden convivir con el token/OTP actual, sin modificarlo y sin duplicar el alta.
10. [feature: multifirma-n-de-m] [usability] Los firmantes con alfabetización técnica baja, como Rubén Quiroga, pueden aprobar desde el portal o la app sin ayuda.
