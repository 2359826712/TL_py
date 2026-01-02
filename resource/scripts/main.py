# -*- coding: utf-8 -*-
# main.py
import os  
import sys
import time
import logging
from datetime import datetime
# 获取脚本当前所在目录
current_dir = os.path.dirname(os.path.abspath((__file__)))
sys.path.append(current_dir)
sys.path.append(f"{current_dir}\\quest")
sys.path.append(f"{current_dir}\\tlapi")
sys.path.append(f"{current_dir}\\afapi")


from tlapi.tlapi import TLApi
from quest import game_task
from quest import contract_task
from quest import custom_task
from quest import test_attack
from quest import task
 
# 关闭DEBUG日志的打印
logging.disable(logging.DEBUG)
 
# 关闭WARNING日志的打印
logging.disable(logging.WARNING)

tl_api = TLApi()

tl_api.print_ver("2024_12_07 01A")

    # 自定义任务表
task_list = list(task.task_list)
def game_test():
    time.sleep(2)
    tl_api.profession = "剑盾"
    last_time = time.time()
    task_list = list(task.task_list)
    while True:
        # = = = = = = = 打 印 信 息 = = = = = = = = 
        # tl_api.print_info()
        time.sleep(100)
        continue
        
        game_task.loop(tl_api)
        
        time.sleep(3)

def game_main_loop():
    time.sleep(4)
    last_time = time.time()
    while True:
        try:
            # = = = = = = = = = = = = = = = 没有游戏窗口 = = = = = = = = = = = = = = =
            if tl_api.is_game_window_present() == False:
                print("游戏窗口不存在")
                tl_api.kill_game()
                tl_api.uninit_game_window()
                tl_api.change_game_config()
                if not tl_api.check_game_config():
                    print("游戏配置错误")
                    continue
                #启动游戏
                tl_api.launch_game()
                last_time = time.time()
                continue

            # = = = = = = = = = = = = = = = 有 游 戏 窗 口 = = = = = = = = = = = = = = =
            if not tl_api.check_game_config():
                print("游戏配置错误")
                tl_api.kill_game()
                time.sleep(3)
                continue
            
            # 初始化游戏窗口相关信息，正常情况下不会失败
            if tl_api.init_game_window() == False:
                time.sleep(3)
                continue
            tl_api.uninit_quest()
            # print("开 始 执 行 任 务")

            print("taskinfo: ", tl_api.get_script_config("taskinfo"))

            tl_api.profession = tl_api.get_account_info()[5]
            game_task.loop(tl_api)
            # if tl_api.get_game_config("taskInfo") == "Contract":
            #     print("当 前 执 行 委 托 任 务")
            #     contract_task.loop(tl_api)
            # elif tl_api.get_game_config("taskInfo") == "mytest":
            #     print("当 前 执 行 Test 任 务")
            #     custom_task.loop(tl_api)
            # elif tl_api.get_game_config("taskInfo") == "attack":
            #     print("当 前 执 行 attack 任 务")
            #     test_attack.loop(tl_api)
            # else:
            #     print("当 前 执 行 主 线 任 务")
            #     game_task.loop(tl_api)
                
            time.sleep(0.5)
        except Exception as e:
            print(f"发生错误: {str(e)}")
            time.sleep(5)
        


if __name__ == '__main__':
    # game_test()
    game_main_loop()


