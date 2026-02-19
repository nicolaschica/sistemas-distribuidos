import socket
import threading

# Configuración del cliente
IP_SERVIDOR = "192.168.1.13" # Ip del servidor al que se conectará el cliente
PORT = 5000

# Función para recibir mensajes del servidor
def recibir(sock):
    while True:
        try:
            msg = sock.recv(1024).decode()
            if not msg:
                break
            print(f"\n{msg}")
        # Si ocurre un error (como desconexión del servidor), salimos del bucle
        except:
            print("Conexión perdida con el servidor.")
            break

# Crear socket y conectarse al servidor
cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
# Conectar al servidor
cliente.connect((IP_SERVIDOR, PORT))

# Iniciar hilo para recibir mensajes del servidor
threading.Thread(target=recibir, args=(cliente,), daemon=True).start()

# Pedir al usuario que ingrese su nombre y unirse al chat
nombre = input("Ingresa tu nombre: ")
cliente.send(f"JOIN {nombre}".encode())

# Instrucciones para el usuario
print("Escribe tu mensaje o la palabra 'EXIT' para salir.")

# Bucle principal para enviar mensajes al servidor
while True:
    msg = input("> ")
    if msg.upper() == "EXIT":
        cliente.send("EXIT".encode())
        break
    cliente.send(f"MSG {msg}".encode())

# Finalmente, cerramos la conexión con el servidor
cliente.close()
