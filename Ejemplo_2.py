import seaborn as sns
import matplotlib.pyplot as plt

print('''
Problema: En un gráfico de líneas con múltiples series, las líneas pueden superponerse y ser 
difíciles de distinguir.

Solución 1: Uso de diferentes estilos para cambiar el estilo de las líneas para diferenciarlas.

Solución 2: Uso de Colores Distintos ya que se utiliza una paleta de colores diferente para cada serie.

Solución 3: Dividirlo en Subplots.
''')

# Cargar el Dataset "tips"
df = sns.load_dataset('tips')

# Gráfico de Líneas con Información Superpuesta (Problema)
plt.figure(figsize=(12,6))
sns.lineplot(x="total_bill",y="tip",hue="day",data=df)
plt.title("Propina vs Total de la Cuenta por Día.")
plt.show()

# Solución 1
plt.figure(figsize=(12,6))
sns.lineplot(x="total_bill",y="tip",hue="day",style="day",data=df)
plt.title("Propina vs Total de la Cuenta por Día con Estilos de Línea")
plt.show()

# Solución 2
plt.figure(figsize=(12,6))
sns.lineplot(x="total_bill",y="tip",hue="day",palette="Set1",data=df)
plt.title("Propina vs Total de la Cuenta por Día con colores Distintos")
plt.show()

# Solución 3
# Crear Subplots para cada día
g = sns.FacetGrid(df,col="day",hue="day",height=4,aspect=1)
# Dibujar Líneas de Regresión en cada Subplot
g.map(sns.regplot,"total_bill","tip",scatter_kws={"s":50})
# Ajustar el Diseño
g.add_legend()
g.set_titles(row_template='{row_name}',col_template='{col_name}')
plt.show()