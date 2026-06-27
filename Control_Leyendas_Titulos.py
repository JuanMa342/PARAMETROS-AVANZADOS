import seaborn as sns
import matplotlib.pyplot as plt

# Cambiar el estilo global
sns.set_style("whitegrid")

print('''
Puedo Añadir Títulos y Subtitulos a tus gráficos para proporcionar contexto adicional.
''')

# Crear un gráfico
df = sns.load_dataset('tips')
plt.figure(figsize=(10,6))
sns.scatterplot(x="total_bill",y="tip",hue="day",data=df)
plt.title("Propina vs Total de la Cuenta",fontsize=16)
plt.suptitle("Análisis de Propinas por Día",fontsize=12)
plt.show()