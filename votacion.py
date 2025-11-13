#Ciencias políticas: Simulación de votación
#Simularemos una votación entre tres candidatos, donde los votantes eligen uno al azar
#Representaremos los votos recibidos por cada candidato en un gráfico de barras

import random
import matplotlib.pyplot as plt

def voting_simulation_graphic(voters):
    candidates = {'Candidate A': 0, 'Candidate B': 0, 'Candidate C': 0}
    
    for _ in range(voters):
        vote = random.choice(list(candidates.keys()))
        candidates[vote] += 1

    # Graficamos los resultados
    names = list(candidates.keys())
    votes = list(candidates.values())
    
    plt.bar(names, votes, color=['blue', 'green', 'red'])
    plt.title("Resultados de la votación")
    plt.xlabel("Candidatos")
    plt.ylabel("Votos recibidos")
    plt.show()

voting_simulation_graphic(100)
