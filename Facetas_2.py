import seaborn as sns
import matplotlib.pyplot as plt

# Cambiar el estilo global
sns.set_style("whitegrid")

print('''
Facetas con "sns.FacetGrid()" puede crear paneles múltiples para comparar diferentes subconjuntos de 
datos.
El comando "sns.catplot()" puede ser usado para crear gráficos con múltiples facetas.
''')

# Crear un gráfico
df = sns.load_dataset('tips')
sns.catplot(x="total_bill",y="tip",col="day",hue="sex",data=df,height=4,aspect=1.5)
plt.xticks(range(0,250,20),[str(i) for i in range(0,250,20)])
plt.show()