import socket
import threading

HOST = "0.0.0.0" # Escuchar en todas las interfaces
PORT = 5000 # Puerto para el chat

# Diccionario para almacenar clientes conectados
clientes = {}
# Lock para sincronizar el acceso a la lista de clientes
lock = threading.Lock()

# Función para enviar un mensaje a todos los clientes excepto el remitente
def broadcast(mensaje, remitente=None):
    with lock:
        for cliente in list(clientes.keys()):
            if cliente != remitente:
                try:
                    cliente.sendall(mensaje.encode())
                except:
                    cliente.close()
                    del clientes[cliente]

# Función para manejar la conexión de cada cliente
def manejar_cliente(conn, addr):
    nombre = None
    try:
        while True:
            data = conn.recv(1024).decode().strip()
            if not data:
                break

            if data.startswith("JOIN "):
                nombre = data[5:]
                with lock:
                    clientes[conn] = nombre
                # Notificar a todos los clientes que un nuevo usuario se ha unido
                print(f"{nombre} conectado desde {addr}")
                # Enviar mensaje de bienvenida al nuevo cliente
                broadcast(f"{nombre} se ha unido al chat", conn)

            # Si el cliente envía un mensaje, lo retransmitimos a los demás
            elif data.startswith("MSG "):
                texto = data[4:]
                if nombre:
                    broadcast(f"{nombre}: {texto}", conn)

            # Si el cliente envía "EXIT", lo desconectamos
            elif data == "EXIT":
                break

    # Si ocurre un error (como desconexión inesperada), simplemente salimos del bucle            
    except:
        pass
    
    # Finalmente, aseguramos que el cliente se desconecte correctamente y se elimine de la lista de clientes
    finally:
        with lock:
            if conn in clientes:
                print(f"{clientes[conn]} se desconectó")
                del clientes[conn]
        conn.close()

# Iniciar servidor
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen()
# Imprimir mensaje de que el servidor está listo
print(f"Servidor escuchando en el puerto {PORT}...")

# Aceptar conexiones entrantes y manejar cada cliente en un hilo separado
while True:
    conn, addr = server.accept()
    threading.Thread(target=manejar_cliente, args=(conn, addr), daemon=True).start()
