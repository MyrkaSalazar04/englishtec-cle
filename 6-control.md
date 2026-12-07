# 6 · Control y Cambios (Misión 6)

- **Proyecto:** Automatización De La Gestión De Calificaciones Y Pre-Registro De La CLE, Tecnm Matehuala
- **Consultora:** Myrka Neftalí Salazar Morales (Englishtec)
- **Tablero:** Github Projects Del Proyecto (Un Issue Por Paquete De La EDT, Con Responsable, Estimación E Hito)
- **Última Actualización:** 7 De Diciembre De 2026

> **Nota de Honestidad.** Los 21 paquetes construidos se terminaron antes de que existiera este control, y no se registraron sus horas en su momento. Sus horas reales están **Reconstruidas** (ver [3-cronograma.md](3-cronograma.md)), así que el CPI de esa parte no mide eficiencia. El control real empieza con los paquetes pendientes (5.4, 5.5 y 6.3), cuyas horas se registran al cerrar cada issue (son estimadas por la consultora). Las horas de gestión (documentos del libro) sí son reales y están declaradas por la consultora.

---

## 1. Método

Se usa el valor ganado **Medido En Horas**, con la base de la EDT.

- **BAC (Presupuesto Total):** 57.58 horas = $5,398.44 MXN a $93.75 por hora (ver sección 4 de 3-cronograma.md).
- **VP (Valor Planeado):** horas esperadas (E) de los paquetes que la línea base del Gantt ya tenía que haber terminado a esa fecha.
- **VG (Valor Ganado):** horas esperadas (E) de los paquetes cuyo issue está **Cerrado** a esa fecha. Un paquete a medias vale 0.
- **CR (Costo Real):** horas reales registradas en los issues (las de 5.5, 5.4 y 6.3 son estimadas por la consultora, ver sección 3).
- **SPI = VG / VP.** Menor que 1: va atrasado. **CPI = VG / CR.** Menor que 1: está costando más de lo estimado.
- **EAC (Estimación Al Terminar) = BAC / CPI.**

---

## 2. Valor Ganado Por Revisión

| Fecha | VP (Valor Planeado) | VG (Valor Ganado) | CR (Costo Real) | SPI = VG / VP | CPI = VG / CR | Qué Hacemos |
|---|---|---|---|---|---|---|
| Lunes 30-nov (Revisión 0) | 47.08 h | 47.08 h | 47.08 h (reconstruidas) | 1.00 | 1.00 (no es medición) | Está construido todo lo planeado; seguir con 5.5, 5.4 y 6.3 según el Gantt |
| Martes 1-dic (corte informativo) | 49.25 h | 47.08 h | 47.08 h | **0.96** | 1.00 | El paquete 5.5 (prueba de carga) estaba planeado para hoy y no se hizo porque el día se usó en 5-riesgos.md y `requirements.txt`. Se hace el 2-dic antes de la revisión |
| Miércoles 2-dic (Revisión 1) | 49.25 h | 47.08 h | 47.08 h | **0.96** | 1.00 | No hubo sesión de revisión (el docente solo resolvió dudas); el corte se calcula igual. El atraso sigue siendo el paquete 5.5 |
| Jueves 3-dic (cierre de 5.5) | 49.25 h | 49.25 h | 48.08 h | **1.00** | **1.02** | El paquete 5.5 se cerró con 2 días de retraso. Su resultado (no cumple la meta de tiempo) no afecta al valor ganado, que mide trabajo terminado, y se atiende en 5-riesgos.md (R-07) |
| Viernes 4-dic (Revisión 2) | 54.42 h | 49.25 h | 48.08 h | **0.91** | **1.02** | El paquete 5.4 (pruebas y SUS) seguía abierto porque faltaban las respuestas de los participantes, y 6.3 (video) se cerró el 5-dic. El SPI es mayor que 0.90, así que no obliga a una acción, pero 5.4 y 6.3 se terminan antes de la entrega |
| Lunes 7-dic (Entrega) | 57.58 h | 57.58 h | 50.08 h | **1.00** | **1.15** | Con 5.4 y 6.3 cerrados, está terminado todo lo planeado. El CPI de 1.15 no mide eficiencia: 47.08 h son reconstruidas, y en los 3 paquetes medidos (5.5, 5.4 y 6.3) se estimaron 10.51 h y se registraron 3.0 h |

**Cómo Se Calcula El VP:** a la línea base de 47.08 h (21 paquetes terminados antes del 26 de noviembre) se suman 5.5 (2.17 h, termina el 1-dic), 5.4 (5.17 h, termina el 4-dic) y 6.3 (3.17 h, termina el 6-dic). Da 49.25 h el 2-dic, 54.42 h el 4-dic y 57.58 h el 7-dic.

**Lectura del Corte del 1 de Diciembre:** el SPI de 0.96 no es grave, pero es la primera señal real de atraso y coincide con el riesgo R-01 (calendario) de [5-riesgos.md](5-riesgos.md). La respuesta ya está decidida: 5.5 se ejecuta el 2 de diciembre.

---

## 3. Horas Registradas

### Paquetes Pendientes (Se Actualizan Al Cerrar Cada Issue)

| Paquete | Estimado (E) | Hito | Horas Reales | Estado |
|---|---|---|---|---|
| 5.5 Prueba de carga | 2.17 h | Revisión 1 | **1.0 h** (estimada: archivo del script guardado a las 11:24 y segunda corrida a las 11:56 del 3-dic, durante la hora de clase, más el análisis del resultado) | **Cerrado el 3-dic** |
| 5.4 Pruebas y prueba de usabilidad SUS | 5.17 h | Revisión 2 | **1.0 h** (estimada por la consultora: preparar y aplicar la prueba con los 5 participantes y revisar sus respuestas) | **Cerrado el 7-dic** |
| 6.3 Video de demostración | 3.17 h | Entrega | **1.0 h** (estimada: 3 grabaciones de 30, 10 y 4 min; subida a Drive y enlace en el README, unos 18 min) | **Cerrado el 5-dic** |

### Paquetes Construidos

- **21Ppaquetes, 47.08 Horas Esperadas.** Horas reales: **Reconstruidas** en 47.08 h (ver nota de honestidad). Cada issue lleva en su descripción la referencia a este archivo.

### Horas de Gestión (Fuera de La EDT)

Son los documentos del libro. No estaban presupuestados en la EDT, que cubre solo la construcción.

| Fecha | Trabajo | Horas |
|---|---|---|
| Lunes 30-nov | Ajustes a 1-acta.md y README.md; elaboración de 3-cronograma.md y 4-herramientas.md | 2.5 (la consultora indica entre 2 y 3) |
| Martes 1-dic | 5-riesgos.md y cambio de `requirements.txt` | 2.0 |
| Miércoles 2-dic | Elaboración y subida de la carpeta `/flujo` (Misión 7) | 0.5 (estimada) |
| **Subtotal al 2-dic** | | **5.0 h** |
| Jueves 3-dic | Documentos del libro, tablero y preparación de la prueba de usabilidad (sin contar las horas de 5.5) | 3.0 (estimada; la consultora indica de 2 a 4 h diarias) |
| Viernes 4-dic | Documentos del libro, tablero y prueba de usabilidad (sin contar las horas de 5.4) | 3.0 (estimada; de 2 a 4 h diarias) |
| Sábado 5-dic | Documentos del libro y tablero (sin contar las horas del video, que están en 6.3) | 3.0 (estimada; de 2 a 4 h diarias) |
| Domingo 6-dic | Documentos del libro y tablero | 3.0 (estimada; de 2 a 4 h diarias) |
| **Total al 6-dic** | | **17.0 h = $1,593.75 MXN** (entre 13.0 y 21.0 h según el rango de 2 a 4 h diarias) |

Las 17.0 h equivalen al 29.5 % del BAC (57.58 h). Las horas del 7-dic (entrega) no están incluidas. Se analizan en 8-cierre.md: el cronograma original no presupuestó la gestión del proyecto, y es una de las lecciones aprendidas.

---

## 4. Solicitudes De Cambio

En la Revisión 2 (viernes 4 de diciembre) el cliente pide un cambio. **No Se Acepta Ni Se Rechaza Antes De Responder Con Una Solicitud De Cambio** y no se toca el flujo hasta que el cliente la apruebe.

### Formato

| Campo | Contenido |
|---|---|
| Número y fecha | SC-01 y fecha de la solicitud |
| Qué se pide | El cambio, con las palabras del cliente |
| Impacto en alcance | Requisitos y paquetes de la EDT que cambian o se agregan |
| Impacto en horas | Horas adicionales con el método PERT de 3 puntos |
| Impacto en costo de operación | Cambio en el costo mensual, si lo hay (ver 3-cronograma.md, sección 5) |
| Riesgos | Riesgos nuevos o que suben de exposición (ver 5-riesgos.md) |
| Alternativas | Al menos dos formas de atenderlo, con su costo en horas |
| Recomendación | Cuál se recomienda y por qué |
| Decisión del cliente | Aprobada o rechazada, con fecha |

### Registro

| N.º | Fecha | Cambio pedido | Horas adicionales | Decisión | Documentos actualizados |
|---|---|---|---|---|---|
| SC-01 | 4-dic | Se registra cuando el cliente lo pida | Se calcula en la solicitud | Se registra cuando el cliente decida | Si se aprueba: EDT, cronograma y presupuesto |

---

## 5. Cómo Se Mantiene Este Control

- Cada issue de la EDT lleva responsable, estimación (E) e hito; las horas reales se anotan al cerrarlo.
- Antes de cada revisión se cuenta el VG con los issues cerrados y se calcula el SPI y el CPI.
- Un SPI o un CPI menor de 0.90 obliga a anotar una acción en la columna «Qué hacemos».
