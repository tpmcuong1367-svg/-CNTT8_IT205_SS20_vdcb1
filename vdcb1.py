data = [
    ("Faker", "10", "2", "8"),
    ("ShowMaker", "15", "0", "10"),
    ("Chovy", "12", "ba", "5")
]

def calculate_kda(kills, deaths, assists):
    return (kills + assists) / deaths

def process_tournament_stats(player_stats_list):
    print("--- BẢNG XẾP HẠNG KDA ---")
    for player in player_stats_list:
        name, kills_str, deaths_str, assists_str = player
        try:
            kills = int(kills_str)
            deaths = int(deaths_str)
            assists = int(assists_str)
            kda = calculate_kda(kills, deaths, assists)
            print(f"Tuyển thủ {name} có chỉ số KDA là: {kda:.2f}")
        except ZeroDivisionError:
            print(f"{name}: KDA Hoàn hảo (Perfect Game)!")
        except ValueError:
            print(f"{name}: Lỗi dữ liệu không hợp lệ!")

process_tournament_stats(data)