import socket
import threading

IP_SERVIDOR = "192.168.1.13"  # Cambia por la IP del servidor
PORT = 5000

def recibir(sock):
    while True:
        try:
            msg = sock.recv(1024).decode()
            if not msg:
                break
            print("\n" + msg.strip())
        except:
            print("Conexión perdida con el servidor.")
            break

# Crear conexión
cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
cliente.connect((IP_SERVIDOR, PORT))

# 🔹 LOGIN
usuario = input("Ingresa tu usuario: ")
cliente.sendall(f"LOGIN {usuario}".encode())

respuesta = cliente.recv(1024).decode().strip()
print("Servidor:", respuesta)

if "200" not in respuesta:
    print("No autenticado. Cerrando conexión.")
    cliente.close()
    exit()

# Hilo para recibir mensajes
threading.Thread(target=recibir, args=(cliente,), daemon=True).start()

print("Escribe tu mensaje o 'EXIT' para salir.")

while True:
    msg = input("> ")

    if msg.upper() == "EXIT":
        cliente.sendall("EXIT".encode())
        break

    cliente.sendall(f"MSG {msg}".encode())

cliente.close()