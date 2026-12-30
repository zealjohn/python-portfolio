import requests
params = {
"latitude": 23.57,
"longitude": 119.58,
"current": "temperature_2m,weather_code",
"timezone": "Asia/Taipei"
}
response = requests.get(
"https://api.open-meteo.com/v1/forecast",
params=params,
timeout=10
)
response.raise_for_status()
weather = response.json()
print("取得 API 資料成功")
print(f"目前氣溫：{weather['current']['temperature_2m']} °C")

