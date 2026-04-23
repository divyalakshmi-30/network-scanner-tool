import socket
import threading

target = input("Enter target IP: ")
ports = range(1, 1025)

print(f"\nScanning target: {target}\n")

def scan_port(port):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(1)
    
    result = s.connect_ex((target, port))
    
    if result == 0:
        print(f"[OPEN] Port {port}")
    
    s.close()

threads = []

for port in ports:
    thread = threading.Thread(target=scan_port, args=(port,))
    threads.append(thread)
    thread.start()

for thread in threads:
    thread.join()

print("\nScanning completed.")