# Flujo de Los 3 Procesos

Sistema de Pre-Registro y Consulta de Calificaciones · CLE, TecNM Matehuala · Consultora: Myrka Neftalí Salazar Morales (EnglishTec)

El Flujo Corre En La Nube: https://englishtec-cle.onrender.com/ (Render, ver [4-herramientas.md](../4-herramientas.md)). Los datos Son Simulados.

Cada paso del diagrama corresponde a una ruta del código; la correspondencia está en [codigo.md](codigo.md).

## Vista General: Cómo Se Pasan Los Datos de Un Proceso Al Siguiente

```mermaid
flowchart LR
    P1["Proceso 1<br/>Pre-registro"] -->|"registro del alumno, folio y código"| T1[("Tabla alumnos")]
    T1 -->|"pago, nivel y grupo<br/>asignados por Coordinación"| P2["Proceso 2<br/>Captura y publicación<br/>de calificaciones"]
    P2 -->|"calificaciones por unidad<br/>y estado del grupo"| T2[("Tablas calificaciones<br/>y grupos")]
    T2 -->|"solo si el grupo está publicado"| P3["Proceso 3<br/>Consulta del alumno"]
    T1 -->|"folio, pago y examen"| P3
```

## Proceso 1 · Pre-Registro

**Disparador:** El Alumno Abre El Enlace o Escanea El Código QR de La Coordinación.

```mermaid
flowchart TD
    A(["Disparador: el alumno abre el enlace o el QR"]) --> B{"¿Periodo abierto<br/>o tiene fecha extra?"}
    B -- No --> B1["Mensaje: periodo cerrado,<br/>pide fecha extra a la Coordinación"]
    B -- Sí --> C["El alumno llena el formulario"]
    C --> D{"¿Datos válidos?<br/>nombre, control, carrera,<br/>semestre, teléfono, correo, tipo"}
    D -- No --> D1["Mensaje con el campo que falla"]
    D1 --> C
    D -- Sí --> E{"¿El número de control<br/>ya existe?"}
    E -- "Registro dado de baja" --> E1["Mensaje: pedir a la Coordinación<br/>que lo reactive"]
    E -- "Ya pre-registrado" --> E2["Mensaje con su folio existente"]
    E -- No --> F["Genera folio y código de acceso<br/>guarda el código con hash PBKDF2"]
    F --> G[("Se guarda el registro del alumno")]
    G --> H["Reporte al alumno:<br/>folio y código de acceso"]
    G --> I["Coordinación: el alumno aparece<br/>en su lista de pre-registrados"]
    I --> J{"¿Pago recibido?"}
    J -- Sí --> K["Coordinación registra el pago,<br/>asigna nivel y grupo"]
    K --> L[("Alumno listo para el Proceso 2")]
    J -- No --> J1["Queda pendiente de pago"]
```

## Proceso 2 · Captura y Publicación de Calificaciones

**Disparador:** El Docente Inicia Sesión y Abre Un Grupo Con Alumnos Asignados.

```mermaid
flowchart TD
    A(["Disparador: el docente inicia sesión<br/>bloqueo de 10 min al 5.º intento fallido"]) --> B["Abre su grupo"]
    B --> C{"¿Cómo captura?"}
    C -- Manual --> D["Escribe U1 a U4 de cada alumno"]
    C -- "Importa Excel o CSV" --> E["Sube el archivo<br/>máximo 5 MB"]
    E --> E1{"¿Tiene columna de control<br/>y 4 columnas de unidades?"}
    E1 -- No --> E2["Mensaje con lo que falta"]
    E1 -- Sí --> F
    D --> F{"Valida cada fila:<br/>control del grupo,<br/>número entre 0 y 100"}
    F -- "Fila con error" --> G["Se reporta la fila y el motivo,<br/>no se guarda"]
    F -- "Fila correcta" --> H[("Se guarda la calificación<br/>el grupo queda en capturado: borrador")]
    G --> I["Reporte al docente:<br/>filas correctas y errores"]
    H --> I
    I --> J{"¿El docente publica el grupo?"}
    J -- No --> J1["Sigue en borrador:<br/>el alumno no ve nada"]
    J -- Sí --> K[("Grupo en estado publicado")]
    K --> L["Reporte a la Coordinación:<br/>PDF del grupo con su estado"]
    K --> M[("Datos listos para el Proceso 3")]
```

## Proceso 3 · Consulta del Alumno

**Disparador:** El Alumno Entra a «Alumno» Con Su Número de Control y Su Código.

```mermaid
flowchart TD
    A(["Disparador: el alumno escribe<br/>número de control y código"]) --> B{"¿Acceso bloqueado?"}
    B -- Sí --> B1["Mensaje: bloqueado 10 minutos"]
    B -- No --> C{"¿Control y código correctos?"}
    C -- No --> C1["Mensaje con los intentos que le quedan<br/>al 5.º fallo se bloquea"]
    C -- Sí --> D{"¿Registro dado de baja?"}
    D -- Sí --> D1["Mensaje: acercarse a la Coordinación"]
    D -- No --> E["Muestra folio, tipo, nivel,<br/>pago y datos del examen"]
    E --> F{"¿Su grupo está publicado<br/>y tiene calificaciones?"}
    F -- No --> F1["Sin calificaciones todavía"]
    F -- Sí --> G["Muestra U1 a U4 y la general<br/>promedio de las 4 unidades"]
    G --> H{"¿Promedio exacto<br/>de 70 o más?"}
    H -- Sí --> I["Resultado: Aprobado"]
    H -- No --> J["Resultado: Reprobado"]
```

## Qué Recibe Cada Interesado

- **Alumno:** Al pre-registrarse, su folio y su código de acceso; al consultar, su estado de pago, nivel, grupo, examen de ubicación y, si el grupo está publicado, sus cuatro calificaciones, la general y Aprobado o Reprobado.
- **Docente:** Al capturar o importar, el número de filas guardadas y la lista de filas con error y su motivo; al publicar, la confirmación con el número de alumnos.
- **Coordinación:** Lista de pre-registrados con búsqueda y filtros, exportación a Excel, PDF de calificaciones por grupo con su estado, y copia de respaldo descargable.
