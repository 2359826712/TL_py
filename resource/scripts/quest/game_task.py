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
    
    if not tl_api.check_data():
        print("等待游戏数据")
        time.sleep(10)
        return
    
    #清理提示界面
    tl_api.clear_tips_ui()

    # 清理剧情ui
    tl_api.close_animation_ui()

    # 清理剧情
    tl_api.clear_animation("f")

    # 自定义任务表
    task_list = list(task.task_list)

    # # 初始化任务信息
    # if not tl_api.get_all_task_id():
    #     return

    # 记录任务标签
    current_quest = ""
    current_number = 0
    #执行任务逻辑
    my_level = tl_api.get_account_info()[4]
    last_time = time.time()
    refresh_count = 0
    player = tl_api.af_api.api_GetLocalPlayer()
    if not player:
        return
    last_x = player.m_x
    last_y = player.m_y
    last_z = player.m_z
    time_guangjie = time.time()
    jie_time = random.randint(18, 36) * 100
    print(jie_time)
    while True:
        # 异常判断
        if tl_api.time_abnormal():
            time.sleep(0.5)
            continue

        if tl_api.find_window_hwnd('UnrealWindow', 'TL') == 0:
            tl_api.kill_game()
            return
        
        # 调整技能
        # if tl_api.af_api.api_GetLocalPlayer().m_level > 1 and not tl_api.in_dungeon():
        #     tl_api.skill_switch()
        
        # 超时处理
        if time.time() - last_time > 300:
            if tl_api.sleep_time_out(last_x, last_y, last_z):
                tl_api.kill_game()
                return
            last_time = time.time()
            last_x = tl_api.af_api.api_GetLocalPlayer().m_x
            last_y = tl_api.af_api.api_GetLocalPlayer().m_y
            last_z = tl_api.af_api.api_GetLocalPlayer().m_z


        # 判断购买树叶
        if not tl_api.in_dungeon() and tl_api.af_api.api_GetLocalPlayer().m_level > 20:
            tl_api.buy_tree_leaves(count=20)
             
        # 到等级停止
        if int(my_level) < 50:
            if tl_api.af_api.api_GetLocalPlayer().m_level >= int(my_level):
                print(f"已到达指定等级{my_level}")
                tl_api.change_new_character()
                task_list = list(task.task_list)
                return
        # if int(my_level) >= 50:
        #     if tl_api.af_api.api_GetLocalPlayer().m_level >= int(my_level) and tl_api.GetTaskByID("Clay's Trail", 3):
        #         print(f"已到达指定等级{my_level}")
        #         tl_api.change_new_character()
        #         task_list = list(task.task_list)
        #         return

        # 死亡复活
        if tl_api.af_api.api_GetLocalPlayer() and tl_api.af_api.api_GetLocalPlayer().m_hp == 0:
            tl_api.is_player_death()
            time.sleep(2)
            continue
        
        # 技能回血
        tl_api.recover_hp()

        try:
            # # 判断等级任务是否移除列表
            # tl_api.remove_level_task(task_list)

            # # 判断特定任务是否完成
            # my_task, task_id = tl_api.designated_task()

            # # 获取任务名和子任务id
            # if my_task and task_id:
            #     quest_name, quest_number = my_task, task_id
            # else:
            # quest_name, quest_number = tl_api.find_task_by_name(task_list)
            quest_name, quest_number = "Z_Run_Contract_quest", 1
            # # 逛街时间段设置
            # if time.time() - time_guangjie > jie_time and not tl_api.in_dungeon():
            #     print("\n 去 随 机 跑 跑 \n ")
            #     quest_name, quest_number = "Z_Play_Randomly", 1
            #     time_guangjie = time.time()
            #     jie_time = random.randint(18, 36) * 100
            #     print(jie_time)

            # if quest_name == None and quest_number == None:
            #     return

            # # 文本记录任务完成时间
            # if current_quest != quest_name:
            #     current_quest = quest_name
            #     refresh_count = 0
            #     write_text = f"{tl_api.af_api.api_GetLocalPlayer().m_utf8name}...{tl_api.clear_text(quest_name)}"
            #     tl_api.write_account_log(write_text, tl_api.af_api.api_GetLocalPlayer().m_level)
            # if current_number != quest_number:
            #     current_number = quest_number
            #     refresh_count = 0

            # # 判断任务刷新次数
            # refresh_count += 1
            # if refresh_count > 300:
            #     print("游戏画面卡住？ 随机移动")
            #     key_list = ["w", "a", "s", "d"]
            #     my_key = random.choice(key_list)
            #     tl_api.click_keyboard(my_key, 1)
            #     time.sleep(0.1)
            #     tl_api.click_keyboard(my_key, 2)
            #     time.sleep(0.1)
            #     refresh_count = 0


            # 执行任务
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
        time.sleep(0.05)
