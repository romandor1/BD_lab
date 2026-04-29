import pandas as pd
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from models import WeatherData, WindDirection

engine = create_engine('postgresql+psycopg2://postgres:13032006@localhost/weather_db')
Session = sessionmaker(bind=engine)
session = Session()

df = pd.read_csv('GlobalWeatherRepository.csv')

for _, row in df.iterrows():
    weather = WeatherData(
        country=row['country'],
        wind_degree=int(row['wind_degree']),
        wind_kph=float(row['wind_kph']),
        wind_direction=WindDirection[row['wind_direction']],
        last_updated=pd.to_datetime(row['last_updated']).date(),
        sunrise=pd.to_datetime(row['sunrise']).time(),
        precip_mm=float(row['precip_mm']),
        humidity=int(row['humidity']),
        visibility=float(row['visibility_km']), # Використовуємо видимість в кілометрах з датасету
        cloud=int(row['cloud'])
    )
    session.add(weather)

session.commit()
print("Дані успішно завантажено!")