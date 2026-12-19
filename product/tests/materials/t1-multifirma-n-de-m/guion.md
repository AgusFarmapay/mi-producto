# Guion del Wizard of Oz: T1, segunda aprobación antes del corte

Test: product/tests/2026-12-19-1637-aprobacion-conjunta-fuera-de-plataforma.md, T1 (`wizard-of-oz`)

**Qué tiene que hacer observable este material:** a qué hora aprueba el cofirmante cada pago a droguería, comparada con el corte de esa droguería. Lo ve el cofirmante (la página); lo registra quien hace de sistema (la planilla).

## Roles

- **Operador (quien hace de sistema):** una persona del equipo de Farmapay, con un WhatsApp de la prueba (un número propio, no personal). Arma y envía los enlaces, y registra todo en la planilla.
- **Administración de la cadena:** avisa al operador cada vez que un pago a droguería está listo.
- **Cofirmante:** recibe el enlace y responde.
- **Titular:** aprueba el pago real en el portal, como hoy. No espera al cofirmante.

## Antes de empezar (semana de reclutamiento)

1. Con cada cadena, por escrito: nombre y WhatsApp del cofirmante, nombre de quien prepara los pagos, droguerías con las que opera y **horario de corte de cada una**. El horario de corte de cada pago se copia de esta lista a la columna `horario_corte` de la planilla.
2. Confirmar con las tres personas que el botón no mueve plata y que el pago real sigue como siempre.
3. Publicar `pagina-aprobacion.html` en un hosting estático (por ejemplo, GitHub Pages) y probar un enlace de ejemplo desde un celular.

## Cada vez que un pago a droguería está listo

**Tiempo máximo del operador entre el aviso y el envío del enlace: 10 minutos.** Si se pasa, anotarlo en la planilla.

1. Administración le manda al operador: droguería, monto, números de factura y monto del pago anterior a esa droguería.
2. El operador anota en la planilla la **hora en que el pago estuvo listo** (la del mensaje de administración) y le asigna un id: `{cadena}-{número}`, por ejemplo `C1-07`.
3. Arma el enlace reemplazando los valores (sin puntos en los montos, facturas separadas por comas, `tel` = WhatsApp del operador con código de país):

   ```
   {URL de la página}?id=C1-07&drog=Droguería Andina&monto=42000000&fact=A-0003-00098811,A-0003-00098812&ant=39500000&corte=12:00&tel=5493510000000
   ```

4. Lo envía al cofirmante desde el WhatsApp de la prueba, con este texto:

   > Hola {nombre}. Hay un pago de {cadena} a {droguería} listo para aprobar. Este es el enlace de la prueba: {enlace}. Recordá que no mueve plata.

5. Anota la **hora de envío del enlace**.
6. Cuando el cofirmante toca Aprobar o Rechazar, la página abre WhatsApp con un mensaje como `APROBADO pago C1-07 (11:42)`. **La hora que vale es la del mensaje recibido en el WhatsApp de la prueba**, no la del texto. El operador la anota junto con la respuesta y el comentario, si lo hay.
7. Si no hay respuesta antes del corte, no se insiste: se anota `Sin respuesta`. Si la respuesta llega después del corte, se anota la hora igual.
8. Al final del día, administración le pasa al operador la **hora en que salió el pago real**.

No hay recordatorios, insistencias ni llamadas al cofirmante: el test mide cuándo responde solo.

## Al cierre (después de las 2 semanas)

Charla de 15 minutos con cada cofirmante, para entender, no para medir. Preguntas:

1. Contame qué pasó con el pago {id}, el que aprobaste después del corte (o rechazaste). ¿Dónde estabas cuando llegó el enlace?
2. ¿Qué miraste antes de aprobar? ¿Te faltó algo para decidir?
3. ¿Hubo algún pago que consultaste con alguien antes de responder? ¿Con quién y por qué?

## Lectura del resultado (no se cambia después de ver los datos)

- Por pago: `antes_del_corte` = `sí` si la respuesta es `Aprobar` y la hora de respuesta es anterior al corte; `no` si es posterior o `Sin respuesta`. Los `Rechazar` se excluyen del cálculo y se analizan aparte.
- **Señal:** pagos con `sí` / (pagos con `sí` + pagos con `no`).
- **Umbral:** 80% o más, con al menos 30 pagos en al menos 3 cadenas. Con menos, el resultado es `inconclusive` y se extiende una semana.
- Decisión según la regla del test: continue (80% o más) · change (50% a 79%) · discard para droguería (menos de 50%).
