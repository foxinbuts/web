import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import norm

filename = 'ping_times.txt'
try:
	with open(filename, 'r') as f:
		data = [float(line.strip()) for line in f if line.strip()]
except FileNotFoundError:
	print(f"Файл {filename} не найден. Сначала соберите данные")
	exit()

data = np.array(data)

mu  = np.mean(data)
sigma = np.std(data, ddof=1)

print(f"Количество пакетов: {len(data)}")
print(f"Среднее (mu): {mu:.3f} мс")
print(f"Стандартное отклонение (sigma) {sigma:.3f} мс")

plt.figure(figsize=(10, 6))

count, bins, ignored = plt.hist(data, bins=40, density=True, alpha=0.6, color='g', edgecolor='black', label='Экспериментальные данные')

xmin, xmax = plt.xlim()
x = np.linspace(xmin, xmax, 100)
p = norm.pdf(x, mu, sigma)
plt.plot(x, p, 'k', linewidth=2, label=f'Нормальное распределние\n(mu={mu:.2f}, sigma={sigma:.2f})')

plt.title('Гистограмма распредение времени доставки пакетов (ping)')
plt.xlabel('Время доставки (мс)')
plt.ylabel('Плотность вероятности')
plt.legend()
plt.grid(axis='y', alpha=0.5)

plt.savefig('ping_histogram.png', dpi=300, bbox_inches='tight')
print("All done!")