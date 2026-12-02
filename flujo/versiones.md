# Versiones del Flujo

Cada cambio al flujo se sube con un commit a `main` y Render lo despliega de nuevo. Después de cada cambio, el `app.py` de esta carpeta se vuelve a exportar (copiar desde la raíz) y se sube en el mismo commit. El historial completo de cada archivo del flujo se obtiene con:

```
git log --oneline -- app.py static templates requirements.txt
```

## Versiones Registradas

| Fecha | Commit | Cambio | Efecto En El Flujo |
|---|---|---|---|
| 14 a 25-nov-2026 | Historial en git | Construcción de los 3 procesos (21 paquetes de la EDT) | Pre-registro, captura y publicación, consulta del alumno, seguridad y diseño |
| 26-nov-2026 | `83cb90d` | Resultado Aprobado o Reprobado en la consulta del alumno | Proceso 3: el último paso del diagrama (promedio exacto de 70 o más) |
| 1-dic-2026 | `f201891` | Versiones fijas de gunicorn, reportlab y qrcode en `requirements.txt` | Todos: cada despliegue instala las mismas versiones (4-herramientas.md) |

Las filas nuevas se agregan en este archivo con cada cambio posterior, incluido el que el cliente pida en la Revisión 2 si lo aprueba (ver [6-control.md](../6-control.md)).
