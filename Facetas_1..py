import seaborn as sns
import matplotlib.pyplot as plt

# Cambiar el estilo global
sns.set_style("whitegrid")

print('''
Facetas con "sns.FacetGrid()" puede crear paneles múltiples para comparar diferentes subconjuntos de 
datos.
El comando "sns.FacetGrid()" crea múltiples gráficos a la vez con un solo conjunto de datos.
''')

# Crear un gráfico
df = sns.load_dataset('tips')
g = sns.FacetGrid(df,col="day",hue="sex",height=4,aspect=1.5)
g.map(sns.scatterplot,"total_bill","tip")
g.add_legend()
plt.show()