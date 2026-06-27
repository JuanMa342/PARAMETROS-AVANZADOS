import seaborn as sns
import matplotlib.pyplot as plt

# Cambiar el estilo global
sns.set_style("whitegrid")

print('''
Puedes ajustar las etiquetas de los ejes para mejorar la legibilidad.
''')

# Crear un gráfico
df = sns.load_dataset('tips')
plt.figure(figsize=(10,6))
sns.scatterplot(x="total_bill",y="tip",data=df)
plt.title("Propina vs Total de la Cuenta")
plt.xlabel("Total de la Cuenta ($)",fontsize=12)
plt.ylabel("Propina ($)",fontsize=12)
plt.show()