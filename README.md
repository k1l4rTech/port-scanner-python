# 🔍 Port Scanner

Un port scanner simple escrito en **Python 3**, diseñado para detectar puertos abiertos en un host objetivo.
Soporta escaneo de rangos de puertos y uso de múltiples hilos para acelerar la búsqueda.

---

## 🚀 Características

- Escaneo de puertos TCP.
- Definición de rango de puertos (`-p 1-65535`).
- Escaneo multithread para mayor velocidad.
- Resultados claros: muestra solo los puertos abiertos.
- Interfaz de línea de comandos sencilla.

---

## 📦 Instalación

Clona el repositorio:

```bash
git clone https://github.com/tuusuario/port-scanner.git
cd port-scanner
```

----

## Uso
```bash
python3 port_scanner.py <host> -p <rango> -t <hilos>

python3 port_scanner.py 192.168.1.1

python3 port_scanner.py example.com -p 1-65535 -t 100
```

-----

| Opción          | Descripción                                  | Ejemplo        |
| --------------- | -------------------------------------------- | -------------- |
| `<host>`        | Host o IP objetivo                           | `192.168.1.10` |
| `-p, --ports`   | Rango de puertos a escanear (default 1-1024) | `-p 20-80`     |
| `-t, --threads` | Número de hilos (default 50)                 | `-t 200`       |

----

🔮 Próximas mejoras
 - Exportar resultados a JSON/CSV.
 - Banner grabbing (detectar servicios en los puertos abiertos).
 - Escaneo UDP.
 - Modo "stealth" con SYN scan (requiere scapy).
 - Interfaz web con Flask.
 
