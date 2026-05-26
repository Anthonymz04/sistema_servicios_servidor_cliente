import uuid



class ServicioEbooks:
    """
    Simula un microservicio con una Interfaz Específica
    (Estilo Objeto Remoto / RPC)
    
    El cliente debe conocer exactamente:
    - nombres de funciones
    - parámetros
    - estructura del servicio

    Esto genera ACOPLAMIENTO FUERTE.
    """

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
    def obtener_detalles_libro(self, libro_id):    #Ejercicio 1 - El quiebre de la Interfaz Específica
    #def consultar_item_catalogo(self, libro_id):    #Python lanzará un error parecido a este:
                                                    #AttributeError: 'ServicioEbooks' object has no attribute 'obtener_detalles_libro'
        return self._inventario.get(libro_id, None)

    def registrar_orden_compra(self, libro_id, cantidad):

        # Verifica si el libro existe

        if libro_id in self._inventario:

            # Genera un ID único para el pedido

            id_pedido = str(uuid.uuid4())[:8]

            # Calcula el total

            total = self._inventario[libro_id]["precio"] * cantidad

            # Guarda el pedido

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
    """
    Simula un microservicio REST.

    REST utiliza:
    - Recursos (URLs)
    - Verbos HTTP (GET, POST, PUT, DELETE)

    El cliente NO necesita conocer funciones internas.
    Esto reduce el acoplamiento.
    """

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

            # Si el recurso no existe:
            # NO se rompe el programa.
            # REST devuelve un error estructurado.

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

                # Se actualiza el estado del recurso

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
    """
    Microservicio independiente encargado únicamente
    de enviar notificaciones.
    
    Esto representa:
    - desacoplamiento
    - separación de responsabilidades
    - arquitectura basada en microservicios
    """

    def enviar_correo_confirmacion(self, email, datos_pedido):

        print("\n--- MICROservicio de Notificaciones ---")

        print(f"Enviando correo a: {email}")

        print(f"Pedido confirmado: {datos_pedido}")

        print("Correo enviado correctamente.\n")

if __name__ == "__main__":

    print(" SERVIDOR DE MICROSERVICIOS ACTIVO ")

    print("ServicioEbooks iniciado...")
    print("ServicioRestEbooks iniciado...")
    print("MicroservicioNotificaciones iniciado...")

    print("\nEsperando solicitudes del cliente...\n")