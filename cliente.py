import socket
import pickle

HOST = "127.0.0.1"
PORT = 5000


def enviar_peticion(datos):

    cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    cliente.connect((HOST, PORT))

    cliente.send(pickle.dumps(datos))

    respuesta = pickle.loads(cliente.recv(4096))

    cliente.close()

    return respuesta


# DEMOSTRACIÓN 1
# INTERFAZ ESPECÍFICA

print("\n--- DEMOSTRACIÓN 1: INTERFAZ ESPECÍFICA ---")

libro = enviar_peticion({
    "tipo": "obtener_libro",
    "libro_id": "1"
})

print(f"[Cliente] Datos del libro expuesto: {libro}")

pedido = enviar_peticion({
    "tipo": "crear_pedido",
    "libro_id": "1",
    "cantidad": 2
})

print(f"[Cliente] Resultado del pedido específico: {pedido}")

# DEMOSTRACIÓN 2
# INTERFAZ UNIFORME REST

print("\n--- DEMOSTRACIÓN 2: INTERFAZ UNIFORME (REST) ---")

libro_rest = enviar_peticion({
    "tipo": "rest",
    "metodo": "GET",
    "url": "/libros/1"
})

print(f"[Cliente REST] Recurso obtenido: {libro_rest}")

nuevo_pedido = enviar_peticion({
    "tipo": "rest",
    "metodo": "POST",
    "url": "/pedidos",
    "parametros": {
        "libro_id": "1",
        "cantidad": 2
    }
})

print(f"[Cliente REST] Resultado POST: {nuevo_pedido}")

notificacion = enviar_peticion({
    "tipo": "notificacion",
    "email": "cliente@email.com",
    "datos": nuevo_pedido
})

print(notificacion)

url_pedido = nuevo_pedido["url_recurso"]

actualizar = enviar_peticion({
    "tipo": "rest",
    "metodo": "PUT",
    "url": url_pedido,
    "parametros": {
        "estado": "pagado"
    }
})

print(f"[Cliente REST] Pedido actualizado: {actualizar}")

eliminar = enviar_peticion({
    "tipo": "rest",
    "metodo": "DELETE",
    "url": "/libros/2"
})

print(f"[Cliente REST] Eliminación: {eliminar}")

verificar = enviar_peticion({
    "tipo": "rest",
    "metodo": "GET",
    "url": "/libros/2"
})

print(f"[Cliente REST] Verificación GET: {verificar}")

error = enviar_peticion({
    "tipo": "rest",
    "metodo": "GET",
    "url": "/libros/999"
})

print(error)