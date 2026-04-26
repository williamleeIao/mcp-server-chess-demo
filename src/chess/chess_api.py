import requests

CHESS_API_BASE = "https://api.chess.com/pub"

headers = {"accept": "application/json",
           "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Python/3.10 requests/2.31.0"}

def get_player_profile(user_name):
    url = f"{CHESS_API_BASE}/player/{user_name}"
    response = requests.get(url,headers= headers)
    response.raise_for_status()
    return response.json()

def get_player_stats(user_name):
    url = f"{CHESS_API_BASE}/player/{user_name}/stats"
    response = requests.get(url,headers= headers)
    response.raise_for_status()
    return response.json()