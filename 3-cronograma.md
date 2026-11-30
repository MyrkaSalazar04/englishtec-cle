# Misión 3 · Cronograma y Costos

**EnglishTec** · Proyecto: Sistema de Pre-Registro y Consulta de Calificaciones (CLE, TecNM Matehuala)
**Fecha de Elaboración:** 30 de Noviembre de 2026

> **Nota de Honestidad.** La mayor parte del sistema ya estaba construida cuando se redactó esta misión. Por eso las estimaciones de las 3 horas (optimista, más probable y pesimista) se **Reconstruyeron** con la información disponible: la frecuencia de trabajo (casi todos los días, de 2 a 4 horas o más), las fechas de las entregas parciales y los despliegues, y el historial de Git. Las horas **Reales** de cada issue se registran en `6-control.md`, y la diferencia entre lo estimado y lo real se analiza en `8-cierre.md` como lección aprendida.

---

## 1. Estimación Con Tres Puntos (PERT)

Duración Esperada de Cada Paquete De La EDT: **E = (O + 4M + P) / 6**, en horas. O es optimista, M más probable y P pesimista. Cada paquete es de máximo 8 horas, como pide la Misión 2.

| Paquete | Nombre | O | M | P | E (Horas) | Depende De | Ruta Crítica |
|---|---|---|---|---|---|---|---|
| 1.1 | Formulario y validaciones | 2 | 3 | 4 | **3.00** | — | Sí |
| 1.2 | Folio, código y duplicados | 1 | 2 | 4 | **2.17** | 1.1 | Sí |
| 1.3 | Enlace y código QR | 1 | 1.5 | 3 | **1.67** | 1.2 | No |
| 1.4 | Periodo y fechas extra | 1 | 1.5 | 2.5 | **1.58** | 1.1 | No |
| 2.1 | Lista, búsqueda y filtros | 2 | 3 | 4 | **3.00** | 1.2 | Sí |
| 2.2 | Exportar a Excel | 1 | 1.5 | 3 | **1.67** | 2.1 | No |
| 2.3 | Pago, nivel y grupo | 1 | 2.5 | 4 | **2.50** | 2.1 | Sí |
| 2.4 | Corrección, baja y reactivación | 2 | 3 | 4 | **3.00** | 2.3 | No |
| 2.5 | Avisos y datos del examen | 1 | 1.5 | 3 | **1.67** | 1.4 | No |
| 2.6 | Respaldo descargable | 0.5 | 1 | 2 | **1.08** | 2.1 | No |
| 3.1 | Captura manual por grupo | 2 | 3 | 4 | **3.00** | 2.3 | Sí |
| 3.2 | Importación desde Excel | 2 | 3 | 5 | **3.17** | 3.1 | No |
| 3.3 | Publicación y estados | 1 | 2 | 3 | **2.00** | 3.1 | Sí |
| 3.4 | PDF por grupo | 1 | 2 | 3.5 | **2.08** | 3.3 | Sí |
| 4.1 | Acceso con control y código | 1 | 2 | 4 | **2.17** | 1.2 | No |
| 4.2 | Resultado Aprobado o Reprobado | 0.5 | 1 | 2 | **1.08** | 3.3, 4.1 | No |
| 5.1 | Seguridad | 2 | 3 | 4 | **3.00** | 1.2 | No |
| 5.2 | Diseño para celular, tema y accesibilidad | 2 | 3.5 | 5 | **3.50** | 4.1 | No |
| 5.3 | Datos simulados iniciales | 1 | 2.5 | 4 | **2.50** | 2.3 | No |
| 5.4 | Pruebas y prueba de usabilidad SUS | 3 | 5 | 8 | **5.17** | 4.2, 3.2, 3.4, 2.4, 5.1, 5.2, 6.2 | Sí |
| 5.5 | Prueba de carga | 1 | 2 | 4 | **2.17** | 6.2 | No |
| 6.1 | Repositorio y README | 0.5 | 1 | 2 | **1.08** | 1.1 | No |
| 6.2 | Publicación en la nube | 1 | 2 | 4 | **2.17** | 5.1, 5.3 | No |
| 6.3 | Video de demostración | 2 | 3 | 5 | **3.17** | 5.4, 5.5 | Sí |

- **Total Esperado:** 57.58 horas (desviación estándar 2.09 horas; con un 95 % de confianza, entre 53.4 y 61.8 horas).
- **Ya Construido (21 Paquetes):** 47.08 horas.
- **Pendiente (5.4 Pruebas y SUS, 5.5 Prueba de Carga y 6.3 Video):** 10.50 horas.

---

## 2. Dependencias y Ruta Crítica

Se calculó el método de la ruta crítica con las duraciones esperadas, sin limitar los recursos.

- **Ruta Crítica:** 1.1 → 1.2 → 2.1 → 2.3 → 3.1 → 3.3 → 3.4 → 5.4 → 6.3.
- **Duración de La Ruta Crítica:** 26.08 horas.
- **Qué Significa:** un retraso en cualquiera de esos paquetes retrasa la entrega. El resto tiene holgura, que va de 0.9 a 22.0 horas.
- **Dato Importante:** el paquete **5.4 (Pruebas y SUS)** está en la ruta crítica y depende de que 5 personas puedan probar el sistema. Por eso se le dan 3 días de calendario aunque su esfuerzo sea de unas 5 horas.

---

## 3. Diagrama de Gantt

Línea base reconstruida el 30 de noviembre de 2026, con un ritmo de 4 horas por día. Los paquetes en rojo son de la ruta crítica; los marcados como hechos ya están construidos y publicados. Las fechas reales de avance se comparan en `6-control.md`.

```mermaid
gantt
    dateFormat YYYY-MM-DD
    axisFormat %d/%m
    title Cronograma del Sistema CLE · EnglishTec
    section Pre-registro
    1.1 Formulario y validaciones :crit, done, p11, 2026-11-14, 1d
    1.2 Folio, código y duplicados :crit, done, p12, 2026-11-14, 2d
    1.3 Enlace y código QR :done, p13, 2026-11-15, 2d
    1.4 Periodo y fechas extra :done, p14, 2026-11-15, 1d
    section Coordinación
    2.1 Lista, búsqueda y filtros :crit, done, p21, 2026-11-16, 1d
    2.2 Exportar a Excel :done, p22, 2026-11-17, 1d
    2.3 Pago, nivel y grupo :crit, done, p23, 2026-11-16, 2d
    2.4 Corrección, baja y reactivación :done, p24, 2026-11-23, 2d
    2.5 Avisos y datos del examen :done, p25, 2026-11-18, 1d
    2.6 Respaldo descargable :done, p26, 2026-11-17, 2d
    section Calificaciones
    3.1 Captura manual por grupo :crit, done, p31, 2026-11-18, 2d
    3.2 Importación desde Excel :done, p32, 2026-11-19, 2d
    3.3 Publicación y estados :crit, done, p33, 2026-11-19, 1d
    3.4 PDF por grupo :crit, done, p34, 2026-11-20, 2d
    section Consulta del alumno
    4.1 Acceso con control y código :done, p41, 2026-11-21, 1d
    4.2 Resultado Aprobado o Reprobado :done, p42, 2026-11-25, 1d
    section Calidad y seguridad
    5.1 Seguridad :done, p51, 2026-11-21, 2d
    5.2 Diseño para celular, tema y accesibilidad :done, p52, 2026-11-22, 2d
    5.3 Datos simulados iniciales :done, p53, 2026-11-24, 1d
    5.4 Pruebas y prueba de usabilidad SUS :crit, p54, 2026-12-02, 3d
    5.5 Prueba de carga :p55, 2026-12-01, 1d
    section Entrega
    6.1 Repositorio y README :done, p61, 2026-11-24, 1d
    6.2 Publicación en la nube :done, p62, 2026-11-24, 2d
    6.3 Video de demostración :crit, p63, 2026-12-05, 2d
    section Hitos
    Revisión 1 :milestone, r1, 2026-12-02, 0d
    Revisión 2 :milestone, r2, 2026-12-04, 0d
    Entrega :milestone, ent, 2026-12-07, 0d
```

---

## 4. Presupuesto de Construcción

**Fórmula:** Horas Estimadas × Tarifa Por Hora.

**Tarifa Por Hora: $93.75 MXN.**
- Fuente: [PayScale · Salario promedio de un Junior Software Engineer en México](https://www.payscale.com/research/MX/Job=Junior_Software_Engineer/Salary): sueldo base promedio de **$180,000 MXN Al Año** (6 Perfiles, Actualizado El 4 de Septiembre de 2025). Consultada el 30 de Noviembre de 2026.
- Cálculo: $180,000 ÷ 12 meses = $15,000 al mes; $15,000 ÷ 160 horas al mes (40 horas a la semana) = **$93.75 Por Hora**.
- Se usa esta tarifa porque la consultora es una estudiante, es decir, de nivel junior.

| Concepto | Horas | Costo (MXN) |
|---|---|---|
| Construido (21 paquetes) | 47.08 | $4,414.06 |
| Pendiente (3 paquetes) | 10.50 | $984.38 |
| **Total de Construcción** | **57.58** | **$5,398.44** |

Con la incertidumbre de 2 desviaciones estándar, el costo de construcción va de **$5,006.56** a **$5,790.31** MXN.

---

## 5. Presupuesto de Operación Mensual

**Volumen Real Del Cliente.** Según la entrevista al coordinador (consignada en E2), cada periodo hay unos 67 interesados y unos 438 pre-registrados. Son unos 500 registros por periodo, con unas pocas columnas de texto cada uno: la base de datos ocupa menos de 1 MB.

| Servicio | Plan | Precio | Fuente y Fecha |
|---|---|---|---|
| Hospedaje de La Demostración | Render, Web Service gratuito (512 MB de RAM) | $0 al mes | [Render · Precios](https://render.com/pricing.md), consultada el 30/11/2026 |
| Hospedaje para operación real | Render, instancia con menos de 1 CPU y 512 MB de RAM | $7.00 USD al mes | Misma página, consultada el 30/11/2026 |
| Disco persistente de 1 GB (para no perder los datos) | Render, disco | $0.25 USD por GB al mes | Misma página, consultada el 30/11/2026 |
| Espacio de trabajo | Render, Hobby | $0 al mes | Misma página, consultada el 30/11/2026 |
| GitHub (repositorio y tablero) | Cuenta gratuita | $0 al mes | Cuenta gratuita del proyecto |

**Tipo de Cambio:** $19.7268 MXN por dólar (FIX, [Banxico](https://www.banxico.org.mx/tipcamb/tipCamMIAction.do?idioma=es), 30/11/2026).

| Escenario | USD Al Mes | MXN Al Mes | MXN Al Año |
|---|---|---|---|
| **Demostración (Plan Gratuito)** | $0.00 | **$0.00** | $0.00 |
| **Operación Real (Instancia de Pago + Disco de 1 GB)** | $7.25 | **$143.02** | $1,716.23 |

- **Límite del Plan Gratuito:** si nadie usa el sistema por unos minutos, la primera carga tarda cerca de un minuto, y los datos vuelven a la información simulada inicial al reiniciarse. Sirve para la demostración, no para operar.
- **Dependencia del Proveedor:** si Render sube su precio o cierra, el sistema se mueve a otro hospedaje porque es una aplicación estándar de Flask con una base SQLite, y todo el código vive en GitHub.
- **Presupuesto del Cliente:** la Coordinación no ha definido un presupuesto de operación. Para la operación real se propone un **Tope de $150 MXN Al Mes**, que cubre los $143.02 del escenario de operación real. Este tope debe validarse con el coordinador.

---

## 6. Fuentes (Consultadas El 30 de Noviembre de 2026)

- Render. *Pricing.* https://render.com/pricing.md
- PayScale. *Average Junior Software Engineer Salary in Mexico.* https://www.payscale.com/research/MX/Job=Junior_Software_Engineer/Salary
- Banco de México. *Tipo de cambio para solventar obligaciones denominadas en dólares.* https://www.banxico.org.mx/tipcamb/tipCamMIAction.do?idioma=es
