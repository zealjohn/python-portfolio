import requests

url = "https://pokeapi.co/api/v2/pokemon/pikachu/"
response = requests.get(url, timeout=15)
response.raise_for_status()
data = response.json()

# 1. 名稱 (字串)
name = data["name"]

# 2. 身高與體重 (PokeAPI 的單位分別是「公寸」與「公兩」，除以 10 才是公尺與公斤)
height_m = data["height"] / 10
weight_kg = data["weight"] / 10

# 3. 屬性 (types 是一個 list，裡面包著 dict，用串列生成式全部取出)
types = [t["type"]["name"] for t in data["types"]]

# 4. 圖片網址 (sprites 裡面有很多種圖，這裡取預設正面圖 & 官方高解析度立繪)
pixel_img = data["sprites"]["front_default"]
official_img = data["sprites"]["other"]["official-artwork"]["front_default"]

print(f"名稱：{name}")
print(f"身高：{height_m} 公尺")
print(f"體重：{weight_kg} 公斤")
print(f"屬性：{', '.join(types)}")
print(f"像素圖：{pixel_img}")
print(f"官方立繪：{official_img}")
