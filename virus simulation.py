"""
Advanced Malware Spread Simulator 

"""

import random

try:
    import networkx as nx  # type: ignore
except ModuleNotFoundError as exc:
    raise RuntimeError(
        "This script requires the 'networkx' package. Install it with: pip install networkx"
    ) from exc

try:
    import matplotlib.pyplot as plt
except ModuleNotFoundError as exc:
    raise RuntimeError(
        "This script requires the 'matplotlib' package. Install it with: pip install matplotlib"
    ) from exc

def simulate_network(nodes=200, p=0.03, initial_infected=3, beta=0.25, gamma=0.05, steps=80):
    # crate private site
    G = nx.erdos_renyi_graph(nodes, p)

    # stav: 0 = S, 1 = I, 2 = R
    state = {n: 0 for n in G.nodes}
    for n in random.sample(list(G.nodes), initial_infected):
        state[n] = 1

    history = {"S": [], "I": [], "R": []}

    for step in range(steps):
        new_state = state.copy()

        for n in G.nodes:
            if state[n] == 1:
                # neighbor infect
                for neigh in G.neighbors(n):
                    if state[neigh] == 0 and random.random() < beta:
                        new_state[neigh] = 1
                # zotavení
                if random.random() < gamma:
                    new_state[n] = 2

        state = new_state

        S = sum(1 for x in state.values() if x == 0)
        I = sum(1 for x in state.values() if x == 1)
        R = sum(1 for x in state.values() if x == 2)

        history["S"].append(S)
        history["I"].append(I)
        history["R"].append(R)

    return G, history

G, hist = simulate_network()

plt.plot(hist["S"], label="S")
plt.plot(hist["I"], label="I")
plt.plot(hist["R"], label="R")
plt.legend()
plt.title("Simulace šíření ve virtuální síti")
plt.show()
