import pickle
import numpy as np

print("Запуск инференса (предсказания)")

# Загрузка модели
with open('data/model.pkl', 'rb') as f:
    model = pickle.load(f)

# Генерируем тестовую точку для проверки
test_data = np.array([[0.6, 0.7]])
prediction = model.predict(test_data)

print(f"Входные данные для теста: {test_data}")
print(f"Результат предсказания модели: {prediction[0]}")