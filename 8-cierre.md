# 8 · Calidad y Cierre (Misión 8)

- **Proyecto:** Automatización de La Gestión de Calificaciones y Pre-Registro de La CLE, TecNM Matehuala
- **Consultora:** Myrka Neftalí Salazar Morales (EnglishTec)
- **Sistema publicado:** https://englishtec-cle.onrender.com/ (Datos Simulados)
- **Última actualización:** 7 de Diciembre de 2026

> **Cómo Leer Este Documento.** Cada resultado dice de dónde sale. Las pruebas de la sección 1 se ejecutaron el 4-dic-2026 contra una copia local del mismo `app.py` del repositorio, con la base recién sembrada (100 alumnos, 10 grupos), no contra la dirección pública. Lo que no se puede comprobar con código (usabilidad con personas, QR con un celular, contraste sobre fondos degradados) se marca como **Pendiente** o **No Verificado**, y no como «Pasa».

---

## 1. Pruebas Por Requisito

Cada requisito se prueba con el criterio «se cumple si…» de [2-alcance.md](2-alcance.md).

### 1.1 Requisitos Funcionales

| Prueba | Requisito | Datos de Entrada | Esperado | Obtenido | Pasa |
|---|---|---|---|---|---|
| V-01 | RF-01 | Coordinación pide el QR y el enlace; se abre `/` sin sesión | QR en imagen y enlace `/#/preregistro`; el formulario abre sin cuenta | PNG de 752 bytes; enlace `…/#/preregistro`; la página abre sin sesión. **No se escaneó con un celular** | Sí (escaneo con celular: no verificado) |
| V-02 | RF-02 | Teléfono de 9 dígitos (`488123456`) | Rechazo con mensaje que nombra el campo | 400, campo `telefono`: «El Teléfono Debe Tener 10 Dígitos.» | Sí |
| V-03 | RF-02 | Todos los datos válidos | Registro guardado | 201, registro guardado | Sí |
| V-04 | RF-03 | Registro válido de V-03 | Folio `CLE-2026-####` y código de 8 caracteres | Folio `CLE-2026-0241` y código de 8 caracteres | Sí |
| V-05 | RF-03 | Mismo número de control enviado otra vez | No se crea otro; se muestra el folio existente | 409 con el folio `CLE-2026-0241`; 1 sola fila con ese control | Sí |
| V-06 | RF-04 | Base recién sembrada, lista de Coordinación | 100 registros; 15 pendientes y 85 recibidos | 100 registros, 15 pendientes, 85 recibidos | Sí |
| V-07 | RF-04 | Búsqueda por nombre, por control y por folio | Cada búsqueda encuentra el registro | 1 resultado por control y por folio; por nombre, el registro buscado | Sí |
| V-08 | RF-04 | Exportar a Excel | Archivo con las 13 columnas de la lista | `.xlsx` con 13 columnas | Sí |
| V-09 | RF-05 | Marcar un pago pendiente | Pendientes bajan de 15 a 14 | 15 → 14 | Sí |
| V-10 | RF-05 | El alumno consulta después del pago | Ve «Pago Recibido» con fecha | `pago = true` con fecha de pago | Sí |
| V-11 | RF-05 | Un docente intenta marcar el pago | No puede | 401 «Necesitas Iniciar Sesión Con Tu Usuario.» | Sí |
| V-12 | RF-06 | Periodo cerrado y un número nuevo | Aviso de periodo cerrado | 403 «El Periodo De Pre-Registro Está Cerrado…» | Sí |
| V-13 | RF-06 | Fecha extra para ese número; se registra dos veces | Se acepta una sola vez | Primer envío 201; segundo 409 | Sí |
| V-14 | RF-07 | Aviso nuevo; fecha «Lunes 14 de Diciembre» y lugar «Aula 5» | El alumno los ve | El aviso aparece en la página pública; la consulta del alumno devuelve la nueva fecha y el lugar | Sí |
| V-15 | RF-08 | Alumno recién registrado | «Nivel Por Asignar» | La consulta devuelve nivel vacío, que la pantalla muestra como «Nivel Por Asignar» | Sí |
| V-16 | RF-08 | Nivel 3 y nivel 9 | 3 aceptado y visible; 9 rechazado | 3 aceptado y visible; 9 → 400 «El Nivel Debe Ser del 1 Al 5.» | Sí |
| V-17 | RF-08 | Asignar el alumno a Inglés 1 · Grupo B | Aparece en la lista de ese docente | Lista del docente: 10 → 11 alumnos | Sí |
| V-18 | RF-09 | Baja sin motivo | Rechazada | 400 «Elige O Escribe El Motivo De La Baja.» | Sí |
| V-19 | RF-09 | Eliminar a un alumno que no está de baja | Rechazado | 400 | Sí |
| V-20 | RF-09 | Baja con motivo y consulta del alumno | No puede consultar; se borran sus calificaciones | Consulta → 403; 0 filas de calificaciones | Sí |
| V-21 | RF-09 | Reactivar al alumno | Vuelve a la lista activa, sin grupo | En la lista activa con `grupo_id` vacío | Sí |
| V-22 | RF-09 | Restablecer el código | El código anterior deja de funcionar | Anterior → 401; nuevo → 200 | Sí |
| V-23 | RF-09 | Eliminar un registro ya dado de baja | Se elimina | 200 | Sí |
| V-24 | RF-09 | Corregir nombre y datos de un registro | Se guarda | 200; el nombre nuevo aparece en la lista | Sí |
| V-25 | RF-10 | Importar `prueba_importar_Ingles1B.xlsx` en Inglés 1 · Grupo B | Se guardan las 10 filas | 10 correctas, 0 errores | Sí |
| V-26 | RF-10 | Control ajeno (`99999999`) y calificaciones 101, −1 y «abc» | Cada fila se reporta con su número y su motivo | 4 errores: fila 1 «No Pertenece A Este Grupo»; filas 2 a 4 «Debe Estar Entre 0 y 100» (101 y −1) y «No Es Un Número» (abc) | Sí |
| V-27 | RF-10 | El docente 2 abre y guarda en el grupo del docente 1 | No ve ni modifica | Ver → 403; guardar → 403 | Sí |
| V-28 | RF-10 | 4 casillas vacías, grupo sin publicar y grupo publicado | Borra solo si no está publicado | Sin publicar: borra 1 fila; publicado: «No Se Pueden Borrar Las Calificaciones De Un Grupo Ya Publicado» | Sí |
| V-29 | RF-11 | Alumno de Inglés 4 · Grupo A antes y después de que el docente publique | Antes: no publicado; después: sus 4 unidades | Antes `publicado = false` y sin calificaciones; después 4 unidades | Sí |
| V-30 | RF-11 | Estados iniciales de los grupos en la vista de Coordinación | 3 publicados, 3 capturados, 4 pendientes | 3 publicados, 3 capturados, 4 pendientes | Sí |
| V-31 | RF-12 | Alumno 20000001 | 4 unidades, general 84, Aprobado | 80, 100, 74, 82; general 84; Aprobado | Sí |
| V-32 | RF-12 | Alumno 20000004 | General 52, Reprobado | 38, 27, 73, 70; general 52; Reprobado | Sí |
| V-33 | RF-12 | Alumno 20000009 | 2 unidades menores a 70, general 77.2, Aprobado | 67, 65, 91, 86; general 77.2; Aprobado | Sí |
| V-34 | RF-12 | Código incorrecto | No entra | 401 «Número de Control O Código Incorrecto. Te Quedan 4 Intentos…» sin datos del alumno | Sí |
| V-35 | RF-13 | PDF de Inglés 1 · Grupo A | Docente, estado «Publicado» y 10 alumnos | Docente M. Ruiz, estado Publicado, 10 números de control | Sí |
| V-36 | RF-13 | PDF de un grupo capturado y de uno sin calificaciones | «Borrador» y «Pendiente» | «Borrador» y «Pendiente» | Sí |
| V-37 | RF-14 | Descargar el respaldo | Fecha del día y las 6 tablas | `respaldo_CLE_2026-12-04.json` con fecha de generación, grupos, alumnos, calificaciones, ajustes, extras y avisos | Sí |

### 1.2 Requisitos No Funcionales

| Prueba | Requisito | Datos de Entrada | Esperado | Obtenido | Pasa |
|---|---|---|---|---|---|
| V-38 | RNF-02 | Leer `codigo_hash` en la base | No se puede leer el código | `pbkdf2:sha256:100000$…`; el código no aparece | Sí |
| V-39 | RNF-02 | 5 intentos fallidos sobre una matrícula, y luego el código correcto | El 5.º bloquea 10 minutos | Respuestas 401, 401, 401, 401, **429**; el código correcto después sigue en 429 | Sí |
| V-40 | RNF-02 | Consulta de un alumno | Ve solo su información | La respuesta trae solo los datos de ese alumno | Sí |
| V-41 | RNF-02 | Rutas de Coordinación y Docente sin sesión | «Sin sesión» | 4 rutas probadas → 401 | Sí |
| V-42 | RNF-02 | Acceso por HTTP con `FORCE_HTTPS=1` | Redirige a HTTPS | 301 hacia `https://` | Sí |
| V-43 | RNF-02 | Buscar un campo de NIP institucional en el código | No lo pide | Sin coincidencias en `app.py` | Sí |
| V-44 | RNF-04 | Cerrar sesión y volver a entrar | Los registros siguen | La lista conserva sus registros | Sí |
| V-45 | RNF-04 | Disco de Render gratuito tras un reinicio | Los datos se conservan | **No se Conservan:** vuelven a la semilla (limitación declarada en 2-alcance.md y R-02) | **No En El Plan Gratuito** |
| V-46 | RNF-03 | 100 usuarios simultáneos sobre el sistema publicado, 3-dic-2026 ([detalle](pruebas/resultado_carga.md)) | Todas correctas y p95 menor a 3 s | 100 de 100 correctas; p95 de **24.95 s** (pre-registro) y **30.31 s** (consulta) | **No** |
| V-47 | RNF-01 | 5 usuarios completan el pre-registro; SUS promedio ([sección 1.4](#14-prueba-de-usabilidad-sus)) | Pre-registro en 5 min o menos y SUS promedio de 70 o más | Pre-registro de 1, 2, 2 y 5 min (y un caso de 10 min); SUS promedio de **76.0** con 5 cuestionarios (el de P5 con la reserva de la sección 1.4) | **Sí, Con Reserva** |
| V-48 | RNF-01 | Pantallas de inicio, pre-registro, consulta e inicio de sesión a 360 px de ancho, en tema claro y oscuro (Chromium automatizado, 5-dic-2026) | Sin desplazamiento horizontal | Desbordamiento de 0 px en las 8 combinaciones | Sí |
| V-49 | RNF-01 | Contraste calculado de los pares de color del texto principal, en tema claro y oscuro | Al menos 4.5:1 | Entre 6.18:1 y 14.18:1 en claro y entre 7.81:1 y 16.70:1 en oscuro (texto, títulos, texto secundario, enlaces, Aprobado, error y encabezado de tabla). **No Se Midieron** los textos sobre fondos degradados (encabezado y portada) | Sí en los pares principales; el resto no verificado |

### 1.3 Resumen

| Resultado | Pruebas |
|---|---|
| Pasa | 47 (V-01 a V-44 y V-47 a V-49), con tres reservas: el QR no se escaneó con un celular, el contraste solo se calculó en los pares principales de color y el cuestionario de P5 trae una nota de «ejemplo» |
| No pasa | 2: V-45 (datos no persistentes en el plan gratuito) y V-46 (RNF-03, tiempo de respuesta con 100 usuarios) |
| Pendiente | Ninguna |

**Sobre Las Pruebas Que No Pasan.** No se cambiaron las pruebas ni el criterio para que pasaran. V-46 se explica en [pruebas/resultado_carga.md](pruebas/resultado_carga.md) y en el riesgo R-07 de [5-riesgos.md](5-riesgos.md): el servidor respondió todo bien, pero lento. V-45 es una característica del plan gratuito de Render; la solución (disco persistente) está presupuestada en la sección 3.

**Nota Sobre La Ejecución.** En una primera corrida, tres comprobaciones parecieron fallar (conteo de la lista, pendientes de pago y alumnos en el PDF). La causa fue el orden de mis propias pruebas, que dieron de baja y eliminaron alumnos antes de revisar esos conteos. Se repitieron sobre una base recién sembrada y dieron lo esperado (V-06, V-09, V-35).

### 1.4 Prueba de Usabilidad (SUS)

Prueba con **5 Estudiantes**, que hicieron las tareas del documento *Prueba de usabilidad CLE* (pre-registro, consulta al darse de alta y consulta de calificaciones con los 3 alumnos de demostración) y respondieron el cuestionario SUS de 10 preguntas. Se aplicó del 4 al 6 de diciembre de 2026.

**Puntuación SUS:** en las preguntas impares se resta 1 a la respuesta; en las pares, la respuesta se resta de 5; se suman los 10 valores y se multiplica por 2.5. Pasa con **70 o Más** de promedio.

| Participante | Pre-Registro (min) | Terminó Sin Ayuda (T1 / T2 / T3) | SUS (0 a 100) | Dudas o Errores Observados |
|---|---|---|---|---|
| P1 · Gael | 2 | Sí / Sí / Sí | **85.0** | Pidió un botón para copiar también el folio |
| P2 · Oscar (laptop) | 2 | Sí / Sí / Sí | **82.5** | Dudó al escribir la carrera en el pre-registro |
| P3 · Abram | 10 | Sí / **No** / Sí | **55.0** | Dudó con el pre-registro; en la tarea 2 primero escribió un número de control incorrecto y después usó bien el código; dice que alguien no acostumbrado necesita ayuda al inicio |
| P4 · Diego (laptop) | 1 | Sí / Sí / Sí | **82.5** | Sin dudas ni errores; anotó folio y código sin problema |
| P5 · Teresa | 5 | Sí / Sí / Sí | **75.0** | Ninguna anotada; su archivo conserva una nota que dice «propuesta de ejemplo»; la consultora indica que son sus respuestas y por eso se incluyen |
| **Resultado** | Mediana 2 min; promedio 4.0 min (P1 a P5) | | **Promedio 76.0** (P1 a P5) | |

**Respuestas Usadas Para El Cálculo** (preguntas 1 a 10, escala de 1 a 5): P1 = 4, 2, 4, 1, 4, 2, 5, 1, 4, 1; P2 = 4, 2, 4, 2, 4, 2, 5, 1, 4, 1; P3 = 4, 4, 4, 5, 4, 3, 4, 3, 5, 4; P4 = 5, 5, 4, 2, 5, 2, 5, 1, 5, 1; P5 = 5, 3, 5, 3, 5, 3, 5, 3, 5, 3. En P4, la pregunta 2 («innecesariamente complejo») está marcada con 5 aunque el resto de sus respuestas es favorable; se usó tal como la marcó.

**Tarea 3 (Aprobado o Reprobado):** P1 y P3 identificaron correctamente quién aprobó y quién reprobó (20000001 Aprobado, 20000004 Reprobado, 20000009 Aprobado). Los demás no anotaron sus respuestas, solo que no tuvieron dudas.

**Decisión:** el RNF-01 **Pasa Con Reserva**.

- **Lo que cumple:** el SUS promedio es de 76.0, mayor a 70, y 4 de los 5 participantes terminaron el pre-registro en 5 minutos o menos (1, 2, 2 y 5 minutos).
- **Reservas:** (1) el cuestionario de P5 trae una nota que dice «propuesta de ejemplo» y sus tiempos son iguales en las tres tareas; sin él, el promedio sería de 76.3; (2) P3 tardó 10 minutos en el pre-registro y obtuvo 55, que es menor a 70; (3) el criterio habla de usar el sistema desde un celular y solo se anotó el dispositivo de 2 participantes, ambos con laptop, así que **No Hay Evidencia De La Prueba Desde Un Celular**.
- **Qué se haría con P5:** si Teresa corrige sus respuestas, se recalcula el promedio.

### 1.5 Hallazgos de La Prueba de Usabilidad

Lo que pidieron o dijeron los participantes. **No Se Implementó Nada Antes de La Entrega**; cada punto queda como posible solicitud de cambio.

- **Copiar El Folio** (P1): agregar un botón para copiar el folio, como ya se copia el código.
- **Carrera y Semestre Como Lista Desplegable** (P2): la carrera se escribe de formas distintas y los dos datos cambian poco.
- **Pantalla de Consulta Más Corta** (P1): que el resultado se vea sin deslizar la página.
- **Qué Número de Control Usar** (P3): al terminar el pre-registro, mostrar también el número de control junto al folio y al código, porque P3 se equivocó de número al volver a entrar.
- **Ayuda Inicial** (P3, P5): una guía corta o mensajes más claros para quien no está acostumbrado a este tipo de sistemas.

---

## 2. Indicadores Antes y Después

La línea base («antes») sale del libro de la Entrega 3 y de la entrevista al coordinador. El «después» es lo que se midió o se calculó con el sistema.

| Indicador | Para Quién | Antes | Después | Fuente |
|---|---|---|---|---|
| **1. Tiempo Por Operación: Pre-Registro** | Alumno | 20 a 30 min en la hoja manual (promedio de 25 min, estimado) | **Mediana de 2 min** y promedio de 4.0 min (1, 2, 2, 5 y 10 min; 5 participantes). Meta: 5 min o menos | Libro E3; sección 1.4 |
| **1. Tiempo Por Operación: Captura de Datos** | Coordinación | 1 min por alumno, unos 7.3 h por periodo (438 alumnos) | **0 min:** el alumno captura sus datos; la Coordinación solo revisa | Dato del coordinador; V-02 a V-04 |
| **1. Tiempo Por Operación: Buscar Calificaciones** | Alumno y Coordinación | Unas 2 búsquedas por alumno (no se cronometraron) | **0 Búsquedas:** el alumno consulta con su número de control y código | Libro E3; V-31 a V-33 |
| **2. Errores: Duplicados** | Coordinación | Posibles, sin conteo | **0:** un mismo número de control no crea un segundo registro | V-05 |
| **2. Errores: Calificaciones Inválidas** | Docente | No se midió | **0 aceptadas:** una calificación fuera de 0 a 100, no numérica o de un control ajeno se rechaza con su fila y motivo | V-26 |
| **3. Un Indicador Por Interesado: Docente** | Docente | Captura sin validación; tiempo no medido | Un archivo de Excel con 10 alumnos se importa en una sola operación, con validación fila por fila | V-25, V-26 |
| **3. Un Indicador Por Interesado: Alumno** | Alumno | Preguntar a la Coordinación o buscar en una lista impresa | Ve sus 4 unidades, su general y Aprobado o Reprobado. SUS promedio de **76.0** (5 cuestionarios) | V-31 a V-33; sección 1.4 |
| **3. Un Indicador Por Interesado: Coordinación** | Coordinación | Revisar el estado de cada grupo preguntando a cada docente | Ve en una pantalla si cada grupo está pendiente, capturado o publicado | V-30 |
| **4. Costo Mensual Real de Operación** | Cliente | $0 (el trabajo es manual; el costo es el tiempo del personal) | **Demostración: $0.00. Operación Real: $143.02 MXN Al Mes** (USD 7.25: instancia de pago más disco de 1 GB) | [3-cronograma.md](3-cronograma.md), sección 5 |

**Lo Que No Se Puede Afirmar.** Los 25 minutos «antes» son una estimación del libro, no un cronometraje. Los tiempos «después» los anotó quien aplicó la prueba, sin cronómetro verificado, en una muestra de 5 personas, con el dispositivo anotado solo en 2 (laptop).

---

## 3. Retorno de La Inversión (ROI)

**Qué Se Compara.** Lo que cuesta construir y operar el sistema durante un año contra lo que ahorra en un año, y en cuántos meses se recupera.

### 3.1 Costo Del Primer Año

| Concepto | Horas | MXN |
|---|---|---|
| Construcción, horas reales de [6-control.md](6-control.md) (47.08 reconstruidas + 3.0 estimadas de 5.5, 5.4 y 6.3), × $93.75 | 50.08 | $4,695.00 |
| Gestión del proyecto al 6-dic (6-control.md, estimada) | 17.0 | $1,593.75 |
| **Costo de Construcción** | **67.08** | **$6,288.75** |
| Operación real durante 12 meses (12 × $143.02) | | $1,716.23 |
| **Costo del Primer Año** | | **$8,004.98** |

Las horas de construcción salen de lo registrado, no del presupuesto (BAC de 57.58 h). Las horas del 7-dic no están incluidas.

### 3.2 Ahorro En Un Año

Supuestos, todos por confirmar con la Coordinación:

- **438 Alumnos Por Periodo** (entrevista al coordinador).
- **2 Periodos Al Año** (supuesto de la consultora).
- Tiempo de captura de la Coordinación: 1 min por alumno = 7.3 h por periodo.
- Pre-registro: 25 min antes, 5 min después (el límite del RNF-01; si se mide menos, el ahorro sube).
- Valor de la hora: $93.75, la tarifa del proyecto. **Es Un Valor de Referencia, No El Sueldo de Nadie.**

| Escenario | Qué Se Cuenta Como Ahorro | Ahorro Al Año |
|---|---|---|
| **A. Prudente** | Solo el tiempo de captura de la Coordinación: 7.3 h × 2 periodos = 14.6 h | **$1,368.75** |
| **B. Con El Tiempo de Los Alumnos** | A + 438 alumnos × 20 min × 2 periodos = 292 h | **$28,743.75** ($1,368.75 + $27,375.00) |

### 3.3 Resultado

| | Escenario A | Escenario B |
|---|---|---|
| Ahorro al año | $1,368.75 | $28,743.75 |
| Costo del primer año | $8,004.98 | $8,004.98 |
| **Ganancia Neta del Primer Año** | **−$6,636.23** | **+$20,738.77** |
| **ROI** (ganancia ÷ costo) | **−83 %** | **+259 %** |
| **Meses Para Recuperar La Construcción** | **No Se Recupera** (el ahorro mensual de $114.06 es menor que los $143.02 de operación) | **2.8 Meses** ($6,288.75 ÷ $2,252.29 de ahorro neto al mes, sin contar el costo de construcción) |

**Lectura Honesta.** El resultado depende de si el tiempo de los alumnos cuenta como ahorro. Para el presupuesto de la Coordinación no es dinero que salga de su bolsillo, así que el escenario A es el más cercano a un ahorro en efectivo, y ahí el sistema **No Se Paga Solo**: en operación real cuesta más de lo que ahorra en tiempo de captura. Lo que sí cambia es el servicio: menos filas y menos papel para el alumno, sin duplicados, y calificaciones que se consultan sin preguntar. La decisión de operarlo con el costo de $143.02 al mes es del coordinador. Con el plan gratuito el costo es $0, pero los datos se pierden al reiniciar.

---

## 4. Lecciones Aprendidas

### 4.1 Lo Que Estimé Mal y Por Qué

- **No Registré Las Horas Mientras Construía.** Las horas reales de los 21 paquetes construidos (47.08 h) son **Reconstruidas**, y por eso son iguales a lo estimado. Con eso el CPI de esa parte no mide eficiencia (nota de honestidad de [6-control.md](6-control.md)). Lo que sí aprendí es que no sé cuánto me tardó cada paquete.
- **Las Horas De Gestión No Estaban En El Presupuesto.** La EDT cubría solo la construcción (57.58 h). Los documentos del libro suman unas 17.0 h al 6-dic (**29.5 % del BAC**, $1,593.75), estimadas a partir de las 2 a 4 horas diarias que indica la consultora. Un proyecto de este tipo debe presupuestar una reserva de gestión (documentos, revisiones, video).
- **La Prueba de Carga (5.5):** estimada en 2.17 h, registrada en 1.0 h (también estimada). Tardó menos porque el trabajo difícil no fue correr la prueba, sino entender por qué falló la primera vez.
- **El Atraso de 1 y 2 de Diciembre (SPI 0.96)** fue por una causa simple: ese día se usó en otro documento. El plan no tenía holgura.

### 4.2 Riesgos Que No Preví

- **Mi primera prueba de carga fue inválida.** Con 100 usuarios simulados desde una sola computadora, el fallo (`WinError 10054` y errores 403) venía de abrir 100 conexiones seguras nuevas al mismo tiempo, no del servidor. Mi primera hipótesis (que el servidor se saturaba con el cifrado) no se sostuvo en esa corrida; el registro de Render mostró respuestas rápidas. El riesgo no previsto era **El Método de Medición**, no el sistema.
- **Lo Que Sí Preví y Se Cumplió:** R-02 (disco efímero), R-05 (arranque lento tras 15 minutos sin tráfico) y R-07 (degradación con 100 usuarios, materializado el 3-dic).
- **PBKDF2 y La Carga.** El hash PBKDF2 (100,000 iteraciones) tarda unos 22 ms en una computadora local; en Render con poca CPU es probable que tarde bastante más (una inferencia mía de unos 300 ms, **No Medida**). Cada pre-registro y cada consulta pagan ese costo, y con 100 usuarios a la vez forman cola con 1 worker. Decisión: aceptar y documentar el límite, **Sin Bajar Las Iteraciones** para cumplir la meta.
- **Necesidades de Los Docentes Inferidas.** Los docentes no fueron entrevistados (R-10) y el flujo de captura se infirió.

### 4.3 Qué Haría Diferente

1. Abrir el registro de horas desde el primer paquete, aunque sea en una línea por issue.
2. Presupuestar la gestión del proyecto (alrededor de 10 % del BAC) desde la EDT.
3. Ejecutar la prueba de carga **Antes** de cerrar la elección del hospedaje, y desde un entorno con varias conexiones de origen, no desde una sola computadora.
4. Medir el tiempo del hash PBKDF2 en el servidor real antes de prometer una meta de 3 s.
5. Hacer la prueba de usabilidad al terminar el primer prototipo, no al final, para tener tiempo de corregir. Los hallazgos de la sección 1.5 llegaron cuando ya no había tiempo de implementarlos.
6. Entrevistar al menos a un docente y confirmar con el coordinador las hipótesis del acta (interesados) y el tope de operación de $150 MXN al mes.
7. Definir desde el inicio el almacenamiento persistente si el sistema va a operar de verdad.
8. Revisar los cuestionarios de usabilidad **En El Momento**, frente al participante, y anotar su dispositivo. De 5 cuestionarios, uno llegó con marcas que no se leían en el archivo y otro con respuestas de ejemplo, y casi no hay datos de uso desde un celular.

---

## 5. Acta de Aceptación

**Proyecto:** Automatización de la gestión de calificaciones y pre-registro de la CLE, TecNM Matehuala
**Consultora:** Myrka Neftalí Salazar Morales (EnglishTec)
**Cliente:** Coordinación de Lenguas Extranjeras, a cargo de Christian Alejandro Valdez Gea
**Fecha de Entrega:** lunes 7 de diciembre de 2026, 7:00 a.m.

### 5.1 Qué Se Entrega

| Entregable | Dónde |
|---|---|
| Sistema web de pre-registro y consulta de calificaciones (Flask + SQLite, datos simulados) | https://englishtec-cle.onrender.com/ |
| Repositorio con el código, el libro y las pruebas | https://github.com/MyrkaSalazar04/englishtec-cle |
| Acta, alcance, cronograma, herramientas, riesgos, control, flujo y cierre | `1-acta.md` a `8-cierre.md` y carpeta `flujo/` |
| Prueba de carga y su resultado | `pruebas/prueba_carga.py`, `pruebas/resultado_carga.md` |
| Tablero del proyecto (issues, horas y commits) | GitHub Projects |
| Video de demostración (4 min; enlace en el README) | Google Drive, enlace en `README.md` (issue 6.3) |

### 5.2 Criterios Cumplidos

- Los **14 Requisitos Funcionales** (RF-01 a RF-14) cumplen su criterio «se cumple si…» en las pruebas V-01 a V-37, con una reserva: el QR no se escaneó con un celular.
- **RNF-01:** SUS promedio de 76.0 y pre-registro en 5 minutos o menos en 4 de 5 casos (V-47), sin desplazamiento horizontal a 360 px (V-48) y contraste suficiente en los pares principales de color (V-49).
- **RNF-02 (Seguridad)** cumple en las 6 pruebas V-38 a V-43.
- **RNF-04** cumple en la conservación tras cerrar sesión (V-44) y en el respaldo (V-37).

### 5.3 Pendiente o No Cumplido

| Punto | Estado | Qué Falta |
|---|---|---|
| RNF-03 (rendimiento con 100 usuarios) | **No Cumple:** p95 de 24.95 s y 30.31 s contra la meta de 3 s | Operar con recursos mayores y repetir la prueba (R-07) |
| RNF-04 (datos que se conservan) | **No Cumple En El Plan Gratuito de Render:** el disco se reinicia | Disco persistente de 1 GB ($143.02 MXN al mes con la instancia de pago) |
| RNF-01 (usabilidad: SUS ≥ 70 y 5 min) | **Cumple Con Reserva:** SUS de 76.0 con 5 cuestionarios (el de P5 con reserva); un participante tardó 10 min y obtuvo 55 | Probar desde un celular |
| Duración del video | Dura unos 4 minutos y el documento pide 3 | Esperar la respuesta del docente o recortarlo |
| Prueba de aceptación con datos del docente | Pendiente | Se hace el 7-dic; abrir el sistema unos minutos antes y no redesplegar entre cargar los datos y la prueba |

### 5.4 Condiciones de La Demostración

El sistema usa **datos Simulados**. En el plan gratuito, después de 15 minutos sin tráfico tarda cerca de 1 minuto en abrir, y si se reinicia, los datos vuelven a los iniciales. No es una operación real.

### 5.5 Aceptación

El cliente firma **Después** de la prueba de aceptación con los datos que él proporcione. Con su firma acepta los criterios de 5.2 y toma nota de lo pendiente de 5.3.

| | Nombre | Firma | Fecha |
|---|---|---|---|
| Consultora | Myrka Neftalí Salazar Morales | | |
| Cliente | TecNM Campus Matehuala | | |

Resultado de la prueba de aceptación: ☐ Aceptado   ☐ Aceptado con observaciones   ☐ No aceptado

Observaciones: ______________________________________________
