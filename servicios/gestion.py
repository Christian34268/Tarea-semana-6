# servicios/gestion.py

# Importar las clases desde el módulo de modelos
from modelos.electrodomestico import Electrodomestico, Lavadora, Nevera

def ejecutar_demo():
    """
    Función que demuestra los conceptos de POO:
    - Herencia: uso de clases derivadas.
    - Encapsulación: acceso controlado a atributos privados.
    - Polimorfismo: mismo método, comportamientos distintos.
    """
    # Crear instancias
    electro = Electrodomestico("Microondas")
    lavadora = Lavadora("Lavadora", "LG")
    nevera = Nevera("Nevera", 3)

    # Polimorfismo: llamada al mismo método con comportamientos distintos
    electro.encender()   # Comportamiento base
    lavadora.encender()  # Comportamiento específico
    nevera.encender()    # Comportamiento específico

    # Encapsulación: acceso controlado a atributos privados
    print(f"Marca de la lavadora: {lavadora.get_marca()}")
    nevera.ajustar_temperatura(2)
    nevera.encender()