'''
15.1 – Cubos: Um número elevado à terceira potência é chamado de cubo. Faça
a plotagem dos cinco primeiros números elevados ao cubo e, em seguida, dos
primeiros 5.000 números elevados ao cubo.

15.2 – Cubos coloridos: Aplique um colormap ao seu gráfico de cubos.
'''
import matplotlib.pyplot as plt

x_values = list(range(1,5001))
y_values = [x**3 for x in x_values]
plt.scatter(x_values, y_values, c=y_values, cmap=plt.cm.Reds, s=40)

# Define um título gráfico e um nome para os eixos
plt.title("Cubes Numbers", fontsize=24)
plt.xlabel("Value", fontsize=14)
plt.ylabel("Cubes of Value", fontsize=14)

# Define o tamanho dos rótulos das marcações
plt.tick_params(axis='both', labelsize=14)

# Define o intervalo de cada eixo
plt.axis([0, 5000, 0, 125000000000])

plt.show()