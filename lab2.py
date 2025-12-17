import numpy as np
from scipy.stats import t, chi2
import matplotlib.pyplot as plt
from scipy.stats import ttest_ind as test #імпортую для t-статистики та p-value

#функція, що обчислює середнє значення, медіану, дисперсію
def sample_statistics(data):
    mean = np.mean(data)
    median = np.median(data)
    variance = np.var(data, ddof=1)
    return mean, median, variance

#функція, що обчислює довірчий інтервал для середнього
def confidence_interval_mean(data, confidence=0.95):
    n = len(data)
    mean, _, variance = sample_statistics(data)
    t_value = t.ppf((1 + confidence) / 2, n - 1)
    margin_of_error = t_value * (np.sqrt(variance) / np.sqrt(n))
    return mean - margin_of_error, mean + margin_of_error

#функція, що обчислює довірчий інтервал для дисперсії
def confidence_interval_variance(data, confidence=0.95):
    n = len(data)
    _, _,variance = sample_statistics(data)
    chi2_lower = chi2.ppf((1 - confidence) / 2, n - 1)
    chi2_upper = chi2.ppf((1 + confidence) / 2, n - 1)
    lower_bound = (n - 1) * variance / chi2_upper
    upper_bound = (n - 1) * variance / chi2_lower
    return lower_bound, upper_bound

#набір даних
data = np.array([17, 21, 13, 15, 22, 21, 17, 13, 15, 20, 18, 13, 15, 16, 21, 13])

mean, median, variance = sample_statistics(data)

print("\nНабір даних:", data)
print("Середнє:", mean)
print("Медіана:", median)
print("Дисперсія:", variance)
print("Довірчий інтервал для середнього:", confidence_interval_mean(data))
print("Довірчий інтервал для дисперсії:", confidence_interval_variance(data))

#функція для побудови гістограми
def plot_histogram(data, bins=10):
    plt.hist(data, bins=bins, color='blue', edgecolor='skyblue')
    plt.xlabel('Значення')
    plt.ylabel('Частота')
    plt.title('Гістограма вибірки')
    plt.show()

plot_histogram(data)
 
#2 ЗАВДАННЯ

#набір даних
print('\n')
A = np.array([85, 92, 78, 81, 89, 85, 91, 77, 84, 88])
B = np.array([79, 82, 85, 88, 75, 83, 90, 80, 87, 84])
print(f'Оцінки групи А: ', A, '\nОцінки групи В: ', B)

#функція, яка прораховує середнє значення, медіану, дисперсію, стандартне відхилення
def solutions(n, name):
    mean = np.mean(n)
    median = np.median(n)
    var = np.var(n, ddof=1)
    std = np.sqrt(var)

    print('\n')
    print(f'Середнє значення балів студентів групи {name}: ', mean)
    print(f'Медіана балів студентів групи {name}: ', median)
    print(f'Дисперсія балів студентів групи {name}: ', var)
    print(f'Стандартне відхилення балів студентів групи {name}: ', std)

solutions(A, 'A')
solutions(B, 'B')

#гістограма для групи А
plt.hist(A, bins=5, alpha=0.6, color='blue', label='Група A', edgecolor='black')
plt.xlabel('Бали')
plt.ylabel('Частота')
plt.title('Гістограма розподілу балів групи A')
plt.legend()
plt.show()

#гістограма для групи В
plt.hist(B, bins=5, alpha=0.6, color='orange', label='Група B', edgecolor='black')
plt.xlabel('Бали')
plt.ylabel('Частота')
plt.title('Гістограма розподілу балів групи B')
plt.legend()
plt.show()

#функції обчислення t-статистики та p-value
print('\n')
t_stat, p_value = test(A, B)
print(f"T-статистика: {t_stat:.2f}, p-значення: {p_value:.3f}")

#функція для обчислення значущості відмінності між середніми балами
if p_value < 0.05:
    print("Є статистично значущі відмінності між середніми балами груп A та B")
else:
    print("Статистично значущих відмінностей між середніми балами немає")

