import requests
from api_cache import get_pokemon  # 請依實際檔名修改

def main():
    raw_input = input(
        "請輸入寶可夢英文名稱或編號，可用逗號分隔（直接 Enter 使用範例）："
    ).strip()
    if raw_input == "":
        names = ["pikachu", "bulbasaur", "charmander"]
    else:
        names = [name.strip() for name in raw_input.split(",") if name.strip()]

    if len(names) > 5:
        print("本次最多查詢 5 隻，僅處理前 5 隻。")
        names = names[:5]

    results = []
    for name in names:
        try:
            data = get_pokemon(name)
            types = [item["type"]["name"] for item in data.get("types", [])]
            stats = {
                item["stat"]["name"]: item["base_stat"]
                for item in data.get("stats", [])
            }
            result = {
                "id": data["id"],
                "name": data["name"],
                "types": types,
                "height_m": data["height"] / 10,
                "weight_kg": data["weight"] / 10,
                "attack": stats.get("attack", 0),
                "defense": stats.get("defense", 0),
                "speed": stats.get("speed", 0),
                "sprite": data.get("sprites", {}).get("front_default"),
            }
            results.append(result)

        except requests.exceptions.Timeout:
            print(f"{name}：連線逾時。")
        except requests.exceptions.RequestException as error:
            print(f"{name}：網路請求失敗：{error}")
        except ValueError as error:
            print(f"{name}：{error}")
        except (KeyError, TypeError):
            print(f"{name}：資料結構與預期不同。")

    if len(results) == 0:
        print("沒有取得任何寶可夢資料。")
        return

    print("\n" + "=" * 85)
    print("POKEMON EXPLORER")
    print("=" * 85)
    print(
        f"{'編號':<8}{'名稱':<18}{'屬性':<20}"
        f"{'身高(m)':<12}{'體重(kg)':<12}{'攻擊':<8}{'速度':<8}"
    )
    print("-" * 85)

    for item in results:
        print(
            f"{item['id']:<8}{item['name']:<18}{', '.join(item['types']):<20}"
            f"{item['height_m']:<12.1f}{item['weight_kg']:<12.1f}"
            f"{item['attack']:<8}{item['speed']:<8}"
        )

    print("\n===== 能力比較 =====")
    strongest = max(results, key=lambda item: item["attack"])
    fastest = max(results, key=lambda item: item["speed"])
    print(f"攻擊力最高：{strongest['name']} ({strongest['attack']})")
    print(f"速度最高：{fastest['name']} ({fastest['speed']})")

    print("\n===== 圖片資源 =====")
    for item in results:
        print(item["name"], "：", item["sprite"] or "沒有預設圖片")

    print("\n資料取得完成。")

if __name__ == "__main__":
    main()
