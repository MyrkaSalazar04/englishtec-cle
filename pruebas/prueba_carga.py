"""Prueba de carga del Sistema CLE (paquete 5.5, requisito RNF-03).

Simula N usuarios (por omisión 100) que envían su petición en el mismo instante:
  A) Pre-registro: cada usuario envía el formulario con un número de control distinto.
  B) Consulta: cada usuario entra con su número de control y su código.

Cada usuario abre primero su propia conexión y su propia sesión (como un navegador),
de forma escalonada; después TODOS disparan su petición al mismo tiempo sobre esa
conexión abierta. Así se mide al sistema y no el límite de conexiones nuevas del
equipo desde donde se corre la prueba.

Criterio «se cumple si…»: todas las respuestas son correctas y el percentil 95
del tiempo de respuesta es menor a 3 segundos.

Uso:  python prueba_carga.py
      python prueba_carga.py https://englishtec-cle.onrender.com 100
Solo usa la biblioteca estándar de Python. Los datos son simulados.
"""
import http.client, json, statistics, sys, threading, time
from urllib.parse import urlparse

BASE = (sys.argv[1] if len(sys.argv) > 1 else "https://englishtec-cle.onrender.com").rstrip("/")
N = int(sys.argv[2]) if len(sys.argv) > 2 else 100
LIMITE_P95 = 3.0
U = urlparse(BASE)

# Alumnos simulados de la semilla (número de control, código de acceso)
ALUMNOS = [("20000001", "GQ49-6RAF"), ("20000004", "39H5-93S4"), ("20000006", "78S3-V835"),
           ("20000009", "M58E-T9ZG"), ("20000041", "XW93-WMN7"), ("20000081", "8L8H-EJAV")]


class Usuario:
    """Un navegador simulado: una conexión abierta y una cookie de sesión."""
    def __init__(self):
        self.cookie, self.token, self.conn = "", None, None

    def abrir(self):
        cls = http.client.HTTPSConnection if U.scheme == "https" else http.client.HTTPConnection
        self.conn = cls(U.hostname, U.port, timeout=60)

    def pedir(self, metodo, ruta, datos=None):
        cab = {"Content-Type": "application/json", "Connection": "keep-alive"}
        if self.cookie: cab["Cookie"] = self.cookie
        if self.token: cab["X-CSRF-Token"] = self.token
        cuerpo = json.dumps(datos).encode() if datos is not None else None
        t0 = time.perf_counter()
        try:
            self.conn.request(metodo, ruta, body=cuerpo, headers=cab)
            r = self.conn.getresponse(); raw = r.read()
            for h in r.msg.get_all("Set-Cookie") or []: self.cookie = h.split(";")[0]
            try: js = json.loads(raw or b"{}")
            except Exception: js = {}
            return r.status, js, time.perf_counter() - t0
        except Exception as e:
            return 0, {"error": f"{type(e).__name__}: {e}"}, time.perf_counter() - t0


def escenario(nombre, accion):
    resultados, cerrojo = [], threading.Lock()
    listo = threading.Barrier(N)                 # todos disparan al mismo tiempo
    entrada = threading.Semaphore(10)            # la preparación se hace escalonada

    def hilo(i):
        u = Usuario(); fallo_previo = None
        with entrada:
            for _ in range(3):                   # hasta 3 intentos para abrir la sesión
                try:
                    u.abrir(); s, c, _ = u.pedir("GET", "/api/csrf")
                    if s == 200 and c.get("token"): u.token = c["token"]; break
                    fallo_previo = f"No se pudo abrir la sesión ({s} {c.get('error', '')})"
                except Exception as e:
                    fallo_previo = f"No se pudo conectar ({type(e).__name__})"
                time.sleep(1)
        try: listo.wait(timeout=180)
        except threading.BrokenBarrierError: pass
        r = accion(i, u) if not fallo_previo or u.token else (0, {"error": fallo_previo}, 0.0, False)
        with cerrojo: resultados.append(r)

    hilos = [threading.Thread(target=hilo, args=(i,)) for i in range(N)]
    [h.start() for h in hilos]; [h.join() for h in hilos]
    tiempos = sorted(r[2] for r in resultados)
    ok = sum(1 for r in resultados if r[3])
    p95 = tiempos[min(len(tiempos) - 1, int(round(0.95 * (len(tiempos) - 1))))]
    paso = ok == N and p95 < LIMITE_P95
    print(f"\n== {nombre} ==")
    print(f"Usuarios simultáneos: {N} · Correctas: {ok}/{N} · Con error: {N - ok}")
    print(f"Tiempo de respuesta (s): mínimo {tiempos[0]:.2f} · mediana {statistics.median(tiempos):.2f} · p95 {p95:.2f} · máximo {tiempos[-1]:.2f}")
    errores = {}
    for r in resultados:
        if not r[3]:
            k = (r[0], str(r[1].get("error", ""))[:70]); errores[k] = errores.get(k, 0) + 1
    for (codigo, msg), n in errores.items(): print(f"  Error {codigo} {msg}: {n} veces")
    print("RESULTADO:", "PASA" if paso else "NO PASA", f"(criterio: todas correctas y p95 < {LIMITE_P95:g} s)")
    return paso


def preregistro(i, u):
    corrida = int(time.time()) % 10000
    datos = dict(nombre=f"Usuario Carga {i:03d}", control=f"9{corrida:04d}{i:05d}", carrera="Ingeniería En Sistemas", semestre="3",
                 telefono="4890000%03d" % i, correo=f"carga{i}@correo.com", tipo="Inscripción")
    s, c, t = u.pedir("POST", "/api/preregistro", datos)
    return s, c, t, s == 201 and "folio" in c


def consulta(i, u):
    control, codigo = ALUMNOS[i % len(ALUMNOS)]
    s, c, t = u.pedir("POST", "/api/consulta", dict(control=control, codigo=codigo))
    return s, c, t, s == 200 and "nombre" in c


if __name__ == "__main__":
    print(f"Sistema: {BASE} · {N} usuarios · {time.strftime('%d/%m/%Y %H:%M:%S')}")
    print("Despertando el sistema (puede tardar cerca de 1 minuto en Render gratuito)...")
    u = Usuario(); u.abrir(); s, c, t = u.pedir("GET", "/api/publico")
    if s != 200: sys.exit(f"No respondió correctamente ({s}). Abre el sistema en el navegador y vuelve a intentar.")
    print(f"Listo en {t:.1f} s.")
    if not c.get("periodo_abierto"):
        sys.exit("El periodo de pre-registro está cerrado. Entra como Coordinación y ábrelo antes de la prueba.")
    a = escenario("Escenario A · Pre-registro", preregistro)
    b = escenario("Escenario B · Consulta del alumno", consulta)
    print("\nPRUEBA 5.5:", "PASA" if a and b else "NO PASA")
