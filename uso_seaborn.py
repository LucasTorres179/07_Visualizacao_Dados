import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

df = pd.read_csv('C:/Users/geova/Documents/EBAC/Visualização de Dados/clientes-v3-preparado.csv')
print(df.head().to_string())

# Gráfico de Dispersão
sns.jointplot(x='idade', y='salario', data=df,  kind='scatter') # ['scatter', 'hist', 'hex', 'kde', 'reg', 'resid']
plt.show()

# Gráfico de Densidade
plt.figure(figsize=(10,6))
sns.kdeplot(df['salario'], fill=True, color='#836FFF')
plt.title('Densidade de Salários')
plt.xlabel('Sálario')
plt.ylabel('Densidade')
plt.show()

# Gráfico de Pairplot - Dispersão e Histograma
sns.pairplot(df[['idade', 'salario', 'anos_experiencia', 'nivel_educacao']])

# Gráfico de Regressão
sns.regplot(x='idade', y='salario', data=df, color='#836FFF', scatter_kws={'alpha': 0.5, 'color': '#008B8B'})
plt.title('Regressão de Salário por Idade')
plt.xlabel('Idade')
plt.ylabel('Salário')
plt.show()

# Gráfico countplot com hue
sns.countplot(x='estado_civil', hue='nivel_educacao', data=df, palette='pastel')
plt.xlabel('Estado Civil')
plt.ylabel('Quantidade Clientes')
plt.legend(title='Nível de Educação')
plt.tight_layout()
plt.show()