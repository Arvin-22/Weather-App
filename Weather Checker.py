import requests as r

weather_api=('https://api.open-meteo.com/v1/forecast?latitude=52.52&longitude=13.41&hourly=temperature_2m,relative_'
             'humidity_2m,precipitation&models=dwd_icon_seamless&timezone=auto&forecast_days=7')


data=r.get(weather_api).json()
weather_data=dict(zip(data['hourly']['time'],data['hourly']['temperature_2m']))
print(weather_data)

weather_dates={key.replace(f'{str(list(weather_data.keys())[0]).split('-')[0]}-', ''): val for key, val in weather_data.items()}
temp_dic={key.replace(f'T{str(list(weather_dates.keys())[0]).split('T')[1]}', '')
          : val for key, val in weather_dates.items()}
print(temp_dic)