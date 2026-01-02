# game_task.py
import importlib
import os
import time  
import traceback
from quest import task
import random


def loop(tl_api):

    if tl_api.is_game_window_present() == False:
        print("游戏窗口不存在，退出进程")
        return
        
    # 设置游戏窗口
    tl_api.set_game_window()

    # 进入游戏
    tl_api.join_game()
    
    # 检查游戏配置
    if not tl_api.check_game_config():
        tl_api.kill_game()
        tl_api.uninit_game_window()
        return

    #清理提示界面
    tl_api.clear_tips_ui()

    # 清理剧情ui
    tl_api.close_animation_ui()

    # 清理剧情
    tl_api.clear_animation("f")      

    last_time = time.time()
    last_x = tl_api.af_api.api_GetLocalPlayer().m_x
    last_y = tl_api.af_api.api_GetLocalPlayer().m_y
    last_z = tl_api.af_api.api_GetLocalPlayer().m_z
    time_guangjie = time.time()
    jie_time = random.randint(18, 36) * 100
    while True:
        # 超时处理
        if time.time() - last_time > 300:
            if tl_api.sleep_time_out(last_x, last_y, last_z):
                tl_api.kill_game()
                return
            last_time = time.time()
            last_x = tl_api.af_api.api_GetLocalPlayer().m_x
            last_y = tl_api.af_api.api_GetLocalPlayer().m_y
            last_z = tl_api.af_api.api_GetLocalPlayer().m_z

        
        

        # 游戏掉线, 重新进入游戏
        if tl_api.is_game_disconnected():
            tl_api.kill_game()
            time.sleep(3)
            return
        
        # 无委托券换号
        if not tl_api.af_api.api_GetLocalPlayer().m_ContractPoint and not tl_api.af_api.api_GetTasks(1):
            print("委托卷已用完，等待明天刷新")
            tl_api.change_new_character()
            return

        # 死亡复活
        if tl_api.af_api.api_GetLocalPlayer() and tl_api.af_api.api_GetLocalPlayer().m_hp == 0:
            tl_api.is_player_death()
            time.sleep(2)
            continue
               
        # 取消界面
        if tl_api.clear_tips_ui():
            continue

        # 判断购买树叶
        if not tl_api.in_dungeon() and tl_api.af_api.api_GetLocalPlayer().m_level > 20:
            tl_api.buy_tree_leaves(count=20)

        try:
            # 执行任务
            quest_name, quest_number = "Run_Contract_quest", 1

            # 逛街时间段设置
            if time.time() - time_guangjie > jie_time and not tl_api.in_dungeon():
                print("\n 去 随 机 跑 跑 \n ")
                quest_name, quest_number = "Z_Play_Randomly", 1
                time_guangjie = time.time()
                jie_time = random.randint(18, 36) * 100
                print(jie_time)

            if quest_name:
                questname = tl_api.clear_text(quest_name)
                # print(questname)
                print(f'开始执行任务：{questname} - - {quest_number}')
                tasks_module = importlib.import_module(f"quest.my_quests.{questname}")
                tasks_module.execute_tasks(quest_number, tl_api)  # 任务模块中有 execute_tasks 方法执行任务
                
        except Exception as e:
            print(f"发生了一个错误: {e}")
            traceback.print_exc()
            return
        time.sleep(0.2)
