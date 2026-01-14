# Clase base: Electrodomestico
class Electrodomestico:
    def __init__(self, nombre):
        self.nombre = nombre  # Atributo público

    def encender(self):
        """Método base que será sobrescrito (polimorfismo)."""
        print(f"El {self.nombre} está encendido.")


# Clase derivada: Lavadora (herencia)
class Lavadora(Electrodomestico):
    def __init__(self, nombre, marca):
        super().__init__(nombre)
        self.__marca = marca  # Atributo privado → encapsulación

    def encender(self):
        """Sobrescritura del método → polimorfismo."""
        print(f"La lavadora {self.__marca} está lavando.")

    def get_marca(self):
        """Método getter para acceder al atributo privado → encapsulación."""
        return self.__marca


# Clase derivada: Nevera (herencia)
class Nevera(Electrodomestico):
    def __init__(self, nombre, temperatura=4):
        super().__init__(nombre)
        self.__temperatura = temperatura  # Atributo privado → encapsulación

    def encender(self):
        """Sobrescritura del método → polimorfismo."""
        print(f"La nevera está enfriando a {self.__temperatura}°C.")

    def ajustar_temperatura(self, nueva_temp):
        """Método con validación → encapsulación."""
        if 0 <= nueva_temp <= 10:
            self.__temperatura = nueva_temp
        else:
            print("Temperatura fuera de rango seguro.")