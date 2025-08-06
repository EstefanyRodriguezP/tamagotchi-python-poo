# 🐣 Tamagotchi en Python - Programación Orientada a Objetos (POO)

Este es un proyecto simple de consola que simula un **Tamagotchi virtual** utilizando los principios de **programación orientada a objetos (POO)** en Python. Fue desarrollado como parte de una tarea del bootcamp de Full Stack Python Trainee en **Skillnest**.

## 📚 Objetivos del proyecto

- Practicar el uso de clases y objetos en Python.
- Implementar asociación de clases (una Persona tiene un Tamagotchi).
- Simular acciones básicas como jugar, alimentar y curar una mascota virtual.

## 🧩 Estructura del proyecto

El programa contiene dos clases principales:

### 👤 Clase `Persona`

- Atributos: `nombre`, `apellido`, `tamagotchi`
- Métodos:
  - `jugar_con_tamagotchi()`
  - `darle_comida()`
  - `curarlo()`

### 🐶 Clase `Tamagotchi`

- Atributos: `nombre`, `color`, `salud`, `felicidad`, `energía`
- Métodos:
  - `jugar()`: +10 felicidad, -5 salud
  - `comer()`: +5 felicidad, +10 salud
  - `curar()`: +20 salud, -5 felicidad

También se implementan validaciones básicas para evitar que la salud o la felicidad bajen de ciertos valores mínimos.

## ▶️ Cómo ejecutar

1. Asegúrate de tener Python 3 instalado.
2. Clona este repositorio:

```bash
git clone https://github.com/EstefanyRodriguezP/tamagotchi-python-poo
cd tamagotchi-python-poo
```

3. Ejecuta el archivo Python:

```bash
python main.py
```

(O simplemente ejecuta el archivo desde tu editor de código preferido, como VS Code.)

## ✨ Ejemplo de uso

```bash
tama1 = Tamagotchi('Milktchi', 'Blanco')
person1 = Persona('Estefany', 'Rodríguez', tama1)

person1.jugar_con_tamagotchi()
person1.darle_comida()
person1.curarlo()

tama1.estado()
```

## 🧠 Aprendizajes

- Uso de clases, atributos y métodos en Python
- Implementación de lógica básica en métodos
- Asociación entre clases (`has-a`)
- Buenas prácticas como validación de estado y encapsulamiento básico

## 📌 Estado del proyecto

- ✅ Finalizado como ejercicio práctico del bootcamp
- 🧪 Abierto a mejoras y extensiones (como agregar estados, niveles de energía o persistencia)

## 📄 Licencia

Este proyecto es parte del proceso de aprendizaje y no tiene licencia específica.  
Puedes usarlo como referencia o base para tus propios proyectos educativos.

---

💻 Desarrollado por [Estefany Rodríguez P.](https://github.com/EstefanyRodriguezP)
