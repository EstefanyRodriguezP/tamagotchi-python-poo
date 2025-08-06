""" M4_AE4_ABP-Ejercicio individual
** Crea la clase Persona con los atributos mencionados
** Crea la clase Tamagotchi con los atributos mencionados
** Desarrolla los métodos de jugar_con_tamagotchi(), darle_comida() y curarlo() para la clase Persona
** Desarrolla los métodos de jugar(), comer() y curar() para la clase Tamagotchi
** Crea una instancia de Persona y asígnale una instancia de Tamagotchi al atributo tamagotchi
** Haz que la persona le de comer, cure y juegue con su tamagotchi
BONUS NINJA: Modulariza tus clases, colocándolas en distintos archivos
BONUS SENSEI: Usa la herencia para crear subclases de Tamagotchi con sus personajes. Hecha un vistazo aquí.  """

class Persona:

    #__init__(nombre, apellido, tamagotchi)
    def __init__(self, nombre, apellido, tamagotchi):
        self.nombre = nombre
        self.apellido = apellido
        self.tamagotchi = tamagotchi

    #Métodos:

    def __str__(self):
        return f'Nombre: {self.nombre} - Apellido: {self.apellido} - Tamagotchi --> {self.tamagotchi}'

    #jugar_con_tamagotchi(): juega e invoca el método de tamagotchi jugar()
    def jugar_con_tamagotchi(self):
        self.tamagotchi.jugar()
        return self

    #darle_comida(): le da de comer su tamagotchi invocando al método de tamagotchi comer()
    def darle_comida(self):
        self.tamagotchi.comer()
        return self

    #curarlo(): sana las heridas de su tamagotchi invocando al método de tamagotchi curar()
    def curarlo(self):
        self.tamagotchi.curar()
        return self


class Tamagotchi:

    #__init__(nombre, color). Puedes colocar valores default para salud, felicidad y energía
    def __init__(self, nombre, color, salud = 10, felicidad = 10, energia = 10):
        self.nombre = nombre
        self.color = color
        self.salud = salud
        self.felicidad = felicidad
        self.energia = energia

    #Métodos:

    def __str__(self):
        return f'Nombre Tamagotchi: {self.nombre} - Color: {self.color} - Salud: {self.salud} - Felicidad: {self.felicidad} - Energía: {self.energia}'

    #jugar(): incrementa la felicidad el 10, disminuye la salud en 5
    def jugar(self):
        if self.salud >= 5:
            self.felicidad += 10
            self.salud -= 5
            print(f'Has jugado con {self.nombre}!')
            return self
        else:
            print(f'No es posible jugar, tu tamagotchi tiene {self.salud} puntos de salud')
            return self

    #comer(): incrementa la felicidad en 5, aumenta la salud en 10
    def comer(self):
        self.felicidad += 5
        self.salud += 10
        print(f'Has dado de comer a {self.nombre}!')
        return self

    #curar(): incrementa la salud en 20, disminuye la felicidad en 5
    def curar(self):
        if self.felicidad >= 5:
            self.salud += 20
            self.felicidad -= 5
            print(f'Has curado a {self.nombre}!')
            return self
        else:
            print(f'No es posible curar, tu tamagotchi tiene {self.salud} puntos de felicidad')
            return self
        
    def estado(self):
        print(f"--- Estado de {self.nombre} ---")
        print(f"Color     : {self.color}")
        print(f"Salud     : {self.salud}")
        print(f"Felicidad : {self.felicidad}")
        print(f"Energía   : {self.energia}")
        

tama1 = Tamagotchi('Milktchi', 'Blanco')
person1 = Persona('Estefany', 'Rodríguez', tama1)
print(person1)

person1.jugar_con_tamagotchi()
tama1.estado()
person1.darle_comida()
tama1.estado()
person1.curarlo()
tama1.estado()