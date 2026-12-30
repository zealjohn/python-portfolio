import requests
import pandas as pd
import streamlit as st

API_URL = "https://api.open-meteo.com/v1/forecast"

LOCATIONS = {
    "馬公": {"latitude": 23.57, "longitude": 119.58},
    "臺北": {"latitude": 25.03, "longitude": 121.57},
    "高雄": {"latitude": 22.63, "longitude": 120.30},
}

WEATHER_LABELS = {
    0: "晴朗",
    1: "大致晴朗",
    2: "局部多雲",
    3: "陰天",
    45: "有霧",
    48: "霧凇",
    51: "毛毛雨",
    53: "中等毛毛雨",
    55: "強毛毛雨",
    56: "凍毛毛雨",
    57: "強凍毛毛雨",
    61: "小雨",
    63: "中雨",
    65: "大雨",
    66: "凍雨",
    67: "強凍雨",
    71: "小雪",
    73: "中雪",
    75: "大雪",
    77: "雪粒",
    80: "陣雨",
    81: "中等陣雨",
    82: "強陣雨",
    85: "陣雪",
    86: "強陣雪",
    95: "雷雨",
    96: "雷雨伴隨小冰雹",
    99: "雷雨伴隨大冰雹",
}


def describe_weather(code):
    return WEATHER_LABELS.get(int(code), f"天氣代碼 {code}")


@st.cache_data(ttl=600)
def fetch_weather(city):
    location = LOCATIONS[city]
    params = {
        "latitude": location["latitude"],
        "longitude": location["longitude"],
        "current": (
            "temperature_2m,relative_humidity_2m,apparent_temperature,"
            "precipitation,weather_code,wind_speed_10m"
        ),
        "daily": (
            "weather_code,temperature_2m_max,temperature_2m_min,"
            "precipitation_sum,precipitation_probability_max"
        ),
        "forecast_days": 3,
        "timezone": "Asia/Taipei",
        "temperature_unit": "celsius",
        "wind_speed_unit": "kmh",
        "precipitation_unit": "mm",
    }
    response = requests.get(API_URL, params=params, timeout=10)
    response.raise_for_status()
    data = response.json()
    if "current" not in data or "daily" not in data:
        raise ValueError("API 回傳資料缺少 current 或 daily 欄位")
    return data


def build_forecast_table(daily_data):
    forecast = pd.DataFrame({
        "日期": daily_data["time"],
        "天氣代碼": daily_data["weather_code"],
        "最高溫度（°C）": daily_data["temperature_2m_max"],
        "最低溫度（°C）": daily_data["temperature_2m_min"],
        "降雨機率（%）": daily_data["precipitation_probability_max"],
        "降水量（mm）": daily_data["precipitation_sum"],
    })
    forecast["天氣狀況"] = forecast["天氣代碼"].apply(describe_weather)
    return forecast[
        [
            "日期",
            "天氣狀況",
            "最高溫度（°C）",
            "最低溫度（°C）",
            "降雨機率（%）",
            "降水量（mm）",
        ]
    ]


def show_weather_page():
    st.title("校園情境資訊｜即時天氣")
    st.caption("外部 API 資料展示；本頁與學生成績分析分開，不用天氣推論學習表現。")

    city = st.selectbox(
        "選擇查詢地點",
        list(LOCATIONS.keys()),
        index=0,
        key="weather_city",
    )

    refresh_col, note_col = st.columns([1, 3])
    with refresh_col:
        if st.button("重新取得資料", key="refresh_weather"):
            fetch_weather.clear()
    with note_col:
        st.caption("資料快取 10 分鐘；需要更新時可按左側按鈕。")

    try:
        data = fetch_weather(city)
        current = data["current"]

        st.subheader(f"{city}目前天氣")
        st.caption(f"資料時間：{current['time']}（{data.get('timezone', 'Asia/Taipei')}）")
        st.caption(describe_weather(current["weather_code"]))

        col1, col2, col3, col4 = st.columns(4)
        col1.metric("目前氣溫", f"{current['temperature_2m']} °C")
        col2.metric("體感溫度", f"{current['apparent_temperature']} °C")
        col3.metric("相對濕度", f"{current['relative_humidity_2m']} %")
        col4.metric("風速", f"{current['wind_speed_10m']} km/h")

        st.subheader("未來三日預報")
        forecast = build_forecast_table(data["daily"])
        st.dataframe(forecast, use_container_width=True, hide_index=True)

        chart_data = forecast.set_index("日期")[
            ["最高溫度（°C）", "最低溫度（°C）"]
        ]
        st.subheader("未來三日溫度變化")
        st.line_chart(chart_data)

        st.info("資料來源：Open-Meteo。預報資訊可能更新，請以官方氣象資訊為準。")

    except requests.exceptions.Timeout:
        st.error("連線逾時，請稍後再試。")
    except requests.exceptions.HTTPError as error:
        st.error(f"API 回應錯誤：{error}")
    except requests.exceptions.RequestException as error:
        st.error(f"無法連線至天氣服務：{error}")
    except (KeyError, TypeError, ValueError) as error:
        st.error(f"資料格式處理失敗：{error}")
