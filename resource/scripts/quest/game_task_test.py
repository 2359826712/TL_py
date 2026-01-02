# game_task.py
import importlib
import os
import time  
import traceback
from quest import task


def loop(tl_api):
    # 初始化游戏窗口相关信息
    tl_api.set_game_window()
    
    if tl_api.is_game_window_present() == False:
        print("游戏窗口不存在，退出进程")
        return
    
    # # 进入游戏
    # tl_api.join_game()

    # # 设置攻击移动
    # tl_api.change_move_to_target()

    # 自定义任务表
    task_list = list(task.task_list)

    # 记录任务标签
    current_quest = ""

    #执行任务逻辑
    while True:
        
        

        # 切换为经典模式
        # tl_api.change_game_mode("Classic Mode enabled.")

        
        # 游戏掉线, 重新进入游戏
        if tl_api.time_abnormal():
            time.sleep(3)
            continue
        # if tl_api.is_game_disconnected():
        #     tl_api.kill_game()
        #     time.sleep(3)
        #     continue

        # 死亡复活
        if tl_api.af_api.api_GetLocalPlayer() and tl_api.af_api.api_GetLocalPlayer().m_hp == 0:
            tl_api.is_player_death()
            time.sleep(2)
            continue
               
        # 取消界面
        if tl_api.clear_tips_ui():
            continue

        try:
            # 判断等级任务是否移除列表
            tl_api.remove_level_task(task_list)

            # # 判断白天晚上任务是否完成
            # if tl_api.af_api.api_GetLocalPlayer().m_isDaytime:
            #     my_task, task_id = tl_api.day_task()
            # else:
            #     my_task, task_id = tl_api.night_task()
            
            # 判断特定任务是否完成
            my_task, task_id = tl_api.designated_task()

            # 获取任务名和子任务id
            if my_task and task_id:
                quest_name, quest_number = my_task, task_id
            else:
                quest_name, quest_number = tl_api.find_task_by_name(task_list)

            # 文本记录任务完成时间
            if current_quest != quest_name:
                current_quest = quest_name
                write_text = f"{tl_api.af_api.api_GetLocalPlayer().m_utf8name}...{tl_api.clear_text(quest_name)}"
                tl_api.write_text(write_text, tl_api.af_api.api_GetLocalPlayer().m_level)
            
            # 执行任务
            # quest_name, quest_number = "A Night Ten Years Ago", 2
            if quest_name:
                print(f'开始执行任务：{quest_name} - - {quest_number}')
                questname = tl_api.clear_text(quest_name)
                print(questname)
                # tasks_module = importlib.import_module(f"quest.my_quests.{questname}")
                tasks_module = importlib.import_module(f"quest.my_quests.{questname}")
                tasks_module.execute_tasks(quest_number, tl_api)  # 任务模块中有 execute_tasks 方法执行任务
                
        except Exception as e:
            print(f"发生了一个错误: {e}")
            traceback.print_exc()
        time.sleep(0.2)
