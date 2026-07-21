# Sistema de Chat Distribuido (Cliente–Servidor)

Este proyecto es un **sistema distribuido tipo Cliente–Servidor** desarrollado en Python que permite la comunicación en tiempo real entre múltiples clientes conectados a un servidor central a través de la red local mediante conectores (*sockets*). El servidor gestiona la concurrencia utilizando múltiples hilos (`threading`) y mantiene el estado de los usuarios conectados en memoria RAM.

---

## 🛠️ Tecnologías Utilizadas

* **Lenguaje de Programación:** Python 3.x (uso de módulos nativos `socket` y `threading`).
* **Comunicación de Red:** Sockets TCP/IP para transmisión bidireccional de datos.
* **Concurrencia:** Hilos independientes (`threading`) para la atención simultánea de múltiples clientes.
* **Persistencia Temporal:** Gestión de estado y clientes conectados en memoria RAM (diccionario).

---

## 📋 Características Principales

* **Arquitectura Distribuida:** Comunicación eficiente por red entre nodos independientes funcionando como una plataforma de chat unificada.
* **Manejo de Concurrencia:** Atención multitarea de múltiples clientes sin bloqueo del servidor central.
* **Tolerancia a Fallos:** Detección automática de caídas de red o desconexiones inesperadas para liberar recursos sin interrumpir el servicio.
* **Mensajería en Tiempo Real:** Retransmisión instantánea de mensajes (*broadcast*) hacia todos los usuarios activos.

---

## 📁 Estructura del Proyecto

* **`servidor.py`**: Inicia el servidor socket, gestiona las conexiones entrantes en hilos independientes y realiza el *broadcast* de mensajes.
* **`cliente.py`**: Interfaz de consola para el usuario; se conecta a la IP del servidor para enviar y recibir mensajes.

---

## 📦 Instalación y Ejecución Local

### 1. Iniciar el Servidor
En la máquina que actuará como nodo servidor central, ejecuta:
```bash
python servidor.py
