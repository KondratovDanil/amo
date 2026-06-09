import os
import pandas as pd
import numpy as np

# Создаем папку для данных, если её нет
os.makedirs('data', exist_ok=True)

# Генерируем случайные признаки и таргет
X = np.random.rand(100, 2)
y = (X[:, 0] + X[:, 1] > 1).astype(int)

df = pd.DataFrame(X, columns=['feat1', 'feat2'])
df['target'] = y

df.to_csv('data/data_train.csv', index=False)
print("База данных успешно создана и сохранена в data/data_train.csv")