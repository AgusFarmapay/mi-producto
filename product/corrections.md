# Correcciones

## 2026-12-19
- **Artifact:** product/solutions/2026-12-19-1622-aprobacion-conjunta-fuera-de-plataforma.md
- **AI proposed:** A2, delegación con usuario propio: la única alternativa que ataca a la vez el corte horario de la droguería y la credencial compartida sin agregar un paso que bloquee el pago; A1 (multifirma) podía empeorar el corte.
- **Human decided:** A1, multifirma N de M en el portal y la app, para testear.
- **Why:** es lo que piden las grandes cadenas.

## 2026-12-20
- **Artifact:** product/specs/2026-12-20-1650-multifirma-n-de-m.md (sobre product/tests/2026-12-19-1637-aprobacion-conjunta-fuera-de-plataforma.md, T1)
- **AI proposed:** aplicar la regla de decisión de T1: con 72,4% antes del corte (umbral 80%), `change`: multifirma solo para pagos grandes o que no son a droguería, con su propio test.
- **Human decided:** especificar A1 tal como se testeó, con los pagos a droguería incluidos, tratando el ensayo sintético como real para este proyecto de prueba.
- **Why:** lo piden así las cadenas.
