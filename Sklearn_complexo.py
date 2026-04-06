from sklearn.datasets import fetch_california_housing
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestRegressor
from sklearn.pipeline import Pipeline
from sklearn.metrics import r2_score

# 1. Carregar os dados (Casas na Califórnia)
data = fetch_california_housing()
X, y = data.data, data.target

# 2. Dividir em conjuntos de Treino e Teste
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 3. Criar o Pipeline
# Aqui unimos a normalização (StandardScaler) com o modelo (RandomForest)
pipeline = Pipeline([
    ('scaler', StandardScaler()),
    ('rf', RandomForestRegressor(random_state=42))
])

# 4. Definir a grade de parâmetros para testar (GridSearch)
# O prefixo 'rf__' indica que o parâmetro pertence ao passo 'rf' do pipeline
param_grid = {
    'rf__n_estimators': [50, 100],
    'rf__max_depth': [10, 20, None],
    'rf__min_samples_split': [2, 5]
}

# 5. Executar a busca exaustiva com Validação Cruzada (CV)
grid_search = GridSearchCV(pipeline, param_grid, cv=5, n_jobs=-1, verbose=1)
grid_search.fit(X_train, y_train)

# 6. Avaliação final no conjunto de teste
y_pred = grid_search.predict(X_test)
score = r2_score(y_test, y_pred)

print(f"Melhores parâmetros encontrados: {grid_search.best_params_}")
print(f"Acurácia do modelo (R² Score): {score:.4f}")
