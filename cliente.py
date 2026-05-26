
from servidor import (
    ServicioEbooks,
    ServicioRestEbooks,
    MicroservicioNotificaciones
)

# DEMOSTRACIÓN 1
# INTERFAZ ESPECÍFICA


print("\n--- DEMOSTRACIÓN 1: INTERFAZ ESPECÍFICA ---")

srv_especifico = ServicioEbooks()

# El cliente conoce exactamente el nombre del método.Si el backend cambia:
# def obtener_detalles_libro()
# por:
# def consultar_item_catalogo()
# el cliente se rompe inmediatamente.



libro = srv_especifico.obtener_detalles_libro("1")

print(f"[Cliente] Datos del libro expuesto: {libro}")

pedido = srv_especifico.registrar_orden_compra(
    libro_id="1",
    cantidad=2
)

print(f"[Cliente] Resultado del pedido específico: {pedido}")

# Preguntas teoricas

##1. ¿Qué sucedió con la aplicación cliente?
#La aplicación cliente fallo inmediatamente porque intento llamar a un metodo 
#que ya no existe en el backend. El cliente dependía completamente del nombre exacto de la función.


# 2. ¿Por qué es peligroso?
# Porque si el backend pertenece a otra empresa y modifica
# nombres de funciones: sistema deja de funcionar, debemos modificar el cliente y
# existe un acoplamiento fuerte



# DEMOSTRACIÓN 2
# INTERFAZ UNIFORME REST

print("\n--- DEMOSTRACIÓN 2: INTERFAZ UNIFORME (REST) ---")

srv_rest = ServicioRestEbooks()

#Ejercicio 2 — PUT y DELETE en REST
#REST: no necesita nuevas funciones específicas, utiliza siempre las mismas operaciones: 
#GET, POST, PUT, DELETE y todo se manipula mediante: recursos (URLs) y verbos HTTP.
 

libro_rest = srv_rest.peticion_http(
    "GET",
    "/libros/1"
)

print(f"[Cliente REST] Recurso obtenido: {libro_rest}")


# POST (Crear pedido)

nuevo_pedido = srv_rest.peticion_http(
    "POST",
    "/pedidos",
    {
        "libro_id": "1",
        "cantidad": 2
    }
)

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


# PUT (Actualizar estado del pedido)
# Se utiliza la URL devuelta por POST

url_pedido = nuevo_pedido["url_recurso"]

actualizar = srv_rest.peticion_http(
    "PUT",
    url_pedido,
    {
        "estado": "pagado"
    }
)

print(f"[Cliente REST] Pedido actualizado: {actualizar}")

# DELETE Eliminar recurso

eliminar = srv_rest.peticion_http(
    "DELETE",
    "/libros/2"
)

print(f"[Cliente REST] Eliminación: {eliminar}")

# GET Verificar eliminación

verificar = srv_rest.peticion_http(
    "GET",
    "/libros/2"
)

print(f"[Cliente REST] Verificación GET: {verificar}")

# Como el recurso ya no existe:
# REST devuelve: {"error": "404 Not Found"}
# El programa NO se detiene.


# EJERCICIO 4
# Detección de errores en REST

error = srv_rest.peticion_http(
    "GET",
    "/libros/999"
)

print(error)


# El libro 999 no existe.
# REST devuelve un mensaje estructurado:
# {"error": "404 Not Found"}
# Python NO lanza una excepción crítica.

