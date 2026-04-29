import pandas as pd
from sqlalchemy import create_engine

print("Підключення до баз даних...")
pg_engine = create_engine('postgresql+psycopg2://postgres:13032006@localhost/weather_db')

mysql_engine = create_engine('mysql+mysqlconnector://root:13032006@localhost/weather_db')

print("Зчитування даних з PostgreSQL...")
df_weather = pd.read_sql_table('weather_data', pg_engine)
df_precip = pd.read_sql_table('precip_info', pg_engine)

print("Запис даних у MySQL...")
df_weather.to_sql('weather_data', mysql_engine, if_exists='append', index=False)
print("Таблиця weather_data скопійована!")

df_precip.to_sql('precip_info', mysql_engine, if_exists='append', index=False)
print("Таблиця precip_info скопійована!")

print(" Міграція даних успішно завершена!")