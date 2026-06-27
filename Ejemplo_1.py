import seaborn as sns
import matplotlib.pyplot as plt

print('''
Problema: Cuando se tienen muchos puntos en un gráfico de dispersión, algunos puntos pueden 
superponerse, hciendo que sea dificil distinguir entre ellos.

Solución 1: Uso de Transparencia (Alpha) que ajusta la transparencia de los puntos para que 
los puntos superpuestos sean visibles.

Solución 2: Ajusta el Tamaño de los Puntos ya que reduce el tamaño de los puntos para minimizar la 
superposición.

Solución 3: Probar con otro gráfico.

Solución 4: Separamos en Subplots.
''')

# Cargar el Dataset "tips"
df = sns.load_dataset('tips')

# Gráfico de Dispersión con puntos Superpuestos (Problema)
plt.figure(figsize=(10,6))
sns.scatterplot(x="total_bill",y="tip",data=df,hue="day",style="day")
plt.title("Propina vs Total de la Cuenta")
plt.show()

# Solución 1
plt.figure(figsize=(10,6))
sns.scatterplot(x="total_bill",y="tip",data=df,hue="day",alpha=0.6)
plt.title("Propina vs Total de la Cuenta con Transparencia")
plt.show()

# Solución 2
plt.figure(figsize=(10,6))
sns.scatterplot(x="total_bill",y="tip",data=df,hue="day",style="day",s=30)
plt.title("Propina vs Total de la Cuenta con Puntos Más Pequeños")
plt.show()

# Solución 3
# Se crea un gráfico de dispersión con líneas de regresión para cada día
sns.lmplot(x="total_bill",y="tip",hue="day",data=df)
# Configura el Título del Gráfico
plt.title("Correlación entre Total de la Cuenta y Propina por Día")
# Muestra el gráfico
plt.show()

# Solución 4
# Crea Subplots para cada día
g = sns.lmplot(x="total_bill",y="tip",hue="day",data=df,col="day",col_wrap=2,height=3,aspect=1)
# Configura el título del gráfico
g.fig.suptitle("Correlación entre Total de la Cuenta y Propina por Día",y=1.05)
# Muestra el gráfico
plt.show()