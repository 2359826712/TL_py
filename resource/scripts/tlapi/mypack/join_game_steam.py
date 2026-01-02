# from tlapi import TLApi
import time
import random
import os

#地区列表
region_list = [
    "Eastern Americas",
    "Western Americas", 
    "South America", 
    "Europe", 
    "Japan, Oceania"
    ]

#服务器列表
server_list = [
    # Western Americas
    "Clay", "Sanctum", "Crimson", "Lunar", "Talandre", "Veron",
    "Ashur", "Stonegard", "Henry", "Tiago", "Soulfire", 

    # Japan, Oceania
    "Stormbringer", "Leviathan", "Aridus", "Bailey", "Taion", 
    "Salvation", "Malakar", "Chimaerus", "Alexia", "Resolution", 

    # South America
    "Vengeance", "DaVinci", "Legion", "Risieth", "Kamarshea", 
    "Artifact", "Valor", "Grace", "Courage", "Felix", "Berserk", 
    "Glacial", "Abalone", "Morin", "Citadel", 

    # Eastern Americas
    "Karnix", "Amos", "Magna", "Kastleton", "Chernobog", "Laslan", 
    "Xeroth", "Dracoryft", "Grinwell", "Scorpos", "Urstella", 
    "Immortality", "Oath", "Sanctuary", "Whisperion", "Benediction", 
    "Chianghone", "Bercant", "Percy", "Kuaku", "Desire", "Lottie", 
    "Morokai", "Helpie", "Junobote", 
    
    # Europe
    "Talus", "Conquest", "Ember", "Lightbringer", "Bellandir", 
    "Wraith", "Zenith", "Kazar", "Ezekiel", "Porfos", "Windwhisper", 
    "Starfall", "Leonardas", "Benny", "Zarek", "Stallof", "Rumi", 
    "Abundance", "Soiri", "Arkhan", "Vortex", "Justice", "Brent", 
    "Basilisk", "Penance", "Excavator", "Lequirus", "Talem", "Anvy", 
    "Destruction", "Titanreach", "Adriana", "Domoore", "Cornelius", 
    "Torrent", "Karchars", "Elleia", "Vanfeld", "Payton", "Oliver", 
    "Arnette", "Pakilo", "Mallok", "Junath", "Mankipak", "Shaderock", 
]

# 是否是指定地区
def is_region(tl_api, my_region):
    if tl_api.find_png(f"login\\{my_region}_select.bmp"):
        return True
    return False

#选择地区：
def select_region(tl_api, my_region):
    for k in region_list:
        if tl_api.find_png(f"login\\{k}_select.bmp", 1):
            time.sleep(1)
            break
    if not tl_api.find_png(f"login\\{my_region}.bmp", 1):
        print(f"未找到指定地区: {my_region}")
        return
    if tl_api.find_png("login\\Confirm_Change_region.bmp", 1):
        time.sleep(1)
        return 

# 确认选择服务器
def select_server(tl_api, my_server):
    mouse_point = [60, 250]
    tl_api.af_api.api_MoveToEx(*mouse_point, 5, 300)
    for k in range(30):
        if tl_api.find_png(f"login\\{my_server}.bmp", 1):
            time.sleep(0.5)
            tl_api.click_keyboard('enter')
            return True
        tl_api.af_api.api_WheelDown()
        time.sleep(0.1)
    print(f"未找到指定服务器: {my_server}")
    return False

# 选择角色性别
def select_character(tl_api):
    # point = [(480, 400),(780, 400)]
    point = [(600, 400),(1020, 400)]
    index = random.randint(0, 1)
    tl_api.mouse_sim_click(point[index][0], point[index][1])

# 确认游戏配置信息
def confirm_game_set(tl_api):
    # 配置Continue
    png_lsit = [
        ["login\\do_not_use.bmp", 1],
        ["login\\English.bmp", 1],
        ["login\\Low.bmp", 1],
    ]
    if tl_api.find_png("login\\Set_button.bmp"):
        tl_api.most_png_find(png_lsit)
        tl_api.click_keyboard("enter")
        return False
    return True

# 检查封号：
def check_banned(tl_api):
    # 封号提示
    tip_list = {
        "Steam account Verification failed": 4,
    }        
    for text, value in tip_list.items():
        if tl_api.find_text(text):
            tl_api.change_new_character(value)
            return True
    return False

# 检查维护提示
def check_maintain(tl_api):
    if tl_api.find_text("Throne and Liberty is under maintenance."):
        return True
    return False


def join_game_steam_loop(tl_api):
    last_time = time.time()
    my_region = tl_api.get_account_info()[2]
    my_server = tl_api.get_account_info()[3]
    print(" \n Steam 进 入 游 戏 \n")
    a = 0
    while True:
        # 确认游戏配置：
        if not confirm_game_set(tl_api):
            time.sleep(0.5)
            continue

        if check_banned(tl_api):
            return
        
        # 点击进入
        if tl_api.find_png("login\\Enter.bmp"):
            tl_api.set_game_window()
            time.sleep(1)
            tl_api.click_keyboard("enter")
            time.sleep(4)
            if check_maintain(tl_api):
                print("游戏服务器维护中...")
                tl_api.stop_script()
            # if tl_api.find_text("Accept", 1):
            #     time.sleep(4)
            continue

        # 进入角色列表
        if tl_api.find_png("login\\Select_Character.bmp", 1):
            time.sleep(1)
            continue
        
        # 角色列表进入游戏
        if tl_api.find_png("login\\Creat_Character.bmp"):
            if not is_region(tl_api, my_region):
                select_region(tl_api, my_region)
                continue
            tl_api.click_keyboard("enter")
            time.sleep(1)
            continue

        # 选择服务器界面
        if tl_api.find_png("login\\Select.bmp"):
            if not is_region(tl_api, my_region):
                select_region(tl_api, my_region)
                continue
            select_server(tl_api, my_server)
            time.sleep(2)
            continue
       
        # 选择角色界面
        if tl_api.find_png("login\\select_character_type.bmp"):
            select_character(tl_api)
            time.sleep(2)
            continue
        
        # 创建角色界面
        if tl_api.find_png("login\\Creat_Set.bmp"):
            print("Create Character confirm")
            tl_api.click_keyboard("enter")
            time.sleep(3)
            continue
        
        # 选择服务器之后 esc跳过 提示
        if tl_api.find_png("other\\Esc_Skip_A.bmp"):
            tl_api.click_keyboard("esc")
            time.sleep(0.5)
            continue

        # 取消直接进入游戏
        if tl_api.find_png("login\\Cancel.bmp"):
            tl_api.click_keyboard("n")
            time.sleep(1)
            continue

        # 死亡复活
        player = tl_api.af_api.api_GetLocalPlayer()
        if player and player.m_hp == 0:
            tl_api.is_player_death()
            time.sleep(1)
            continue
        
        tier = tl_api.get_tier_level()
        if tier and tier != 3:
            tl_api.setting_game_tier()
            continue

        # 是否已进入游戏界面
        if tl_api.in_game():
            print("已进入游戏")
            return
            
        time.sleep(0.5)
        if time.time() - last_time > 300:
            print("进入游戏超时")
            tl_api.kill_game()
            return False
        a += 1
        # 3秒未找到界面 默认在动画中，按键esc
        if a > 3:
            a = 0
            tl_api.click_keyboard("f")
