import seaborn as sns
import matplotlib.pyplot as plt

# Cambiar el estilo global
sns.set_style("whitegrid")

# Crear un gráfico
df = sns.load_dataset('tips')
sns.scatterplot(x="total_bill",y="tip",data=df)
plt.title("Propina vs Total de la Cuenta")
plt.show()