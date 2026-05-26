import socket
import pickle
import uuid

HOST = "127.0.0.1"
PORT = 5000


class ServicioEbooks:

    def __init__(self):

        self._inventario = {
            "1": {"titulo": "Sistemas Distribuidos 101", "precio": 25.0},
            "2": {"titulo": "El mito del mes hombre", "precio": 30.0}
        }

        self._pedidos = {}

    # INTERFAZ ESPECÍFICA
    # El cliente debe conocer el nombre EXACTO del método.
    # Si el método cambia de nombre, el cliente se rompe inmediatamente.

    # --- INTERFAZ ESPECÍFICA ---
    def obtener_detalles_libro(self, libro_id):

        return self._inventario.get(libro_id, None)

    def registrar_orden_compra(self, libro_id, cantidad):

        if libro_id in self._inventario:

            id_pedido = str(uuid.uuid4())[:8]

            total = self._inventario[libro_id]["precio"] * cantidad

            self._pedidos[id_pedido] = {
                "libro_id": libro_id,
                "cantidad": cantidad,
                "total": total
            }

            return {
                "id_pedido": id_pedido,
                "total": total,
                "estado": "creado"
            }

        return {"error": "Libro no encontrado"}


# SERVICIO REST

class ServicioRestEbooks:

    def __init__(self):

        self._recursos = {

            "/libros/1": {
                "titulo": "Sistemas Distribuidos 101",
                "precio": 25.0
            },

            "/libros/2": {
                "titulo": "El mito del mes hombre",
                "precio": 30.0
            },

            "/pedidos": {}
        }

    # INTERFAZ UNIFORME REST
    # Todas las operaciones usan SOLO:
    # GET, POST, PUT, DELETE
    # No se crean funciones nuevas para cada acción.

    def peticion_http(self, metodo, url, parametros=None):

        metodo = metodo.upper()

        # GET Obtener un recurso

        if metodo == "GET":

            return self._recursos.get(
                url,
                {"error": "404 Not Found"}
            )

        # POST -> Crear recurso

        elif metodo == "POST":

            if url == "/pedidos":

                id_pedido = str(uuid.uuid4())[:8]

                nueva_url = f"/pedidos/{id_pedido}"

                self._recursos[nueva_url] = {
                    "libro_id": parametros.get("libro_id"),
                    "cantidad": parametros.get("cantidad"),
                    "estado": "creado"
                }

                return {
                    "status": "21 Created",
                    "url_recurso": nueva_url
                }

        # PUT Modificar recurso

        elif metodo == "PUT":

            if url in self._recursos:

                self._recursos[url].update(parametros)

                return {
                    "status": "200 OK",
                    "recurso": self._recursos[url]
                }

        # DELETE Eliminar recurso

        elif metodo == "DELETE":

            if url in self._recursos:

                del self._recursos[url]

                return {
                    "status": "200 OK",
                    "mensaje": "Recurso eliminado"
                }

        return {"error": "405 Method Not Allowed o Recurso Inválido"}


##Ejercicio 3 - Microservicios de notificaciones, simulacion

class MicroservicioNotificaciones:

    def enviar_correo_confirmacion(self, email, datos_pedido):

        return {
            "mensaje": f"Correo enviado a {email}",
            "pedido": datos_pedido
        }


srv_especifico = ServicioEbooks()
srv_rest = ServicioRestEbooks()
srv_notificaciones = MicroservicioNotificaciones()

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server.bind((HOST, PORT))

server.listen()

print(" SERVIDOR DE MICROSERVICIOS ACTIVO ")
print("Esperando solicitudes del cliente...\n")

while True:

    conn, addr = server.accept()

    print(f"Cliente conectado: {addr}")

    data = conn.recv(4096)

    solicitud = pickle.loads(data)

    tipo = solicitud["tipo"]

    respuesta = None

    if tipo == "obtener_libro":

        respuesta = srv_especifico.obtener_detalles_libro(
            solicitud["libro_id"]
        )

    elif tipo == "crear_pedido":

        respuesta = srv_especifico.registrar_orden_compra(
            solicitud["libro_id"],
            solicitud["cantidad"]
        )

    elif tipo == "rest":

        respuesta = srv_rest.peticion_http(
            solicitud["metodo"],
            solicitud["url"],
            solicitud.get("parametros")
        )

    elif tipo == "notificacion":

        respuesta = srv_notificaciones.enviar_correo_confirmacion(
            solicitud["email"],
            solicitud["datos"]
        )

    conn.send(pickle.dumps(respuesta))

    conn.close()