#Biología: Comportamiento animal (Simulación de movimientos)
#Simularemos el movimiento de un animal buscando comida en un espacio 2D

import random
import matplotlib.pyplot as plt

def animal_movement_graphic(steps):
    position = [0, 0]
    x_positions = [0]
    y_positions = [0]
    directions = ['up', 'down', 'left', 'right']
    
    for _ in range(steps):
        move = random.choice(directions)
        if move == 'up':
            position[1] += 1
        elif move == 'down':
            position[1] -= 1
        elif move == 'left':
            position[0] -= 1
        elif move == 'right':
            position[0] += 1
        x_positions.append(position[0])
        y_positions.append(position[1])

    # Graficamos el movimiento
    plt.plot(x_positions, y_positions, marker='o')
    plt.title("Movimiento del animal en el plano 2D")
    plt.xlabel("Posición X")
    plt.ylabel("Posición Y")
    plt.grid(True)
    plt.show()

animal_movement_graphic(20)
