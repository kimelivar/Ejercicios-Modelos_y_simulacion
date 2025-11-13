#Inteligencia Artificial: Sistema Multiagente Sim
#Crearemos un sistema simple donde múltiples agentes toman decisiones al azar para moverse en un espacio 2D
#Visualizaremos el movimiento de varios agentes en un espacio 2D con gráficos.
import random
import matplotlib.pyplot as plt

class Agent:
    def __init__(self, name):
        self.name = name
        self.position = [random.randint(0, 10), random.randint(0, 10)]
    
    def move(self):
        move_direction = random.choice(['up', 'down', 'left', 'right'])
        if move_direction == 'up':
            self.position[1] += 1
        elif move_direction == 'down':
            self.position[1] -= 1
        elif move_direction == 'left':
            self.position[0] -= 1
        elif move_direction == 'right':
            self.position[0] += 1

def simulate_agents_graphic(agents, rounds):
    positions = {agent.name: [agent.position[:]] for agent in agents}

    for _ in range(rounds):
        for agent in agents:
            agent.move()
            positions[agent.name].append(agent.position[:])
    
    # Graficamos las trayectorias
    for agent, path in positions.items():
        x, y = zip(*path)
        plt.plot(x, y, marker='o', label=agent)
    
    plt.title("Trayectoria de agentes en 2D")
    plt.xlabel("Posición X")
    plt.ylabel("Posición Y")
    plt.legend()
    plt.grid(True)
    plt.show()

# Creación y simulación de los agentes
agents = [Agent(f'Agent {i}') for i in range(3)]
simulate_agents_graphic(agents, 10)
