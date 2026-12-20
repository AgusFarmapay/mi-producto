# Conteo del análisis de feedback del multifirma sobre notas/ensayo/datos/feedback-real.csv
import csv, collections, sys
src = sys.argv[1] if len(sys.argv) > 1 else 'notas/ensayo/datos/feedback-real.csv'
R = list(csv.DictReader(open(src, encoding='utf-8')))
# Temas: N notificación tarde/no llega · NOK notificación funcionando · O OTP en cada aprobación · P elogio
# E exportación/registro · A aviso de 60 min · C horario de corte · B rechazo duplicado · D abandono del esquema
# W1 saldo · W2 baja de firmante · W3 lote · W4 tablet · X fuera de alcance
rules = [  # (subcadena en el texto, temas) ; primera coincidencia gana
 ('No me llegó el aviso del primero', ['N']), ('Me entero por el aviso de Alberto', ['N']), ('Notificaciones Android', ['N']),
 ('Corte por día', ['C','A']), ('Lo de ver quién falta está bueno', ['P','A']),
 ('Volvieron las notificaciones', ['NOK','O']), ('Sin avisos y encima', ['N','O']),
 ('Notificaciones y aviso de 60', ['A','N']), ('los lunes la notificación llega tarde igual', ['O','N']),
 ('Dejamos de usarlo', ['D']), ('Volvimos a la llamada', ['D']), ('Quiero desactivar el multifirma', ['D']),
 ('si pueden desactivar el esquema', ['N','D']), ('Dos problemas: pago duplicado', ['B','C']),
 ('bien pensada, ves todo', ['P','O']), ('historial más fácil de buscar', ['P','E']),
 ('tablet', ['P','W4']), ('saldo de la cuenta', ['W1']), ('dado de baja', ['W2']), ('juntos y no uno por uno', ['W3']),
 ('que el aviso también le llegue', ['A']), ('Llega bien la notificacion', ['NOK']), ('Ahora si llegan', ['NOK']),
 ('sin problemas de notificaciones', ['NOK']), ('Esta semana mejor con los avisos', ['N']),
 ('duplic', ['B']), ('aviso', ['A']), ('60 min', ['A']), ('corte de', ['C']), ('corte del viernes', ['C']),
 ('Corte por día', ['C']), ('cortes distintos', ['C']), ('fuera de corte', ['C']), ('Corte de Oeste', ['C']),
 ('xport', ['E']), ('Excel', ['E']), ('reporte', ['E']), ('listado de quién aprobó', ['E']), ('filtrar el historial', ['E']),
 ('notific', ['N']), ('No me avisó', ['N']), ('no me llega', ['N']), ('No llego', ['N']), ('Llegan de nuevo pero tarde', ['N']),
 ('van y vienen', ['N']), ('código', ['O']), ('codigo', ['O']), ('token', ['O']), ('OTP', ['O']), ('desloguea', ['O']),
 ('huella', ['O']), ('sesión', ['O']), ('usuario, clave', ['O']),
]
X_ids = set()
def tags(r):
    t = r['texto']
    if r['fuente'] == 'redes' and ('chicos' in t or 'acreditaciones' in t or 'SRL chicas' in t or 'comisión' in t): return ['X']
    if r['autor'] == 'titular' and r['fuente'] == 'ticket' and ('PAMI' in t or 'comisi' in t.lower() or 'préstamo' in t or 'sucursal' in t): return ['X']
    if any(k in t for k in ['PAMI','error 500','comisión','acreditó','muy lento el portal','nuevo sucursal']): return ['X']
    if t.strip() in ('No funciona',): return ['X']
    for k, v in rules:
        if k in t: return v
    if r['fuente'] == 'comentario in-app' and r['rating'] == '1' and not t.strip(): return ['X']
    return ['P']
T = {r['id']: tags(r) for r in R}
inscope = [r for r in R if T[r['id']] != ['X']]
print('total', len(R), 'fuera de alcance', len(R) - len(inscope), 'en alcance', len(inscope))
c = collections.Counter(t for r in inscope for t in T[r['id']])
for k, v in c.most_common():
    rows = [r for r in inscope if k in T[r['id']]]
    src_c = collections.Counter(r['fuente'] for r in rows); aut = collections.Counter(r['autor'] for r in rows)
    acc = collections.Counter(r['cuenta'] or '(sin cuenta)' for r in rows)
    p1 = sum(r['fecha'] < '2027-04-05' for r in rows); p2 = sum('2027-04-05' <= r['fecha'] < '2027-04-12' for r in rows); p3 = sum(r['fecha'] >= '2027-04-12' for r in rows)
    print(f"\n{k}: {v} ({100*v/len(inscope):.0f}% de {len(inscope)}) | {dict(src_c)} | {dict(aut)} | antes 04-05:{p1} 04-05a11:{p2} desde 04-12:{p3}")
    print('   cuentas', dict(acc)); print('   ids', ' '.join(r['id'] for r in rows))
