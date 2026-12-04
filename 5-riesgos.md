# 5 · Registro de riesgos (Misión 5)

- **Proyecto:** Automatización De La Gestión De Calificaciones Y Pre-Registro De La CLE, Tecnm Matehuala
- **Consultora y responsable de todos los riesgos:** Myrka Neftalí Salazar Morales (EnglishTec)
- **Fecha del Registro:** 1 de Diciembre de 2026
- **Escala:** Probabilidad (P) E Impacto (I) Del 1 (Muy Bajo) Al 5 (Muy Alto). Exposición = P × I. Los Valores Son Juicio De La Consultora.

Los riesgos están ordenados de mayor a menor exposición. Los cuatro primeros llevan respuesta completa, tal como lo pide la práctica; los demás también tienen señal y respuesta para no dejarlos al azar.

---

## 1. Registro

| ID | Tipo | Riesgo | P | I | P × I | Señal de Alerta | Respuesta | Responsable |
|---|---|---|---|---|---|---|---|---|
| R-01 | Calendario | El trabajo restante (video, pruebas con 5 usuarios, prueba de carga, riesgos, control y cierre) no alcanza antes de la entrega del lunes 7 de diciembre, 7:00 a.m. | 4 | 5 | **20** | El viernes 4 de diciembre hay issues del hito Entrega sin iniciar | **Mitigar:** terminar primero los paquetes «Debe» y recortar los «Debería» del MoSCoW; dejar el video y 8-cierre.md con su día fijo en el tablero | Myrka |
| R-02 | Proveedor | Render gratuito tiene disco efímero: al reiniciar o redesplegar, la base vuelve a los datos simulados y se pierden las calificaciones cargadas | 5 | 4 | **20** | El sistema se despertó o se redesplegó (aparece `Booting worker` en el registro) y los datos capturados ya no están | **Mitigar:** no redesplegar entre cargar los datos del docente y la prueba de aceptación; descargar la copia de respaldo antes de cada demostración. **Transferir** en operación real: pasar a Render de pago con disco persistente (ver 4-herramientas.md, D2) | Myrka |
| R-03 | Interesados | El docente captura las calificaciones pero olvida publicar el grupo, y el alumno no ve nada | 4 | 4 | **16** | Grupos que siguen en estado «capturado» después de la fecha de cierre del periodo | **Mitigar:** la Coordinación revisa el estado de cada grupo (pendiente, capturado, publicado) y avisa al docente de los que sigan sin publicar | Myrka |
| R-04 | Datos | El archivo de Excel que sube el docente trae errores: calificaciones fuera de 0 a 100, matrículas que no existen o columnas distintas | 4 | 4 | **16** | La importación reporta filas con error, o una calificación importada no coincide con la del archivo | **Mitigar:** probar la importación con archivos con errores y con los datos del docente antes de la entrega, y corregir cualquier fila que se acepte mal | Myrka |
| R-05 | Proveedor | Tras 15 minutos sin tráfico el sistema se duerme y tarda cerca de 1 minuto en abrir durante una revisión o la prueba de aceptación | 5 | 3 | 15 | La primera carga se queda en pantalla de espera | **Mitigar:** abrir el sistema unos minutos antes de cada revisión y de la prueba | Myrka |
| R-07 | Técnico | Con 1 worker y 512 MB, el sistema se degrada con 100 usuarios a la vez | 5 | 3 | 15 | **Materializado El 3-dic-2026** (prueba 5.5): 100 de 100 respuestas correctas, pero p95 de 24.95 s en pre-registro y 30.31 s en consulta contra una meta de 3 s | **Aceptar y Documentar:** se registra como límite del plan gratuito (ver sección 3) y se recomienda repetir la prueba antes de operar de verdad | Myrka |
| R-06 | Datos | Los datos de prueba del docente traen casos que los datos simulados no cubren (nombres largos, repetidos, promedios en el límite de 70) | 3 | 4 | 12 | Un caso del docente produce un resultado distinto al esperado | **Mitigar:** probar de antemano los límites (69.99 y 70, promedio exacto contra promedio redondeado) y los nombres con acentos | Myrka |
| R-08 | Calendario | Las horas reales de los primeros paquetes son estimaciones reconstruidas y el valor ganado queda poco confiable | 4 | 3 | 12 | Horas reales en los issues que no coinciden con los commits del paquete | **Mitigar:** registrar las horas reales de cada issue desde hoy y señalar en 6-control.md cuáles son reconstruidas | Myrka |
| R-09 | Datos | Un alumno ve las calificaciones de otro porque conoce o adivina su código de acceso | 2 | 5 | 10 | Intentos fallidos repetidos sobre una misma matrícula | **Mitigar:** el código se guarda con hash PBKDF2 y el acceso se bloquea 10 minutos al 5.º intento fallido | Myrka |
| R-10 | Interesados | Los docentes no fueron entrevistados y sus necesidades están inferidas; en la prueba pueden pedir algo que no se contempló | 3 | 3 | 9 | Un docente de la prueba pide una función que no existe | **Mitigar:** mostrar el flujo de captura a un docente antes de la entrega y registrar lo que pida como solicitud de cambio | Myrka |
| R-11 | Técnico | Una dependencia sin versión fija cambia de comportamiento en un despliegue futuro | 2 | 3 | 6 | El despliegue instala una versión distinta de la verificada | **Evitar:** el 1 de diciembre se fijaron todas las versiones en `requirements.txt` (ver 4-herramientas.md) | Myrka |

---

## 2. Los Cuatro De Mayor Exposición

1. **R-01 · Calendario (20).** Es el riesgo más grande porque quedan cuatro días y los entregables finales dependen unos de otros.
2. **R-02 · Datos Efímeros En Render (20).** Es el único que puede borrar el trabajo de una prueba sin aviso.
3. **R-03 · Docente No Publica (16).** Es el riesgo del proceso real: si falla, el alumno no recibe lo que el sistema promete.
4. **R-04 · Excel Con Errores (16).** Toca el punto de entrada de los datos, donde un error se arrastra hasta la calificación final.

Tienen señal, respuesta y responsable cada uno en la tabla de la sección 1.

---

## 3. Resultado de la prueba de carga (riesgo R-07)

Detalle completo, con los dos intentos y la interpretación, en [pruebas/resultado_carga.md](pruebas/resultado_carga.md).

- **Qué Pasó (3-dic-2026):** con 100 usuarios simultáneos sobre Render gratuito, el 100 % de las respuestas fue correcto, pero con p95 de 24.95 s en el pre-registro y de 30.31 s en la consulta, contra la meta de 3 s del RNF-03.
- **Respuesta Aplicada:** aceptar el límite y documentarlo, sin debilitar la seguridad del sistema; se repite la prueba antes de operar de verdad.
- **Costo En Horas:** 1.0 h (estimada), registrada en [6-control.md](6-control.md).

---

## 4. Riesgo Activado Por El Docente

Entre la Revisión 2 y la entrega, el docente activará uno de los riesgos del registro. Se registra aquí con los tres datos que pide la práctica.

| Dato | Registro |
|---|---|
| Riesgo activado (ID) | Se completa cuando el docente lo active |
| Qué pasó | Se completa cuando el docente lo active |
| Respuesta aplicada | Se completa cuando el docente lo active |
| Costo en horas | Se completa cuando el docente lo active |

---

## 5. Cómo Se Mantiene Este Registro

- Se revisa en cada revisión (2 y 4 de diciembre) y al cierre.
- Si aparece un riesgo nuevo, se agrega con su P, I y responsable.
- Las horas gastadas en responder a un riesgo se registran en el issue correspondiente y se reflejan en [6-control.md](6-control.md).
