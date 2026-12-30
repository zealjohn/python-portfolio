import requests
import streamlit as st
import random

st.title("⚡ 寶可夢圖鑑角色卡")

# 1. 固定查詢 3 隻寶可夢
names = ["pikachu", "bulbasaur", "charmander"]
results = []

if st.button("🎲 隨機抽 3 隻寶可夢"):
    random_ids = random.sample(range(1, 152), 3)
    names = [str(num) for num in random_ids]

for name in names:
    url = f"https://pokeapi.co/api/v2/pokemon/{name}/"
    res = requests.get(url, timeout=15)
    if res.status_code == 200:
        data = res.json()
        attack = 0
        for s in data["stats"]:
            if s["stat"]["name"] == "attack":
                attack = s["base_stat"]
        results.append({
            "id": data["id"],
            "name": data["name"],
            "sprite": data["sprites"]["front_default"],
            "types": [t["type"]["name"] for t in data["types"]],
            "attack": attack,
        })
# 2. 用 st.columns() 建立並排欄位，依序顯示每張角色卡
if results:
    cols = st.columns(len(results))
    for col, item in zip(cols, results):
        with col:
            if item["sprite"]:
                st.image(item["sprite"], width=120)
            else:
                st.caption("沒有預設圖片")
            st.subheader(f"#{item['id']} {item['name'].title()}")
            st.caption("屬性：" + ", ".join(item['types']))
            st.metric("攻擊力", item["attack"])
