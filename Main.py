import pandas as pd
from sqlalchemy import create_engine
from WeatherService import WeatherService
import os
from dotenv import load_dotenv
from datetime import datetime

pd.set_option('display.max_columns', None)
pd.set_option('display.width', 1000)

MAIN_CITIES = [
        "Białystok", "Bydgoszcz", "Gdańsk", "Gorzów Wielkopolski", "Katowice", 
        "Kielce", "Kraków", "Lublin", "Łódź", "Olsztyn", "Opole", "Poznań", 
        "Rzeszów", "Szczecin", "Toruń", "Warszawa", "Wrocław", "Zielona Góra"
        ]

def main():
    load_dotenv()
    api_key = os.getenv('OPENWEATHER_API_KEY')
    db_host = os.getenv('DB_HOST')
    weather_service = WeatherService(api_key)
    weather_data = weather_service.get_all_voivodeship_weather(MAIN_CITIES)
    current_time = datetime.now().strftime("godz. %H:%M:%S dnia %d-%m-%Y")

    rows = []

    for d in weather_data:
        row = {
            'miasto': d['name'],
            'temperatura': d['main']['temp'],
            'temperatura_odczuwalna': d['main']['feels_like'],
            'ciśnienie': d['main']['pressure'],
            'prędkość_wiatru': d['wind']['speed'],
            'wilgotność': d['main']['humidity'],
            'opis': d['weather'][0]['description']
        }
        rows.append(row)

    df = pd.DataFrame(rows)
    # df = df.drop(columns=['coord','timezone', 'cod', 'id', 'base'])
    df["temperatura"] = df["temperatura"].astype(int)
    df["temperatura_odczuwalna"] = df["temperatura_odczuwalna"].astype(int)

    df["miasto"] = df["miasto"].str.replace(" Voivodeship", "")
    df["miasto"] = df["miasto"].str.replace("Warsaw", "Warszawa")

    print(df)
    print(f"Ostatnia aktualizacja: {current_time}")
    
    engine = create_engine(db_host)
    df.to_sql('weather', con=engine, if_exists='replace', index=False)

if __name__ == "__main__":
    main()