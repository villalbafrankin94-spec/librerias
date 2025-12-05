import random

print(random.random())

print(random.randint(7,10))

colores = ["rojo", "verde", "azul", "amarillo"]
print(random.choice(colores))

numeros = [7, 2, 7, 4, 5]
random.shuffle(numeros)
print(numeros)
