import matplotlib.pyplot as plt
import numpy as np

# 1. Створення даних (x)
# Нам потрібно набагато більше 51 точки (напр., 2000),
# оскільки функція cos(x^2 + 1/x) дуже швидко
# коливається (осцилює) при наближенні x до 0.
# Діапазон тепер від -2 до 2.
x = np.linspace(-2, 2, 2000)

# 2. Обчислення функції (y)
# Y(x) = sin(x) * (1/x) * cos(x^2 + 1/x)
#
# Використовуємо 'with np.errstate', щоб приховати очікуване
# попередження про ділення на нуль (при x=0).
# NumPy коректно обробить це, створивши 'nan' (Not a Number),
# що призведе до візуального розриву графіка в точці 0.
with np.errstate(divide='ignore', invalid='ignore'):
    y = np.sin(x) * (1/x) * np.cos(x**2 + 1/x)

# 3. Побудова графіка
# Створюємо "полотно"
plt.figure(figsize=(10, 6))

# Малюємо графік, використовуючи стиль з вашого прикладу
# (color="red", linewidth=5)
plt.plot(x, y,
         # Додаємо 'r' перед лапками, щоб виправити SyntaxWarning
         label=r'$Y(x) = \sin(x) \cdot (1/x) \cdot \cos(x^2 + 1/x)$',
         color="red",
         linewidth=5,
         linestyle='solid')

# 4. Налаштування (за стилем вашого прикладу)
# Назва графіка
plt.title('Графік функції Y(x)', fontsize=15)

# Позначення вісі абсцис (X)
plt.xlabel('Вісь X', fontsize=12, color='blue')
# Позначення вісі ординат (Y)
plt.ylabel('Вісь Y', fontsize=12, color='blue')

# Вмикаємо легенду
plt.legend(fontsize=12)

# Вмикаємо сітку
plt.grid(True)

# Додатково:
# Оскільки лінія дуже товста (linewidth=5),
# швидкі коливання біля нуля зливаються.
# Обмежимо вісь Y, щоб краще бачити основну форму.
plt.ylim(-2, 2)

# Додамо чіткі лінії осей
plt.axhline(0, color='black', linewidth=0.5)
plt.axvline(0, color='black', linewidth=0.5)

# 5. Показ графіка
plt.show()
