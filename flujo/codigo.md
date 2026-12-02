# Código del Flujo

El flujo es el sistema mismo: una aplicación Flask que corre en Render. Esta carpeta guarda su **export**: una copia de `app.py` (el archivo que contiene todas las reglas del flujo), igual a la que está desplegada. El `app.py` de la raíz del repositorio es el que usa Render; el de esta carpeta se vuelve a copiar y se sube con un commit cada vez que el flujo cambia, y cada copia queda registrada en [versiones.md](versiones.md).

- **Export del Flujo (Esta Carpeta):** [`app.py`](app.py)
- **Archivo Que Ejecuta Render:** [`app.py`](../app.py) En La Raíz
- **Pantallas de Los Tres Roles:** Carpeta [`static/`](../static) (`app.js`, `admin.js`, `codigo.js`, `style.css`) y [`templates/index.html`](../templates/index.html)
- **Dependencias Fijas:** [`requirements.txt`](../requirements.txt)
- **Arranque En La Nube:** `gunicorn app:app --workers 1 --threads 8`
- **Secretos:** `SECRET_KEY` y `FORCE_HTTPS` Como Variables de Entorno En Render; El Código No Contiene Ninguna Clave.

## De Cada Paso del Diagrama a Su Ruta En `app.py`

| Proceso | Paso del Diagrama | Ruta | Quién La Usa |
|---|---|---|---|
| 1 | Consultar periodo, fecha del examen y avisos | `GET /api/publico` | Alumno |
| 1 | Validar y registrar al alumno; generar folio y código | `POST /api/preregistro` | Alumno |
| 1 | Obtener el enlace y el código QR del pre-registro | `GET /api/coord/link` · `GET /api/coord/qr.png` | Coordinación |
| 1 | Abrir o cerrar el periodo; fechas extra | `POST /api/coord/periodo` · `POST /api/coord/extras` | Coordinación |
| 1 | Lista, búsqueda y filtros de pre-registrados | `GET /api/coord/alumnos` | Coordinación |
| 1 | Registrar pago, asignar nivel y grupo | `POST /api/coord/alumnos/<id>/pago` · `/nivel` · `/grupo` | Coordinación |
| 1 | Corregir datos, dar de baja, reactivar | `POST /api/coord/alumnos/<id>/editar` · `/baja` · `/reactivar` | Coordinación |
| 1 | Exportar a Excel y copia de respaldo | `GET /api/coord/export.xlsx` · `GET /api/coord/respaldo` | Coordinación |
| 2 | Iniciar sesión (bloqueo al 5.º intento) | `POST /api/login` | Docente y Coordinación |
| 2 | Ver sus grupos y alumnos | `GET /api/docente/grupos` · `GET /api/docente/grupo/<id>` | Docente |
| 2 | Captura manual (valida 0 a 100) | `POST /api/docente/grupo/<id>/guardar` | Docente |
| 2 | Importar Excel o CSV | `POST /api/docente/grupo/<id>/importar` | Docente |
| 2 | Publicar el grupo | `POST /api/docente/grupo/<id>/publicar` | Docente |
| 2 | PDF de calificaciones del grupo con su estado | `GET /api/coord/grupo/<id>/pdf` | Coordinación |
| 3 | Consulta con control y código; Aprobado o Reprobado | `POST /api/consulta` | Alumno |

## Reglas Que Aplican En Todos Los Procesos

- Cada ruta del personal exige el rol correcto (`need("coordinacion")` o `need("docente")`).
- Toda petición que cambia datos lleva el encabezado `X-CSRF-Token`.
- Los códigos de alumno se guardan con hash PBKDF2, nunca en texto claro.
- Calificación aprobatoria: promedio exacto de las 4 unidades de 70 o más.
