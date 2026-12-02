# 6 · Control y Cambios (Misión 6)

- **Proyecto:** Automatización de la gestión de calificaciones y pre-registro de la CLE, TecNM Matehuala
- **Consultora:** Myrka Neftalí Salazar Morales (EnglishTec)
- **Tablero:** GitHub Projects del Proyecto (Un Issue Por Paquete de La EDT, Con Responsable, Estimación e Hito)
- **Última Actualización:** 1 de Diciembre de 2026

> **Nota de Honestidad.** Los 21 paquetes construidos se terminaron antes de que existiera este control, y no se registraron sus horas en su momento. Sus horas reales están **Reconstruidas** (ver [3-cronograma.md](3-cronograma.md)), así que el CPI de esa parte no mide eficiencia. El control real empieza con los paquetes pendientes (5.4, 5.5 y 6.3), cuyas horas sí se registran al momento. Las horas de gestión (documentos del libro) sí son reales y están declaradas por la consultora.

---

## 1. Método

Se usa el valor ganado **Medido En Horas**, con la base de la EDT.

- **BAC (Presupuesto Total):** 57.58 horas = $5,398.44 MXN a $93.75 por hora (ver sección 4 de 3-cronograma.md).
- **VP (Valor Planeado):** horas esperadas (E) de los paquetes que la línea base del Gantt ya tenía que haber terminado a esa fecha.
- **VG (valor Ganado):** horas esperadas (E) de los paquetes cuyo issue está **cerrado** a esa fecha. Un paquete a medias vale 0.
- **CR (Costo Real):** horas reales registradas en los issues.
- **SPI = VG / VP.** Menor que 1: va atrasado. **CPI = VG / CR.** Menor que 1: está costando más de lo estimado.
- **EAC (Estimación Al Terminar) = BAC / CPI.**

---

## 2. Valor Ganado Por Revisión

| Fecha | VP (Valor Planeado) | VG (Valor Ganado) | CR (Costo Real) | SPI = VG / VP | CPI = VG / CR | Qué Hacemos |
|---|---|---|---|---|---|---|
| Lunes 30-nov (Revisión 0) | 47.08 h | 47.08 h | 47.08 h (reconstruidas) | 1.00 | 1.00 (no es medición) | Está construido todo lo planeado; seguir con 5.5, 5.4 y 6.3 según el Gantt |
| Martes 1-dic (corte informativo) | 49.25 h | 47.08 h | 47.08 h | **0.96** | 1.00 | El paquete 5.5 (prueba de carga) estaba planeado para hoy y no se hizo porque el día se usó en 5-riesgos.md y `requirements.txt`. Se hace el 2-dic antes de la revisión |
| Miércoles 2-dic (Revisión 1) | 49.25 h | Se calcula con los issues cerrados ese día | Se calcula con las horas registradas | VG / 49.25 | VG / CR | Se completa en la revisión |
| Viernes 4-dic (Revisión 2) | 54.42 h | Se calcula con los issues cerrados ese día | Se calcula con las horas registradas | VG / 54.42 | VG / CR | Se completa en la revisión |
| Lunes 7-dic (Entrega) | 57.58 h | Se calcula con los issues cerrados ese día | Se calcula con las horas registradas | VG / 57.58 | VG / CR | Se completa en la entrega |

**Cómo Se Calcula El VP:** a la línea base de 47.08 h (21 paquetes terminados antes del 26 de noviembre) se suman 5.5 (2.17 h, termina el 1-dic), 5.4 (5.17 h, termina el 4-dic) y 6.3 (3.17 h, termina el 6-dic). Da 49.25 h el 2-dic, 54.42 h el 4-dic y 57.58 h el 7-dic.

**Lectura del Corte del 1 de Diciembre:** el SPI de 0.96 no es grave, pero es la primera señal real de atraso y coincide con el riesgo R-01 (calendario) de [5-riesgos.md](5-riesgos.md). La respuesta ya está decidida: 5.5 se ejecuta el 2 de diciembre.

---

## 3. Horas Registradas

### Paquetes Pendientes (Se Actualizan Al Cerrar Cada Issue)

| Paquete | Estimado (E) | Hito | Horas Reales | Estado |
|---|---|---|---|---|
| 5.5 Prueba de Carga | 2.17 h | Revisión 1 | Se registra al cerrar el issue | Abierto |
| 5.4 Pruebas y Prueba de Usabilidad SUS | 5.17 h | Revisión 2 | Se registra al cerrar el issue | Abierto |
| 6.3 Video de Demostración | 3.17 h | Entrega | Se registra al cerrar el issue | Abierto |

### Paquetes Construidos

- **21 Paquetes, 47.08 Horas Esperadas.** Horas reales: **Reconstruidas** en 47.08 h (ver nota de honestidad). Cada issue lleva en su descripción la referencia a este archivo.

### Horas de Gestión (Fuera de La EDT)

Son los documentos del libro. No estaban presupuestados en la EDT, que cubre solo la construcción.

| Fecha | Trabajo | Horas |
|---|---|---|
| Lunes 30-nov | Ajustes a 1-acta.md y README.md; elaboración de 3-cronograma.md y 4-herramientas.md | 2.5 (la consultora indica entre 2 y 3) |
| Martes 1-dic | 5-riesgos.md y cambio de `requirements.txt` | 2.0 |
| **Total Al 1-dic** | | **4.5 h = $421.88 MXN** |

Estas horas se siguen sumando hasta la entrega (este archivo, el flujo, el video y 8-cierre.md) y se analizan en 8-cierre.md: el cronograma original no presupuestó la gestión del proyecto, y es una de las lecciones aprendidas.

---

## 4. Solicitudes de Cambio

En la Revisión 2 (viernes 4 de diciembre) el cliente pide un cambio. **No Se Acepta Ni Se Rechaza Antes de Responder Con Una Solicitud de Cambio** y no se toca el flujo hasta que el cliente la apruebe.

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

| N.º | Fecha | Cambio Pedido | Horas Adicionales | Decisión | Documentos Actualizados |
|---|---|---|---|---|---|
| SC-01 | 4-dic | Se registra cuando el cliente lo pida | Se calcula en la solicitud | Se registra cuando el cliente decida | Si se aprueba: EDT, cronograma y presupuesto |

---

## 5. Cómo Se Mantiene Este Control

- Cada issue de la EDT lleva responsable, estimación (E) e hito; las horas reales se anotan al cerrarlo.
- Antes de cada revisión se cuenta el VG con los issues cerrados y se calcula el SPI y el CPI.
- Un SPI o un CPI menor de 0.90 obliga a anotar una acción en la columna «Qué hacemos».
