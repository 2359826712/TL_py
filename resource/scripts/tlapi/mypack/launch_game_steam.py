# launch_game_steam.py

import time
import os

# from tlapi import TLApi

# 查找Steam登录窗口
# 返回Steam登录窗口的hwnd（窗口句柄）
def find_steam_login_window(tl_api):
    title_list = ["登录 Steam", "登入 Steam"]
    for title in title_list:
        login_hwnd = tl_api.find_window('SDL_app', title, find=False)
        if login_hwnd != 0:
            return login_hwnd
    # print("朝朝steam 登录窗口失败")
    return False

# 查找Steam本体窗口
# 返回Steam本体窗口的hwnd（窗口句柄）
def find_steam_platform_window(tl_api):
    return tl_api.find_window('SDL_app', 'Steam', find=False)

# 当Steam平台登录窗口存在时执行该函数
def on_steam_login_window_found(tl_api):
    my_account = tl_api.get_account_info()[0]
    my_password = tl_api.get_account_info()[1]

    print('on_steam_login_window_found 1')
    hwnd = find_steam_login_window(tl_api)
    if not hwnd:
        return False

    #置顶窗口
    print(f"设置窗口 {hwnd}")
    tl_api.set_window_topmost(hwnd)
    time.sleep(1.0)

    #取消记住我
    tl_api.find_png("login\\jizhuwo.bmp", 1)

    # 设置输入法
    tl_api.switch_keyboard_layout("00000409")

    #鼠标置于账号框
    tl_api.set_cursor_pos_on_window(hwnd, 345, 140)
    tl_api.af_api.api_LeftClick()
    time.sleep(0.5)
    tl_api.paste_text(my_account)

    #光标置于密码框
    tl_api.set_cursor_pos_on_window(hwnd, 363, 206)
    tl_api.af_api.api_LeftClick()
    time.sleep(0.5)
    tl_api.paste_text(my_password)

    # 回车登录
    time.sleep(0.5)
    tl_api.click_keyboard("enter")
    print('on_steam_login_window_found 2')

    # 等待一秒
    return True

# 当Steam平台本体窗口存在时执行该函数
def on_steam_platform_window_found(tl_api, hwnd):
    print('on_steam_platform_window_found')
    # os.startfile('steam://rungameid/2429640')
    return 0 #返回0时直接退出外部循环

# 新账号第一次启动游戏确认steam协议
def confirm_steam(tl_api):
    if tl_api.find_png("login\\Steam_Confirm.bmp", 1):
        time.sleep(0.5)
    if tl_api.find_png("login\\the_last.bmp", 1):
        time.sleep(0.5)

# 添加新账号
def add_new_account(tl_api):
    if tl_api.find_png("login\\add_account.bmp", 1):
        return True
    return False

# 账号密码错误
def account_password_error(tl_api):
    if tl_api.find_png("login\\error_account.bmp"):
        print("账号密码错误")
        return True
    return False

def launch_game_steam_loop(tl_api):
    print("launch_game_steam_loop")
    steam_login_hwnd = 0
    steam_platform_hwnd = 0

    # 关闭已存在进程
    if tl_api.find_process_id_by_name('steam.exe') != 0:
        tl_api.exec_cmd("taskkill /f /im steam.exe")
        # tl_api.exec_cmd("taskkill /f /im steam.exe")
    if tl_api.find_process_id_by_name('steamwebhelper.exe') != 0:
        tl_api.exec_cmd("taskkill /f /im steamwebhelper.exe")
        # tl_api.exec_cmd("taskkill /f /im steamwebhelper.exe")
    
    # 删除账号历史记录
    tl_api.delete_steam_account_history()

    state = "启动登录窗口"
    last_time = time.time()
    while True:

        if state == "启动登录窗口":
            steam_path = tl_api.get_script_config("steampath")
            # print("steam_path", steam_path)
            start_path = f"{steam_path} -applaunch 2429640"
            if tl_api.find_process_id_by_name('steam.exe') == 0:
                tl_api.exec_cmd(start_path)
                # os.startfile(steam_path)
                # os.popen(start_path)
                print("启动登录窗口")
                state = "等待登录窗口"
                last_time = time.time()

        if state == "等待登录窗口":
            steam_login_hwnd = find_steam_login_window(tl_api)
            if steam_login_hwnd:
                print(f"发现登录窗口 {steam_login_hwnd}")
                time.sleep(2)
                last_time = time.time()
                if add_new_account(tl_api):
                    time.sleep(1)
                    continue
                state = "输入账号"
            if time.time() - last_time > 120:
                print("等待 登录窗口 超时")
                return
            
        if state == "输入账号":
            #登录窗口存在则开始输入账号密码
            if add_new_account(tl_api):
                time.sleep(1)
                continue
            if steam_login_hwnd != 0:
                print("输入账号密码")
                if not on_steam_login_window_found(tl_api):
                    time.sleep(1)
                    continue
                steam_login_hwnd = 0
                state = "等待steam主窗口"
                last_time = time.time()

        if state == "等待steam主窗口":
            if account_password_error(tl_api):
                tl_api.save_completed_account(3)
                tl_api.delete_completed_account(tl_api.account_path)
                return
            steam_platform_hwnd = find_steam_platform_window(tl_api)
            if steam_platform_hwnd:
                print("发现steam主窗口")
                time.sleep(7)
                state = "启动游戏"
                last_time = time.time()
            if time.time() - last_time > 120:
                print("等待 steam主窗口 超时")
                return

        if state == "启动游戏":
            wait = on_steam_platform_window_found(tl_api, steam_platform_hwnd)
            print("启动游戏")
            state = "等待游戏窗口"
            last_time = time.time()

        if state == "等待游戏窗口":
            game_hwnd = tl_api.find_window_hwnd('UnrealWindow', 'TL')
            if game_hwnd:
                print("发现游戏窗口")
                time.sleep(10)
                return
                # state = "准备游戏窗口"
            confirm_steam(tl_api)
            if time.time() - last_time > 200:
                print("等待 游戏窗口 超时")
                return

        time.sleep(0.5)