# Resultado De La Prueba De Carga (Paquete 5.5 · Requisito RNF-03)

- **Fecha:** 3 De Diciembre De 2026
- **Sistema Probado:** Https://Englishtec-Cle.Onrender.Com/ (Render, Plan Gratuito, `Gunicorn --Workers 1 --Threads 8`)
- **Script:** [Prueba_Carga.Py](Prueba_Carga.Py), 100 Usuarios Que Disparan Su Petición Al Mismo Tiempo
- **Criterio «Se Cumple Si…»:** Todas Las Respuestas Son Correctas Y El Percentil 95 Del Tiempo De Respuesta Es Menor A 3 Segundos
- **Datos:** Simulados

## Resultado

| Escenario | Correctas | Mediana | p95 | Máximo | Resultado |
|---|---|---|---|---|---|
| A · Pre-Registro (100 Simultáneos) | 100 de 100 | 13.21 s | 24.95 s | 26.45 s | **No Pasa** |
| B · Consulta del Alumno (100 Simultáneos) | 100 de 100 | 16.03 s | 30.31 s | 30.63 s | **No Pasa** |

**Conclusión:** el sistema respondió bien a todos (cero errores), pero no cumple la meta de tiempo con 100 usuarios en el mismo instante. El requisito RNF-03 se registra como **No Cumplido** en el plan gratuito.

## Historial de Intentos

1. **Primer Intento (11:35 a. m.), No Válido.** El script abría 100 conexiones seguras nuevas a la vez desde un solo equipo y las conexiones se cortaron antes de llegar al sistema (error 10054). El registro de Render lo confirma: las peticiones que sí llegaron se respondieron con 200 en menos de un segundo y no había reinicios ni tiempos de espera excedidos del servidor. Lo que se midió fue el límite de conexiones nuevas del equipo de prueba, no el sistema.
2. **Segundo Intento (11:56 a. m.), Válido.** El script se corrigió para que cada usuario abra su conexión y su sesión de forma escalonada y luego todos disparen a la vez sobre la conexión abierta. Es el resultado de la tabla de arriba.

## Interpretación

- **Qué Se Sabe:** no hubo errores; la espera crece con la cantidad de usuarios simultáneos (la mediana es de 13 a 16 s y el máximo de unos 30 s).
- **Qué Se Infiere, Sin Verificar:** las 100 consultas tardaron unos 30 s en total, es decir, unas 3 por segundo (unos 0.3 s cada una). Cada acceso del alumno calcula una contraseña protegida con PBKDF2 (100,000 iteraciones), que usa mucho procesador. En una copia local del sistema el mismo cálculo toma unos 22 ms, así que Render gratuito sería unas 13 veces más lento. La causa más probable es el procesador limitado del plan gratuito; no se midió el uso de procesador en Render.
- **Límite de La Prueba:** una sola corrida por escenario, desde un solo equipo y con el plan gratuito, cuyo rendimiento puede variar.

## Decisión

- **Aceptar y Documentar El Límite.** No se reduce el costo del cifrado de los códigos: con 10 veces menos iteraciones el tiempo bajaría a un valor cercano a la meta, pero sin garantía, a cambio de debilitar la protección de los códigos de los alumnos.
- **Lectura Práctica:** con 100 consultas en el mismo instante, el último alumno espera unos 30 s; repartidas en un minuto, todas se atienden sin esperas largas.
- **Antes de Operar de Verdad:** repetir esta misma prueba en el plan de operación elegido (ver [4-herramientas.md](../4-herramientas.md), decisión D2) y decidir con la Coordinación qué espera es aceptable.
