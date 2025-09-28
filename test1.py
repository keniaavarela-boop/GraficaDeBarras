import matplotlib.pyplot as plt

bar = ['Manzana', 'Fresa', 'Mango', 'Piña']
val = [10, 17, 30, 5]
colors = ['green','pink','yellow','brown']

plt.bar(bar, val, color=colors)

plt.xlabel('FRUTAS')
plt.ylabel('PREFERENCIA')
plt.title('GRÁFICA DE FRUTAS')
plt.show()
