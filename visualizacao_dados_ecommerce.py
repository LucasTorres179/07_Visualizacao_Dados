import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sns.set(style='whitegrid')

df = pd.read_csv('ecommerce_preparados.csv')

print("Amostra dos dados:")
print(df.head())

print("\nInformações do dataset:")
print(df.info())


# Histograma - distribuição de preços
plt.figure(figsize=(10,6))
plt.hist(df['Preço'].dropna(), bins=30, color='green', alpha=0.7)

plt.title('Distribuição de Preços dos Produtos')
plt.xlabel('Preço')
plt.ylabel('Frequência')

plt.grid(True)
plt.show()


# Dispersão - relação entre preço e quantidade vendida
plt.figure(figsize=(10,6))
plt.scatter(df['Preço'], df['Qtd_Vendidos_Cod'], alpha=0.6)

plt.title('Relação entre Preço e Quantidade Vendida')
plt.xlabel('Preço')
plt.ylabel('Quantidade Vendida')

plt.show()


# Regressão - tendência entre preço e vendas
plt.figure(figsize=(10,6))
sns.regplot(
    x=df['Preço'],
    y=df['Qtd_Vendidos_Cod'],
    scatter_kws={'alpha': 0.5}
)

plt.title('Tendência entre Preço e Vendas')
plt.xlabel('Preço')
plt.ylabel('Quantidade Vendida')

plt.show()


# Heatmap - correlação entre variáveis numéricas
plt.figure(figsize=(8,6))
corr = df[['Preço', 'Desconto', 'Qtd_Vendidos_Cod']].corr()

sns.heatmap(corr, annot=True, cmap='coolwarm')

plt.title('Correlação entre Variáveis Numéricas')
plt.show()


# Gráfico de barras - quantidade por marca
plt.figure(figsize=(10,6))
df['Marca'].value_counts().head(10).plot(kind='bar', color='skyblue')

plt.title('Top 10 Marcas com Mais Produtos')
plt.xlabel('Marca')
plt.ylabel('Quantidade')

plt.xticks(rotation=45)
plt.show()


# Gráfico de pizza - proporção por gênero
plt.figure(figsize=(8,8))
df['Gênero'].value_counts().plot(
    kind='pie',
    autopct='%1.1f%%'
)

plt.title('Distribuição por Gênero')
plt.ylabel('')
plt.show()


# Densidade - distribuição suavizada dos preços
plt.figure(figsize=(10,6))
sns.kdeplot(df['Preço'].dropna(), fill=True)

plt.title('Densidade de Distribuição dos Preços')
plt.xlabel('Preço')
plt.ylabel('Densidade')

plt.show()