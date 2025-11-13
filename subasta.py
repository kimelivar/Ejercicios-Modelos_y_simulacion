#Economía: Subasta (Auction Bidding Simulation)
#Simularemos una subasta donde varios participantes intentan ganar un ítem
#cómo cambian las pujas a lo largo del tiempo
import random
import matplotlib.pyplot as plt

def auction_simulation_graphic(starting_price, max_rounds):
    current_price = starting_price
    max_bid = starting_price * 2  # Establecemos un límite máximo para la puja
    participants = ['P1', 'P2', 'P3']
    prices = [starting_price]
    
    for round in range(max_rounds):
        for participant in participants:
            if current_price + 1 <= max_bid:  # Aseguramos que el rango sea válido
                bid = random.randint(current_price + 1, max_bid)
                if bid > current_price:
                    current_price = bid
                    prices.append(current_price)
    
    # Graficamos la evolución de las pujas
    plt.plot(prices, marker='o')
    plt.title("Evolución del precio en la subasta")
    plt.xlabel("Ronda")
    plt.ylabel("Precio")
    plt.show()

auction_simulation_graphic(100, 10)
