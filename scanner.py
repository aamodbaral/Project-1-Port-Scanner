import socket
from concurrent.futures import ThreadPoolExecutor

target = input("Enter the target IP address: ")

print(f" Scanning target {target}")
print("==========================================================")


def scan_port(port):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(1)

    try:
        result = s.connect_ex((target, port))
        if result == 0:
            print(f"Port {port} is open")
    except:
        pass

    finally:
        s.close()


# limit threads (important for performance)

with ThreadPoolExecutor(max_workers=200) as executor:
    for port in range(1, 65536):
        executor.submit(scan_port, port)