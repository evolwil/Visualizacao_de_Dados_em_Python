'''
15.3 – Movimento molecular: Modifique rw_visual.py substituindo plt.scatter()
por plt.plot(). Para simular o percurso de um grão de pólen na superfície de
uma gota d’água, passe rw.x_values e rw.y_values e inclua um argumento
linewidth. Utilize 5.000 em vez de 50.000 pontos.
'''

# Plotando o passeio aleatório

import matplotlib.pyplot as plt

from random_walk import RandomWalk

# Continua criando novos passeios enquanto o programa estiver ativo 
while True:
    # Cria um passeio aleatório e plota os pontos 
    rw = RandomWalk(5000)
    rw.fill_walk()

    # Define o tamanho da janela de plotagem 
    plt.figure(figsize=(10,6))

    point_numbers = list(range(rw.num_points))
    plt.scatter(rw.x_values, rw.y_values, c=point_numbers, cmap=plt.cm.Reds, s=1)

    plt.plot(rw.x_values, rw.y_values, linewidth=3)

    # Remove os eixos
    plt.gca().get_xaxis().set_visible(False)
    plt.gca().get_yaxis().set_visible(False)
    

    plt.show()

    keep_running = input("Make another walk? (y/n): ")
    if keep_running == 'n':
        break