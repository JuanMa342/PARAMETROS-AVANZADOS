import seaborn as sns
import matplotlib.pyplot as plt

# Cambiar el estilo global
sns.set_style("whitegrid")

print('''
Puedes específicar colores en funciones de Seaborn.
''')

# Crear un gráfico
df = sns.load_dataset('tips')
plt.figure(figsize=(10,6))
sns.scatterplot(x="total_bill",y="tip",hue="day",palette="coolwarm",data=df)
plt.title("Propina vs Total de la Cuenta")
plt.show()