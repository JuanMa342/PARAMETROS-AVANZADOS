import seaborn as sns
import matplotlib.pyplot as plt

# Cambiar el estilo global
sns.set_style("whitegrid")

print('''
Puedo Personalizar la ubicación y el formato de la leyenda.
''')

# Crear un gráfico
df = sns.load_dataset('tips')
plt.figure(figsize=(10,6))
sns.scatterplot(x="total_bill",y="tip",hue="day",style="day",data=df)
plt.title("Propina vs Total de la Cuenta")
plt.legend(title="Día",loc="upper right",fontsize="small")
plt.show()