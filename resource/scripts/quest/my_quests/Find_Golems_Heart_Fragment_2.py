from tlapi import TLApi
import time

def execute_tasks(quest_number, tl_api: TLApi):
    # 传送地区
    if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Abandoned Stonemason Town":
        tl_api.teleport("Abandoned Stonemason Town")
        time.sleep(1)
        return
    
    if quest_number == 1:
        p1 = [
            [-200959.546875, 668418, -33133.6640625],
            [-200993.8125, 669787.125, -33763.0234375],
        ]
        if tl_api.point_distance(*p1[1], n=3) > 200:
            for k, v in enumerate(p1):
                if k == 0 and tl_api.point_distance(*v) > 200:
                    tl_api.path_move_position(*v)
                if k == 1 and tl_api.point_distance(*v) > 200:
                    tl_api.move_position(*v)
            return

        tl_api.active_npc("Old Stone Chest", z=200)
        time.sleep(1)
        tl_api.clear_animation("f")
        time.sleep(1)

    if quest_number == 2:
        # 上一个任务完成点附近
        if tl_api.point_distance(-200993.8125, 669787.125, -33763.0234375) < 1000:
            tl_api.move_position(-200621.15625, 669981.5625, -33764.0703125)
            time.sleep(1)
            tl_api.teleport("Abandoned Stonemason Town")
            return
        
        p2 = [
            [-207237.375, 629689.875, -32411.728515625], #0 第一个使用钩锁点
            [-208636.015625, 630153.375, -31494.171875], #1
            [-209777.078125, 630330.9375, -31168.228515625], #2 第二个使用钩锁点
            [-210002.96875, 631841.375, -29937.982421875], #3
            [-209797.28125, 633452.5, -30000.64453125], #4
            [-210423.15625, 633928.0625, -30000.64453125], #5
        ]
        #超过目标点范围之外移动
        if tl_api.point_distance(*p2[len(p2)-1], n=3) > 6000:
            print('范 围 外 移 动')
            tl_api.path_move_position(*p2[0])

        # 路径点移动
        p_list = tl_api.format_point(p2)
        a = tl_api.get_nearest_point(p_list)
        print(a)
        for k in range(a, len(p2)):
            if k == 0:
                if not tl_api.path_move_position(*p2[k]):
                    return
            else:
                if k == 3:
                    tl_api.af_api.api_FacingCoordinates(*p2[k])
                    time.sleep(1)
                    tl_api.click_keyboard("w",click_type=1)
                    # time.sleep(0.3)
                    tl_api.click_keyboard("space")
                    tl_api.click_keyboard("w",click_type=2)

                if not tl_api.move_position(*p2[k]) and k != 3:
                    return

            if k == 0 or k == 2:
                tl_api.active_npc("Piton")
                time.sleep(2)
                return
        
        tl_api.active_npc("Old Stone Chest", z=200)
        time.sleep(1)
        tl_api.clear_animation("f")
        time.sleep(1)
        
    if quest_number == 3:
        p31 = [[-196032.5, 635556.6875, -35736.203125]] # 飞行点
        p32 = [-165472.6875, 635317.375, -35329.74609375] #目标点
        
        # 上一个任务完成点附近
        if tl_api.point_distance(-210423.15625, 633928.0625, -30000.64453125, n=3) < 1000:
            tl_api.fly_moving(p31)
            return
        
        # 超范围移动
        if tl_api.point_distance(*p32, n=3) > 300:
            tl_api.path_move_position(*p32)
            return
        
        tl_api.active_npc("Old Stone Chest", z=200)
        time.sleep(1)
        tl_api.clear_animation("f")
        time.sleep(1)

    