from sklearn.linear_model import LinearRegression
import numpy as np

# Dados de exemplo
X = np.array([[1], [2], [3]])
y = np.array([2, 4, 6])

# Instanciar e Treinar
model = LinearRegression()
model.fit(X, y)

# Previsão
print(model.predict([[4]])) # Saída esperada: [8.]
