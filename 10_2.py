import pandas as pd
import matplotlib.pyplot as plt

def plot_dynamics(df):
    """
    Завдання 2.1: Побудова лінійного графіка динаміки
    для двох країн на одній осі.
    """
    print("Будуємо лінійний графік динаміки...")
    
    # Створюємо "полотно" та "осі" для малювання
    # figsize - зручний розмір вікна
    plt.figure(figsize=(12, 7))

    # Малюємо графік для України
    plt.plot(df['Year'], df['Ukraine'], 
             label='Україна',  # Мітка для легенди
             marker='o',       # Маркер у вигляді точки
             linestyle='-',    # Суцільна лінія
             linewidth=2)      # Товщина лінії

    # Малюємо графік для Польщі
    plt.plot(df['Year'], df['Poland'], 
             label='Польща',
             marker='s',       # Маркер у вигляді квадрата
             linestyle='--',   # Пунктирна лінія
             linewidth=2)

    # Налаштування графіка
    plt.title('Динаміка: Діти, які не відвідують початкову школу', fontsize=16)
    
    # Підписи осей (за вимогою)
    plt.xlabel('Рік', fontsize=12)
    plt.ylabel('Кількість дітей', fontsize=12)
    
    # Вмикаємо легенду (використовує 'label' з команд plot)
    plt.legend()
    
    # Додаємо сітку для кращої читабельності
    plt.grid(True)
    
    # Встановлюємо чіткі "мітки" на осі X, щоб роки не зливалися
    plt.xticks(df['Year'], rotation=45) 
    
    # Показуємо графік
    plt.tight_layout() # Автоматично коригує відступи
    plt.show()

def plot_bar_chart_for_country(df, country_name):
    """
    Завдання 2.2: Побудова стовпчастої діаграми
    для однієї обраної країни.
    """
    print(f"Будуємо стовпчасту діаграму для {country_name}...")
    
    plt.figure(figsize=(12, 7))

    # Використовуємо plt.bar для стовпчастої діаграми
    # df['Year'] - категорії на осі X
    # df[country_name] - висота стовпців
    plt.bar(df['Year'], df[country_name], 
            color='skyblue', 
            edgecolor='black') # Колір стовпців та їхніх меж

    # Налаштування діаграми
    plt.title(f'Кількість дітей поза школою: {country_name}', fontsize=16)
    
    # Підписи осей
    plt.xlabel('Рік', fontsize=12)
    plt.ylabel('Кількість дітей', fontsize=12)

    # Повертаємо підписи років, щоб вони не накладалися
    plt.xticks(df['Year'], rotation=45)
    
    # Додаємо сітку по осі Y
    plt.grid(axis='y', linestyle='--', alpha=0.7)

    # Показуємо графік
    plt.tight_layout()
    plt.show()

# --- Головна частина програми ---
def main():
    # Назва нашого файлу
    filename = 'data.csv'

    try:
        # 1. Зчитування даних з .csv файлу
        # 'Year' використовуємо як індекс, але для plot краще його лишити стовпцем
        data = pd.read_csv(filename)
        
        # Переконуємось, що дані про роки є цілими числами
        data['Year'] = data['Year'].astype(int) 
        
        print(f"Успішно завантажено дані з '{filename}':")
        print(data.head()) # Подивимось на перші 5 рядків
        print("-" * 30)

        # 2. Виконуємо завдання 2.1
        plot_dynamics(data)
        
        print("-" * 30)
        
        # 3. Виконуємо завдання 2.2
        # Отримуємо список доступних країн (окрім 'Year')
        available_countries = list(data.columns.drop('Year'))
        print(f"Доступні країни для аналізу: {', '.join(available_countries)}")

        # Запит вводу від користувача
        while True:
            # .strip() - прибирає зайві пробіли
            # .title() - робить першу літеру великою (напр. "ukraine" -> "Ukraine")
            user_choice = input("Введіть назву країни для побудови діаграми: ").strip().title()
            
            # Перевірка, чи введена країна є у нашому списку
            if user_choice in available_countries:
                plot_bar_chart_for_country(data, user_choice)
                break # Вихід з циклу, якщо ввід коректний
            else:
                print(f"Помилка: Країна '{user_choice}' не знайдена. Спробуйте ще раз.")
                
    except FileNotFoundError:
        print(f"ПОМИЛКА: Файл '{filename}' не знайдено!")
        print("Будь ласка, переконайтеся, що файл знаходиться у тій самій папці, що і скрипт.")
    except Exception as e:
        print(f"Виникла неочікувана помилка: {e}")

# Запуск головної функції
if __name__ == "__main__":
    main()
