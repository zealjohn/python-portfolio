import json
import re
from pathlib import Path
import requests

BASE_URL = "https://pokeapi.co/api/v2/pokemon"
CACHE_DIR = Path("cache")
CACHE_DIR.mkdir(parents=True, exist_ok=True)

def get_pokemon(identifier):
  name = str(identifier).strip().lower()
  if not re.fullmatch(r"[a-z0-9-]+", name):
    raise ValueError("請輸入英文名稱或圖鑑編號。")

  cache_file = CACHE_DIR / f"{name}.json"

  # 先檢查本機快取
  if cache_file.exists():
    try:
      cached_data = json.loads(cache_file.read_text(encoding="utf-8"))
      return cached_data
    except (OSError, json.JSONDecodeError):
      print("快取檔案無法讀取，重新取得資料。")

  # 本機沒有資料，才向 API 發出請求
  url = f"{BASE_URL}/{name}/"
  response = requests.get(url, timeout=15)
  if response.status_code == 404:
    raise ValueError(f"找不到寶可夢：{name}")
  response.raise_for_status()
  data = response.json()

    # 儲存 JSON 快取
  try:
      cache_file.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
  except OSError:
      print("無法儲存快取，但資料已成功取得。")
    
  return data

def fetch_pokemon_summary(identifier):
    data = get_pokemon(identifier)
    types = [item["type"]["name"] for item in data.get("types", [])]
    stats = { item["stat"]["name"]: item["base_stat"] for item in data.get("stats", []) }
    return {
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
