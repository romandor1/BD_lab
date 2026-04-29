from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from models import WeatherData, PrecipInfo
from datetime import datetime

#engine = create_engine('postgresql+psycopg2://postgres:13032006@localhost/weather_db')
engine = create_engine('mysql+mysqlconnector://root:13032006@localhost/weather_db')
Session = sessionmaker(bind=engine)
session = Session()

def get_weather_report():
    print("\n" + "="*30)
    print("ПОГОДНИЙ ДОВІДНИК: КАТЕГОРІЯ ОПАДИ")
    print("="*30)
    
    country_input = input("Введіть назву країни (напр. Ukraine): ").strip()
    
    date_input = input("Введіть дату у форматі РРРР-ММ-ДД (напр. 2024-01-20): ").strip()
    
    try:
        search_date = datetime.strptime(date_input, "%Y-%m-%d").date()
    except ValueError:
        print("Помилка: Неправильний формат дати. Використовуйте РРРР-ММ-ДД.")
        return

    results = session.query(WeatherData).join(PrecipInfo)\
        .filter(WeatherData.country == country_input)\
        .filter(WeatherData.last_updated == search_date)\
        .all()

    if not results:
        print(f"За запитом '{country_input}' на дату {date_input} нічого не знайдено.")
    else:
        print(f"\nЗнайдено результатів: {len(results)}")
        for r in results:
            p_info = r.precip_info[0] 
            safe_status = "Так" if p_info.should_go_outside else "Ні"
            
            print("-" * 40)
            print(f"Країна: {r.country} | Дата: {r.last_updated}")
            print(f"Схід сонця: {r.sunrise}")
            print(f"Показники опадів:")
            print(f"   - Кількість опадів: {p_info.precip_mm} мм")
            print(f"   - Вологість: {p_info.humidity}%")
            print(f"   - Видимість: {p_info.visibility} км")
            print(f"   - Хмарність: {p_info.cloud}%")
            print(f"Чи варто виходити: {safe_status}")

if __name__ == "__main__":
    while True:
        get_weather_report()
        user_choice = input("\nБажаєте зробити ще один запит? (Y/N): ").strip().upper()
        if user_choice != 'Y':
            print("Завершення роботи.")
            break