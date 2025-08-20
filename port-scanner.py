import socket
import argparse
from concurrent.futures import ThreadPoolExecutor

def scan_port(host, port):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1)  # Timeout de 1 segundo
        result = sock.connect_ex((host, port))
        if result == 0:
            print(f"[+] Puerto {port} abierto")
        sock.close()
    except Exception as e:
        pass


def main():
    parser = argparse.ArgumentParser(description="Simple Port Scanner")
    parser.add_argument("host", help="Host o IP a escanear")
    parser.add_argument("-p", "--ports", default="1-1024", help="Rango de puertos, ej: 1-65535")
    parser.add_argument("-t", "--threads", type=int, default=50, help="Número de hilos (default 50)")

    args = parser.parse_args()
    host = args.host

    start_port, end_port = map(int, args.ports.split("-"))

    print(f"\nEscaneando {host} desde el puerto {start_port} al {end_port}...\n")

    with ThreadPoolExecutor(max_workers=args.threads) as executor:
        for port in range(start_port, end_port + 1):
            executor.submit(scan_port, host, port)


if __name__ == "__main__":
    main()
