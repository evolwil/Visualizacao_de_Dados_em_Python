'''
15.1 – Cubos: Um número elevado à terceira potência é chamado de cubo. Faça
a plotagem dos cinco primeiros números elevados ao cubo e, em seguida, dos
primeiros 5.000 números elevados ao cubo.
'''

import matplotlib.pyplot as plt

input_values = [1, 2, 3, 4, 5]
cubos = [1, 8, 27, 64, 125]

plt.plot(input_values, cubos, linewidth=5)

# Define um título gráfico e um nome para os eixos
plt.title("Cubes Numbers", fontsize=24)
plt.xlabel("Value", fontsize=14)
plt.ylabel("Cubes of Value", fontsize=14)

# Define o tamanho dos rótulos das marcações
plt.tick_params(axis='both', labelsize=14)

plt.show()