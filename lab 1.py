import numpy as np
import matplotlib.pyplot as plt

#функція для розрахунку математичного сподівання
def expectation(val, prob): 
    return np.sum(np.multiply(val, prob))

#функція для розрахунку дисперсії
def variance(val, prob, expectation):
    return np.sum(np.multiply((val - expectation)**2, prob))

#набір даних val та відповідних імовірностей
val = np.array([3, 4, 5, 6, 7, 8, 9])
prob = np.array([0.05, 0.10, 0.15, 0.30, 0.20, 0.15, 0.05])

print('Набір значень: ', val)
print('Набір ймовірностей: ', prob)

ex = expectation(val, prob)
var = variance(val, prob, ex)
std = np.sqrt(var)

print(f'\nМатематичне сподівання: {ex}')
print(f'Дисперсія: {var}')
print(f'Стандартне відхилення: {std}')

#побудова графіку
plt.bar(val, prob, color='blue', edgecolor='black')
plt.xlabel('Значення дискретної випадкової величини (var)')
plt.ylabel('Ймовірність prob(val)')
plt.title('Стовпчаста діаграма розподілу дискретної випадкової величини')
plt.grid(True, axis='y')
plt.show()

#новий масив для розрахунку (4 завдання)
s = np.array([5, 6, 7, 6, 8, 7, 5, 6, 7])

#функції, що обчислюють середнє, дисперсію та стандартне відхилення для набору вибіркових значень
smean = np.mean(s)
svar = np.var(s)        
sstd = np.std(s)

print("\nДля вибіркових даних:")
print(f"Середнє: {smean}")
print(f"Дисперсія: {svar}")
print(f"Стандартне відхилення: {sstd}")

