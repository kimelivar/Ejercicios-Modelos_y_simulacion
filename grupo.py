#Sociología: Cooperación en un grupo
#Simularemos un juego de cooperación donde varios participantes deben contribuir a un fondo común
#Mostraremos la contribución de cada jugador a lo largo de las rondas
import random
import matplotlib.pyplot as plt

def cooperation_game_graphic(players, rounds):
    contributions = {f'Player {i+1}': [0] for i in range(players)}
    
    for round in range(1, rounds+1):
        for player in contributions:
            contribution = random.randint(1, 10)
            contributions[player].append(contributions[player][-1] + contribution)

    # Graficamos las contribuciones
    for player, values in contributions.items():
        plt.plot(range(rounds+1), values, marker='o', label=player)
    
    plt.title("Contribuciones acumuladas por jugador")
    plt.xlabel("Rondas")
    plt.ylabel("Contribución acumulada")
    plt.legend()
    plt.show()

cooperation_game_graphic(4, 10)
