import socket
import threading

HOST = "0.0.0.0"
PORT = 5000

clientes = {}
lock = threading.Lock()

# Lista simulada de usuarios válidos
usuarios_validos = ["Juan", "Nicolas", "Carlos"]

# Función para enviar mensajes a todos los clientes excepto al remitente
def broadcast(mensaje, remitente=None):
    with lock:
        for cliente in list(clientes.keys()):
            if cliente != remitente:
                try:
                    cliente.sendall((mensaje + "\n").encode())
                except:
                    cliente.close()
                    del clientes[cliente]

#  Función para manejar cada cliente
def manejar_cliente(conn, addr):
    nombre = None
   
    # Manejo de mensajes del cliente
    try:
        while True:
            data = conn.recv(1024).decode().strip()
            if not data:
                break

            # LOGIN estilo HTTP
            if data.startswith("LOGIN "):
                nombre = data[6:]

                if nombre in usuarios_validos:
                    conn.sendall("200 OK\n".encode())
                    
                    with lock:
                        clientes[conn] = nombre
                    print(f"{nombre} autenticado desde {addr}")
                else:
                    # Usuario no válido
                    conn.sendall("401 ERROR\n".encode())

            # Envío de mensajes solo si está autenticado
            elif data.startswith("MSG "):
                texto = data[4:]
                broadcast(f"{nombre}: {texto}", conn)

            # Salir
            elif data == "EXIT":
                break
                
# Manejo de errores generales
    except:
        conn.sendall("500 INTERNAL SERVER ERROR\n".encode())

# Iniciar servidor
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen()

#print para indicar que el servidor está listo
print(f"Servidor escuchando en el puerto {PORT}...")

# Aceptar conexiones entrantes
while True:
    conn, addr = server.accept()
    threading.Thread(target=manejar_cliente, args=(conn, addr), daemon=True).start()