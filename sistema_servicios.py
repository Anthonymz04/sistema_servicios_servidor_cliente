import uuid

# =====================================================================
# SIMULACIÓN DE MICROSERVICIOS (BACKEND)
# =====================================================================

class ServicioEbooks:
    """Simula un microservicio con una Interfaz Específica (Estilo Objeto Remoto)"""
    def __init__(self):
        # Base de datos simulada en el servidor (Objeto con estado)
        self._inventario = {
            "1": {"titulo": "Sistemas Distribuidos 101", "precio": 25.0},
            "2": {"titulo": "El mito del mes hombre", "precio": 30.0}
        }
        self._pedidos = {}

    # --- INTERFAZ ESPECÍFICA ---
    def obtener_detalles_libro(self, libro_id):    #Ejercicio 1 - El quiebre de la Interfaz Específica
    #def consultar_item_catalogo(self, libro_id):    #Python lanzará un error parecido a este:
                                                    #AttributeError: 'ServicioEbooks' object has no attribute 'obtener_detalles_libro'
        return self._inventario.get(libro_id, None)

#1. ¿Qué sucedió con la aplicación cliente?
#La aplicación cliente fallo inmediatamente porque intento llamar a un metodo 
#que ya no existe en el backend. El cliente dependía completamente del nombre exacto de la función.


    def registrar_orden_compra(self, libro_id, cantidad):
        if libro_id in self._inventario:
            id_pedido = str(uuid.uuid4())[:8]
            total = self._inventario[libro_id]["precio"] * cantidad
            self._pedidos[id_pedido] = {"libro_id": libro_id, "cantidad": cantidad, "total": total}
            return {"id_pedido": id_pedido, "total": total, "estado": "creado"}
        return {"error": "Libro no encontrado"}


class ServicioRestEbooks:
    """Simula un microservicio accesible mediante una Interfaz Uniforme (Estilo REST)"""
    def __init__(self):
        self._recursos = {
            "/libros/1": {"titulo": "Sistemas Distribuidos 101", "precio": 25.0},
            "/libros/2": {"titulo": "El mito del mes hombre", "precio": 30.0},
            "/pedidos": {}
        }

    # --- INTERFAZ UNIFORME (Solo 4 operaciones fijas) ---
    def peticion_http(self, metodo, url, parametros=None):
        metodo = metodo.upper()
        
        if metodo == "GET":
            # Obtener el estado de un recurso
            return self._recursos.get(url, {"error": "404 Not Found"})
            
        elif metodo == "POST":
            # Crear un nuevo recurso
            if url == "/pedidos":
                id_pedido = str(uuid.uuid4())[:8]
                nueva_url = f"/pedidos/{id_pedido}"
                self._recursos[nueva_url] = {
                    "libro_id": parametros.get("libro_id"),
                    "cantidad": parametros.get("cantidad"),
                    "estado": "creado"
                }
                return {"status": "21 Created", "url_recurso": nueva_url}
                
        elif metodo == "PUT":
            # Modificar un recurso existente (Transferir nuevo estado)
            if url in self._recursos:
                self._recursos[url].update(parametros)
                return {"status": "200 OK", "recurso": self._recursos[url]}
                
        elif metodo == "DELETE":
            # Eliminar un recurso
            if url in self._recursos:
                del self._recursos[url]
                return {"status": "200 OK", "mensaje": "Recurso eliminado"}
                
        return {"error": "405 Method Not Allowed o Recurso Inválido"}

# =====================================================================
# APLICACIÓN CLIENTE (FRONTEND SIMULADO)
# =====================================================================


#Ejercicio 3 - Microservicios de notificaciones, simulacion
class MicroservicioNotificaciones:
    """Simula un microservicio independiente de correos"""

    def enviar_correo_confirmacion(self, email, datos_pedido):
        print("\n--- MICROservicio de Notificaciones ---")
        print(f"Enviando correo a: {email}")
        print(f"Pedido confirmado: {datos_pedido}")
        print("Correo enviado correctamente.\n")


if __name__ == "__main__":

    print("--- DEMOSTRACIÓN 1: INTERFAZ ESPECÍFICA (Aproximación a Objeto Remoto) ---")
    srv_especifico = ServicioEbooks()
    
    # El cliente conoce exactamente el nombre de los métodos del objeto remoto
    libro = srv_especifico.obtener_detalles_libro("1")
    print(f"[Cliente] Datos del libro expuesto: {libro}")
    
    pedido = srv_especifico.registrar_orden_compra(libro_id="1", cantidad=2)
    print(f"[Cliente] Resultado del pedido específico: {pedido}\n")


    print("--- DEMOSTRACIÓN 2: INTERFAZ UNIFORME (Estilo REST) ---")
    srv_rest = ServicioRestEbooks()
    
    # El cliente interactúa mapeando todo a Recursos (URLs) y Verbos (GET/POST)
    libro_rest = srv_rest.peticion_http("GET", "/libros/1")
    print(f"[Cliente REST] Recurso obtenido: {libro_rest}")
    
    nuevo_pedido = srv_rest.peticion_http("POST", "/pedidos", {"libro_id": "1", "cantidad": 2})
    print(f"[Cliente REST] Resultado POST: {nuevo_pedido}")


#Parte del ejercicio 3
# Invocar microservicio de notificaciones
# En este ejercicio podemos determinar una representacion de una arquitectura desacoplada
# donde el sistema de pedidos y el sistema de correos son servicios independientes. 
# Cada uno con su propia responsabilidad


    servicio_notificaciones = MicroservicioNotificaciones()

    servicio_notificaciones.enviar_correo_confirmacion(
        "cliente@email.com",
        nuevo_pedido
    )



#Ejercicio 2 — PUT y DELETE en REST
#REST: no necesita nuevas funciones específicas, utiliza siempre las mismas operaciones: 
#GET, POST, PUT, DELETE y todo se manipula mediante: recursos (URLs) y verbos HTTP.
    
    # PUT (Cambiar estado)
    
    url_pedido = nuevo_pedido["url_recurso"]

    actualizar = srv_rest.peticion_http(
        "PUT",
        url_pedido,
        {"estado": "pagado"}
    )

    print(f"[Cliente REST] Pedido actualizado: {actualizar}")

    # DELETE (Eliminar libro)
    

    eliminar = srv_rest.peticion_http(
        "DELETE",
        "/libros/2"
    )

    print(f"[Cliente REST] Eliminación: {eliminar}")


    # GET (Verificar eliminación)
    

    verificar = srv_rest.peticion_http(
        "GET",
        "/libros/2"
    )

    print(f"[Cliente REST] Verificación GET: {verificar}")

    
    #Ejercicio 4 - Análisis crítico REST

    error = srv_rest.peticion_http("GET", "/libros/999")
    print(error)




