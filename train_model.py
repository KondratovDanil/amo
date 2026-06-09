import os
import pickle
import pandas as pd
from sklearn.linear_model import LogisticRegression

# Читаем MAX_ITER из переменной окружения (Задание 3)
max_iter_env = os.environ.get('MAX_ITER', '100')
max_iter = int(max_iter_env)
print(f"Запуск обучения. Считан гиперпараметр MAX_ITER = {max_iter}")

# Загрузка данных
df = pd.read_csv('data/data_train.csv')
X = df[['feat1', 'feat2']]
y = df['target']

# Обучение
model = LogisticRegression(max_iter=max_iter)
model.fit(X, y)

# Сохранение модели
with open('data/model.pkl', 'wb') as f:
    pickle.dump(model, f)
print("Модель успешно обучена и сохранена в data/model.pkl")