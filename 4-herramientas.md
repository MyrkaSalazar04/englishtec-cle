# 4 · Herramientas y Arquitectura (Misión 4)

- **Proyecto:** Automatización de La Gestión de Calificaciones y Pre-Registro de La Coordinación de Lenguas Extranjeras (CLE), TecNM Matehuala
- **Consultora:** Myrka Neftalí Salazar Morales (EnglishTec)
- **Fecha de Consulta de Fuentes:** 1 de Diciembre de 2026
- **Datos del Sistema:** Solo Simulados

---

## 1. Opciones Evaluadas

Se evaluaron cinco formas de automatizar los tres procesos (pre-registro, captura y publicación de calificaciones, consulta del alumno). Los requisitos que condicionan la elección vienen de [2-alcance.md](2-alcance.md): tres roles con permisos distintos (RF de coordinación, docente y alumno), calificación en borrador o publicada, regla de aprobación de 70 con promedio de cuatro unidades, importación desde Excel, constancia en PDF y protección de datos del alumno.

- **A. Web Propia en Render** (Flask + SQLite, código en GitHub). Es lo que ya funciona.
- **B. Microsoft Forms + Excel.** Formulario para el pre-registro y libro de Excel para las calificaciones.
- **C. Google Forms + Sheets + Apps Script.** Lo mismo con herramientas de Google y scripts para la lógica.
- **D. Airtable.** Base de datos con formularios y vistas por usuario.
- **E. Power Apps.** Aplicación de bajo código de Microsoft.

### Datos Verificados de Cada Opción

| Opción | Dato Relevante | Fuente (Consultada 1-dic-2026) |
|---|---|---|
| A. Render | Plan gratuito: 750 horas de instancia al mes; se apaga tras 15 min sin tráfico y tarda cerca de 1 min en despertar; el sistema de archivos es efímero (los cambios locales se pierden al reiniciar o redesplegar) y no admite discos persistentes | [Render, Free](https://render.com/docs/free) |
| C. Google Apps Script | Cuenta gmail.com: 6 min por ejecución, 90 min diarios de disparadores, 100 destinatarios de correo al día | [Google, Apps Script quotas](https://developers.google.com/apps-script/guides/services/quotas?hl=en) |
| D. Airtable | Plan gratuito: 1,000 registros por base y 5 editores; plan Team: USD 24 por colaborador al mes (USD 20 si es anual) | [Airtable, planes](https://support.airtable.com/docs/en/airtable-plans) |
| E. Power Apps | Plan Premium: USD 20 por usuario al mes pagado anualmente; para usar las apps en producción cada usuario necesita licencia; el plan Developer es gratuito pero solo para construir y probar | [Microsoft, Power Apps pricing](https://www.microsoft.com/en-us/power-platform/products/power-apps/pricing) |
| B. Microsoft Forms + Excel | La licencia gratuita Office 365 A1 para instituciones educativas incluye Word, Excel, PowerPoint y Teams; la página oficial no menciona Forms, por lo que su disponibilidad depende de cada institución. Se evalúa suponiendo que sí está disponible (el caso más favorable para esta opción) | [Microsoft, preguntas frecuentes de educación](https://www.microsoft.com/es-mx/education/products/frequently-asked-questions) |

> Los criterios cualitativos (fidelidad, seguridad, mantenimiento) son **juicio de la consultora**, no un dato de las fuentes. Aun suponiendo el caso más favorable para B, el resultado no cambia: su limitación es de lógica (roles y publicación), no de licencia.

---

## 2. Matriz de Decisión Ponderada

Escala de 1 (malo) a 5 (muy bueno). La Puntuación Final Está Sobre 100: Suma de Peso X Calificación, Entre 5.

| Criterio | Peso | A. Web propia | B. Forms + Excel | C. Google + Script | D. Airtable | E. Power Apps |
|---|---|---|---|---|---|---|
| Fidelidad al proceso (roles, borrador/publicado, aprobado, PDF, importación) | 25 | 5 | 2 | 2 | 3 | 4 |
| Seguridad y privacidad de los datos del alumno | 20 | 4 | 2 | 2 | 3 | 4 |
| Costo para el Tec | 15 | 4 | 4 | 5 | 2 | 1 |
| Límites de escala (100 alumnos, 10 grupos, carga simultánea) | 15 | 3 | 3 | 3 | 2 | 4 |
| Mantenimiento por personal del Tec | 15 | 3 | 4 | 3 | 4 | 3 |
| Portabilidad (sin atarse a un proveedor o licencia) | 10 | 5 | 3 | 3 | 2 | 1 |
| **Total (sobre 100)** | **100** | **81** | **57** | **57** | **55** | **62** |

**Resultado:** gana la opción A con 81 puntos; la segunda es Power Apps con 62.

**Por Qué No Son Las Otras:**
- B y C no sostienen la regla de que el alumno solo vea calificaciones publicadas ni los permisos por rol sin lógica adicional que se vuelve frágil.
- D se queda corta con el plan gratuito (1,000 registros y 5 editores: con 5 docentes más la coordinación ya se agotan los editores) y el plan de pago cuesta por colaborador.
- E cumple el proceso, pero exige licencia por usuario (USD 20 al mes) y ata el sistema a Microsoft.

**Límite Honesto de La Opción Elegida:** en el plan gratuito de Render el disco es efímero, así que **La Base de Datos Vuelve A Los Datos Simulados Al Reiniciar**. Sirve para el prototipo y la demostración, no para operar. Ver decisión D2.

---

## 3. Ficha del stack

Versiones tomadas del registro de despliegue en Render (instalación del 26-nov-2026, commit `83cb90d`).

| Pieza | Tipo | Versión Exacta | Qué Hace Aquí | Alternativa Descartada |
|---|---|---|---|---|
| Python | Lenguaje | 3.14.10 | Ejecuta todo el servidor | Node.js: sin ventaja para este caso y se pierde lo ya construido |
| Flask | Framework web | 3.1.3 | Rutas, sesiones y respuestas del sistema | Django: más pesado para 3 procesos |
| Werkzeug | Librería (dependencia de Flask) | 3.1.9 | Manejo de solicitudes y hash PBKDF2 de los códigos de alumno | Bcrypt: una dependencia más sin necesidad |
| Jinja2 | Librería (dependencia de Flask) | 3.1.6 | Plantillas HTML | Ninguna, viene con Flask |
| itsdangerous | Librería (dependencia de Flask) | 2.2.0 | Firma de la cookie de sesión | Ninguna, viene con Flask |
| click · blinker · MarkupSafe | Librerías (dependencias de Flask) | 8.5.1 · 1.9.0 · 3.0.4 | Comandos, señales y escape de texto HTML | Ninguna, vienen con Flask |
| SQLite | Base de datos | Módulo estándar de Python (`data/cle.db`) | Guarda alumnos, grupos, pagos y calificaciones | PostgreSQL: se reserva para operación real (D2) |
| gunicorn | Servidor de producción | 27.0.1 | Atiende solicitudes (`--workers 1 --threads 8`) | Servidor de desarrollo de Flask: no es apto para producción |
| openpyxl | Librería | 3.1.5 (et-xmlfile 2.0.0) | Importa calificaciones desde Excel y exporta la copia de respaldo | pandas: mucho más pesado |
| reportlab | Librería | 5.1.2 (charset-normalizer 3.5.3) | Genera el PDF de calificaciones | Convertir HTML a PDF: dependencias del sistema |
| qrcode + Pillow | Librerías | 8.2 + 13.0.0 | Genera códigos QR | Ninguna razón para otra |
| HTML, CSS y JavaScript | Interfaz | Sin framework (`app.js`, `admin.js`, `codigo.js`, `style.css`) | Pantallas de los tres roles | React: complejidad que no se necesita |
| Render | Alojamiento | Plan gratuito | Publica el sistema en https://englishtec-cle.onrender.com/ | Ver sección 1 |
| GitHub | Control de versiones y tablero | Repositorio público | Código, issues, hitos y tablero | Ninguna |

**Regla de La Práctica:** si una pieza no se puede explicar, no entra. Todas las de la tabla se justifican con su columna «Qué hace aquí».

**Hallazgo a Corregir:** `requirements.txt` solo fija la versión de Flask (3.1.3) y openpyxl (3.1.5). gunicorn, reportlab y qrcode quedan sin fijar, así que un despliegue futuro podría instalar versiones distintas y cambiar el comportamiento. Se propone fijar las tres con las versiones de esta ficha.

---

## 4. Arquitectura

```mermaid
flowchart LR
    subgraph Usuarios
        A[Alumno]
        D[Docente]
        C[Coordinación]
    end

    subgraph Render["Render (plan gratuito, HTTPS)"]
        G["gunicorn<br/>1 worker, 8 hilos"]
        F["Flask app.py<br/>roles, CSRF, bloqueo de acceso"]
        S[("SQLite<br/>data/cle.db")]
        P["PDF y QR<br/>reportlab, qrcode"]
        X["Importar y respaldar<br/>openpyxl"]
        ST["Archivos estáticos<br/>HTML, CSS, JS"]
    end

    GH["GitHub<br/>código, issues, tablero"]

    A -->|consulta calificaciones publicadas| G
    D -->|captura, importa y publica| G
    C -->|pre-registro, grupos, pagos, bajas| G
    G --> F
    F --> S
    F --> P
    F --> X
    F --> ST
    GH -->|cada push a main redespliega| Render
```

**Cómo Fluye La Información:**
1. El usuario entra desde el navegador; todo el tráfico pasa por HTTPS.
2. Flask valida el rol (`need(rol)`) y el token CSRF antes de leer o escribir.
3. El docente captura o importa calificaciones: quedan en borrador. Solo al publicar el grupo el alumno las ve.
4. El alumno entra con matrícula y código de acceso (guardado con hash PBKDF2) y ve su resultado: Aprobado si el promedio exacto es 70 o más, Reprobado si no.
5. Cada cambio en `main` de GitHub dispara un nuevo despliegue en Render.

---

## 5. Decisiones de Diseño

### D1 · Dónde Se Construye El Sistema
- **Qué Había Que Decidir:** plataforma para los tres procesos.
- **Opciones:** web propia, Forms + Excel, Google + Apps Script, Airtable, Power Apps.
- **Elección:** web propia en Render.
- **Consecuencia:** mayor control y fidelidad al proceso (81 contra 62 del segundo lugar), sin costo de licencias. A cambio, alguien con conocimientos de Python debe mantenerlo.

### D2 · Dónde Se Guardan Los Datos
- **Qué Había Que Decidir:** base de datos para alumnos, pagos y calificaciones.
- **Opciones:** SQLite en archivo, PostgreSQL en Render, hojas de cálculo.
- **Elección:** SQLite para el prototipo.
- **Consecuencia:** no requiere instalar ni pagar nada y es suficiente para 100 alumnos simulados. Pero en el plan gratuito de Render el archivo se pierde al reiniciar (fuente: Render, Free). **Para Operar de Verdad Se Recomienda Pasar Al Plan de Pago de Render:** servicio web desde USD 7 al mes (512 MB) más disco persistente a USD 0.25 por GB al mes, o PostgreSQL desde USD 6 al mes (fuente: [Render, precios](https://render.com/pricing.md), consultada 1-dic-2026). Con un disco de 1 GB el costo aproximado es de USD 7.25 al mes, muy por debajo del tope de operación propuesto de $150 MXN al mes. El sistema ya ofrece descargar una copia de respaldo.

### D3 · Cómo Entra El Alumno
- **Qué Había Que Decidir:** forma de identificar al alumno sin exponer calificaciones ajenas.
- **Opciones:** solo matrícula, matrícula más fecha de nacimiento, matrícula más código individual.
- **Elección:** matrícula más código individual, guardado con hash PBKDF2, con bloqueo de 10 minutos al 5.º intento fallido.
- **Consecuencia:** una matrícula no basta para ver calificaciones de otra persona. Costo: la Coordinación debe entregar el código a cada alumno.

### D4 · Cuándo Ve El Alumno Su Calificación
- **Qué Había Que Decidir:** separar captura de publicación.
- **Opciones:** visible desde que se captura, o visible solo al publicar.
- **Elección:** estados del grupo pendiente → capturado (borrador) → publicado; la consulta del alumno solo muestra lo publicado.
- **Consecuencia:** el docente puede corregir sin que el alumno vea cifras provisionales. Riesgo: si el docente olvida publicar, el alumno no ve nada; queda registrado en [5-riesgos.md](5-riesgos.md).

### D5 · Cuántos Procesos Atienden
- **Qué Había Que Decidir:** configuración de gunicorn.
- **Opciones:** varios workers, o un worker con varios hilos.
- **Elección:** `--workers 1 --threads 8`.
- **Consecuencia:** evita conflictos de escritura entre procesos sobre SQLite y cabe en los 512 MB del plan gratuito. Limita la concurrencia: la prueba de carga del 3-dic-2026 con 100 usuarios simultáneos dio todas las respuestas correctas, pero con p95 de 25 a 30 s contra la meta de 3 s (ver [pruebas/resultado_carga.md](pruebas/resultado_carga.md)). Se acepta como límite del plan gratuito.

### D6 · Dónde Viven Los Secretos
- **Qué Había Que Decidir:** cómo guardar la clave de sesión y las opciones de seguridad.
- **Opciones:** dentro del código, o como variables de entorno.
- **Elección:** variables de entorno (`SECRET_KEY`, `FORCE_HTTPS=1`) configuradas en Render.
- **Consecuencia:** el repositorio es público y no contiene ninguna clave. Las contraseñas de demostración que aparecen en el README son solo de cuentas simuladas.

---

## 6. Cierre de La Misión

- **Microsoft 365 (Opción B):** evaluada en su caso más favorable; la conclusión no depende de ese dato (sección 2).
- **Versiones del Stack:** se fijan en `requirements.txt` las que usa el despliegue (gunicorn 27.0.1, reportlab 5.1.2, qrcode 8.2), de modo que cada instalación futura sea idéntica a la verificada.
- **Operación Real:** el prototipo queda en el plan gratuito con datos simulados. Si la Coordinación decidiera operarlo, la ruta es Render de pago con disco persistente (decisión D2, con costo estimado incluido).
