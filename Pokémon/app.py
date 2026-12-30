import random
import pandas as pd
import requests
import streamlit as st
from pokemon_api import fetch_pokemon_summary
st.set_page_config(page_title="Pokémon Explorer", page_icon="⚡", layout="wide")
st.title("⚡ Pokémon Explorer｜網頁版寶可夢圖鑑")
st.caption("資料來源：PokéAPI（自動使用本機 cache/ 快取）")
raw_input = st.text_input(
    "輸入寶可夢英文名稱或編號（逗號分隔，最多 5 隻）",
    value="pikachu, bulbasaur, charmander",
)
col_a, col_b = st.columns(2)
search_btn = col_a.button("🔍 開始探索", use_container_width=True)
gacha_btn = col_b.button("🎲 隨機抽 3 隻寶可夢", use_container_width=True)
names = []
if gacha_btn:
    names = [str(n) for n in random.sample(range(1, 152), 3)]
    st.info(f"🎲 盲盒抽中圖鑑編號：{', '.join(names)}")
elif search_btn:
    names = [n.strip() for n in raw_input.split(",") if n.strip()][:5]
if not names:
    st.info("請輸入名稱後按「開始探索」，或試試「隨機抽 3 隻」！")
    st.stop()
results = []
for name in names:
    try:
        results.append(fetch_pokemon_summary(name))
    except requests.exceptions.Timeout:
        st.error(f"{name}：連線逾時。")
    except requests.exceptions.RequestException as error:
        st.error(f"{name}：網路請求失敗（{error}）")
    except (ValueError, KeyError, TypeError) as error:
        st.warning(f"{name}：{error}")
if not results:
    st.warning("沒有取得任何有效的寶可夢資料。")
    st.stop()
st.success(f"成功取得 {len(results)} 隻寶可夢資料！")
st.subheader("一、寶可夢圖鑑卡片")
cols = st.columns(len(results))
for col, item in zip(cols, results):
    with col:
        if item["sprite"]:
            st.image(item["sprite"], width=120)
        st.markdown(f"**#{item['id']} {item['name'].title()}**")
        st.caption("屬性：" + ", ".join(item["types"]))
        st.metric("攻擊力", item["attack"])
st.subheader("二、能力極值摘要")
strongest = max(results, key=lambda x: x["attack"])
fastest = max(results, key=lambda x: x["speed"])
m1, m2 = st.columns(2)
m1.metric("⚔️ 攻擊力最高", f"{strongest['name'].title()} ({strongest['attack']})")
m2.metric("⚡ 速度最高", f"{fastest['name'].title()} ({fastest['speed']})")
st.subheader("三、能力比較長條圖與明細表")
df = pd.DataFrame(results)
df["types"] = df["types"].apply(lambda t: ", ".join(t))
chart_df = df.set_index("name")[["attack", "defense", "speed"]]
st.bar_chart(chart_df, stack=False)
display_df = df[
    ["id", "name", "types", "height_m", "weight_kg", "attack", "defense", "speed"]
].rename(columns={
    "id": "編號",
    "name": "名稱",
    "types": "屬性",
    "height_m": "身高(m)",
    "weight_kg": "體重(kg)",
    "attack": "攻擊",
    "defense": "防禦",
    "speed": "速度",
})
st.dataframe(display_df, use_container_width=True, hide_index=True)
