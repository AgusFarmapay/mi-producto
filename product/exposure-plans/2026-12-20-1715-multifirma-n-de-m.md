# Plan de exposición: Multifirma N de M en el portal y la app
created: 2026-12-20 17:15

**Spec:** product/specs/2026-12-20-1650-multifirma-n-de-m.md

## Hipótesis

Creemos que, en las cadenas con firma conjunta, los cofirmantes van a aprobar con su propio usuario los pagos a droguería antes del corte, porque tener el detalle en el celular reemplaza la llamada.
Estamos equivocados si, en la primera exposición, menos del 80% de los pagos a droguería recibe la última firma antes del corte, o si las cadenas desactivan el esquema o vuelven a compartir el código del titular.

## Secuencia de creencias

1. Los cofirmantes aprueban desde el celular, con su propio usuario, los pagos a droguería antes del corte, y las cadenas mantienen el esquema activo. Si esto falla, el aviso y el registro no tienen nada que acompañar.
2. Con el estado de las firmas y el aviso antes del corte, administración deja de perseguir a los firmantes por fuera de la plataforma.
3. Compliance usa el registro exportado de aprobaciones como evidencia ante la auditoría, en lugar de capturas y actas.

## Nivel 1: Segunda firma desde el celular

- **Qué se revela:** la configuración del esquema N de M por sociedad, con el horario de corte de cada droguería cargado por la cadena; la notificación al firmante que falta; la pantalla de aprobación en la app y en el portal, con droguería, monto, facturas, pago anterior y horario de corte; aprobar o rechazar con comentario; el pago no sale hasta tener las N firmas. Quedan ocultos el estado de firmas para administración, el aviso antes del corte y la exportación del registro.
- **Creencia:** los cofirmantes aprueban desde el celular, con su propio usuario, los pagos a droguería antes del corte, y las cadenas mantienen el esquema activo.
- **Audiencia:** cadenas de 6 o más sucursales, con firma conjunta en el estatuto, que pidieron el multifirma (las seis: Farmatodo, Farmaplus, Farma365, Farmacia SGF, Farmacias del Pueblo y Farmacias del Plata): titular, cofirmante y quien prepara los pagos.
- **Duración:** 3 semanas. Con pagos a droguería diarios, 3 cadenas superan los 30 pagos en la primera semana; las 3 semanas cubren la variación entre días (el ensayo de T1 mostró peores resultados los viernes).
- **Validación:** **Avanzar si** el 80% o más de los pagos a droguería recibe la última firma antes del corte, sobre al menos 30 pagos en al menos 3 cadenas, y ninguna cadena desactiva el esquema. **Frenar si** queda por debajo del 80% o alguna cadena lo desactiva o vuelve a compartir el código del titular: se aplica la regla de T1 (multifirma solo para pagos grandes o que no son a droguería, o volver a la delegación con usuario propio). El equipo acordó frenar aunque las cadenas lo pidan.

## Nivel 2: Estado de firmas y aviso antes del corte

- **Qué se revela:** todo lo del nivel 1, más la vista del pago pendiente con quién firmó, a qué hora y quién falta; el tiempo que queda hasta el corte; el aviso a quien preparó el pago y al titular cuando faltan 60 minutos y no están todas las firmas; la marca "fuera de corte". Sigue oculta la exportación del registro.
- **Creencia:** con el estado de las firmas y el aviso antes del corte, administración deja de perseguir a los firmantes por fuera de la plataforma.
- **Audiencia:** las mismas cadenas del nivel 1, con foco en quien prepara los pagos.
- **Duración:** 2 semanas.
- **Validación:** **Avanzar si**, en una charla corta con administración de cada cadena al cierre, al menos 3 de cada 4 dicen que dejaron de escribir o llamar a los firmantes para la mayoría de los pagos, y la proporción de pagos fuera de corte no sube respecto del nivel 1. **Frenar si** administración sigue persiguiendo por WhatsApp o teléfono en la mayoría de los pagos, o los pagos fuera de corte aumentan.

## Nivel 3: Registro exportable de aprobaciones

- **Qué se revela:** todo lo anterior, más la exportación por rango de fechas con cada pago, sus firmantes, la hora de cada aprobación o rechazo, el canal y el esquema vigente.
- **Creencia:** compliance usa el registro exportado de aprobaciones como evidencia ante la auditoría, en lugar de capturas y actas.
- **Audiencia:** responsables de compliance o control interno de las cadenas expuestas que tengan un cierre o una auditoría dentro del período.
- **Duración:** 4 semanas, para que entre al menos un cierre.
- **Validación:** **Avanzar si** al menos 2 de las cadenas con cierre o auditoría en el período presentan el registro exportado como evidencia y no arman capturas ni actas para los pagos de Farmapay. **Frenar si** siguen armando la evidencia a mano, o el auditor pide algo que el registro no tiene.

## Mecanismo de revelado

Feature flags. Todos los niveles se muestran solo a un subgrupo (cadenas con firma conjunta que pidieron el multifirma, y dentro de ellas a roles específicos), algo que el desarrollo incremental, que expone a toda la población, no permite. Ingeniería tiene la decisión final.

## Validaciones en paralelo

- **Viabilidad (creencia 8):** si las cadenas que lo pidieron mueven a Farmapay pagos que hoy salen por el banco con firma conjunta. Se valida con una conversación con quien decide en cada cadena, pidiendo un compromiso concreto, mientras corre el nivel 1.
- **Factibilidad (creencia 9):** que el esquema N de M y la app convivan con el token/OTP actual sin modificarlo y sin duplicar el alta. La responsabilidad es de tech, antes de construir el nivel 1.
- **Normativa:** legal o compliance tiene que confirmar la norma del BCRA, a quién obliga y qué operaciones cubre (transferencias, préstamos, seguros), antes de abrir el multifirma a otros tipos de operación.
- **Usabilidad (creencia 10):** un test de usabilidad con firmantes de poca experiencia técnica, como Rubén Quiroga, antes de abrir el multifirma a sociedades chicas.

## Respuestas del equipo de producto

- **Cadenas que pidieron el multifirma:** Farmatodo, Farmaplus, Farma365, Farmacia SGF, Farmacias del Pueblo y Farmacias del Plata. Las seis aceptan entrar al nivel 1.
- **Volumen de pagos:** los pagos a droguería son diarios y representan al menos el 40% de las ventas de cada cadena. Alcanza para llegar a 30 pagos dentro del nivel 1.
- **Horario de corte:** lo acuerda cada cadena con su droguería; no está en Farmapay. La cadena lo carga al configurar el esquema. Si lo carga mal, es un tema comercial entre la cadena y su droguería: Farmapay no lo verifica ni se involucra.
- **Frenar en el nivel 1:** el equipo está dispuesto a frenar si el resultado real queda por debajo del 80%, aunque las cadenas lo pidan.
