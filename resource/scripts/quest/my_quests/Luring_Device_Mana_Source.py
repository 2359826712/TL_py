import time
from tlapi import TLApi

def execute_tasks(n, tl_api:TLApi):
    print(f"主线任务：【Luring Device Mana Source】---{n}")

    def serach_ui(list):
        for key, text in enumerate(list):
            if tl_api.find_text(text):
                print(key)
                return key
        return None

    #  变 身
    def set_morph():
        def open_ui():
            if tl_api.find_text("Morph") and tl_api.find_text("Amitoi"):
                tl_api.find_text("Morph", 1)
                return True
            tl_api.click_keyboard('esc')
            return False

        def change_morph():
            if tl_api.find_text("Special", 1):
                tl_api.find_text("Shapeshift", 1)
                if  tl_api.find_text("Scarab", 1):
                    tl_api.find_text("Add Designated Morph", 1)
                return True
        

        def close_ui():
            last = time.time()
            while time.time() - last < 5:
                if tl_api.find_text("Shapeshift") and tl_api.find_text("Special"):
                    tl_api.click_keyboard('esc')
                    time.sleep(0.2)
                if tl_api.find_text("Morph") and tl_api.find_text("Amitoi"):
                    tl_api.click_keyboard('esc')
                time.sleep(0.5)

        while True:
            if tl_api.is_game_disconnected():
                return
            if not open_ui():
                continue
            if change_morph():
                break
            time.sleep(0.5)
        close_ui()

    # 变身状态
    def is_animal_morphology():
        tl_api.path_move_position(-247381.125, 552427.3125, -47336.28125)
        time.sleep(0.1)
        tl_api.click_keyboard("pageup")
        time.sleep(0.5)
        if tl_api.check_player_effect("Passive_Component_ArmorClassUp_Looks"):
            print('===变身完成===')
            return True
        print('===变身失败===')
        return False

    def attack_A(name):# 搜索目标
        def call_A():
            obj=tl_api.get_sorted_list(name)[0]
            if obj and tl_api.target_distance(obj) <= 2.5:
                return True
        # 移动到目标附近
        obj=tl_api.get_sorted_list(name)[0]
        if tl_api.target_distance(obj) > 2.5 :
            print(f"移动去: {obj.m_utf8name}, 距离: {tl_api.target_distance(obj)}")
            tl_api.path_move_position(obj.m_x, obj.m_y, obj.m_z, call_A)

        tl_api.af_api.api_FacingCoordinates(obj.m_x, obj.m_y, obj.m_z)
        tl_api.af_api.api_SelectObject(obj.m_id)
        tl_api.click_keyboard("e")
        time.sleep(3)


    # 副本判断
    def is_fb():
        if tl_api.find_text("The Sandstorm Overlord") and tl_api.find_text("Luring Device Mana Source"):return True
        else:
            return False


    def open_tp(x,y,z):
        print('===传送石开启===')
        tl_api.path_move_position(x,y,z)
        tl_api.active_npc("Waypoint")
        time.sleep(6)
        tl_api.clear_animation('esc')

    # 领取变身
    def mor():
        if tl_api.find_text("Chapter 1: The Tragedy",1):
            tl_api.mouse_sim_click(603, 578)
            if tl_api.find_text("Claim Reward",1):
                time.sleep(1)
        else:
            print('打开宝典')
            tl_api.click_keyboard('j')
            return False

        # 关闭
        if tl_api.find_text("Codex"):
            tl_api.click_keyboard('esc')
            time.sleep(0.8)
            return True

    # 进入副本
    def into_fb():
        npc = tl_api.get_sorted_list('Harrison')
        if npc:
            tl_api.active_npc('Harrison')
            tl_api.clear_chat(2)
            time.sleep(2)
            tl_api.clear_animation("esc")
        else:
            if tl_api.point_distance(-212955, 551955, -40217) > 200:
                if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Ant Nest Entrance":
                    tl_api.teleport("Ant Nest")
                    time.sleep(2)
                tl_api.path_move_position(-212955, 551955, -40217)
            if tl_api.point_distance(-212955, 551955, -40217) < 200:
                fly_point = [[-214684.515625, 551610.9375, -46316.359375]]
                print('===跳悬崖===')
                tl_api.fly_moving(fly_point)


    if n==1:
        point_list=[
            [-198727,547659,-40408],
            [-212955,551955,-40217],
            [-213418,552338,-46244]
        ]
        plist=tl_api.format_point(point_list)
        a=tl_api.get_nearest_point(plist)

        # 场景判断
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 not in ("Sandworm Lair","Moonlight Desert","Ant Nest Entrance"):
            tl_api.teleport("Sandworm Lair")
            time.sleep(2)
            return

        # 开传送石
        if not tl_api.is_waypoint_open("Ant Nest"):
            open_tp(plist[0].x,plist[0].y,plist[0].z)
            return
        print("Ant Nest传送石已开")

        # 传送
        if tl_api.is_waypoint_open("Ant Nest") and tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 !="Ant Nest Entrance" and not tl_api.get_sorted_list("Harrison"):
            tl_api.teleport("Ant Nest")
            time.sleep(1)
            return

        for i in range(a,len(plist)):
            print(f'前往第{i+1}个坐标')
            tl_api.path_move_position(plist[i].x,plist[i].y,plist[i].z)

            if i==1:
                fly_point=[[-214684.515625,551610.9375,-46316.359375]]
                print('===跳悬崖===')
                tl_api.fly_moving(fly_point)
            if i==2:
                print('===对话Harrison===')
                tl_api.active_npc('Harrison')
                time.sleep(1)
                tl_api.clear_animation("f")
    if n==2:
        # 属性加点
        print('===属性加点===')
        tl_api.add_attribute_points(3)
        # 领取奖励
        if not mor(): return

        ui_text=[
            "Accept Harrison's request",
            "Approach Baby Sandworms",
        ]
        point_list=[
            [-248028.109375, 551193.6875, -47471.19140625],
            [-247278,552560,-47331]
        ]
        plist=tl_api.format_point(point_list)

        # 副本判断
        if not is_fb():
            print('不在副本')
            into_fb()
            return

        if serach_ui(ui_text) == 0:
            if tl_api.point_distance(plist[0].x, plist[0].y, plist[0].z) > 200:
                tl_api.path_move_position(plist[0].x, plist[0].y, plist[0].z)
            print('===对话===')
            tl_api.active_npc('Harrison')
            tl_api.clear_chat(4)

        if serach_ui(ui_text) == 1:
            # 设定变身
            print("===设定变身===")
            set_morph()
            time.sleep(1)

            if tl_api.point_distance(plist[1].x, plist[1].y, plist[1].z) > 200:
                tl_api.path_move_position(plist[1].x, plist[1].y, plist[1].z)
            print('===杀虫===')
            abc=[
                [-247278,552560,-47331],
                [-245949,553898,-47276]
            ]
            xyz=tl_api.format_point(abc)
            index=0

            if not is_animal_morphology():
                return

            tl_api.path_move_position(xyz[index].x,xyz[index].y,xyz[index].z)
            print('===开始检查Baby Sandworm出现===')
            bs=tl_api.get_sorted_list('Baby Sandworm')[0]

            start_time=time.time()
            while not bs:
                # 掉线判断：
                if tl_api.is_game_disconnected():
                    return

                time.sleep(3)

                # 再获取目标
                bs=tl_api.get_sorted_list('Baby Sandworm')[0]

                # 检查是否超时
                current_time = time.time()
                elapsed_time = current_time - start_time
                if elapsed_time > 60:
                    print("循环超时！退出副本")
                    tl_api.teleport("Ant Nest")
                    return

            if bs:
                print('===出现，击杀===')
                attack_A('Baby Sandworm')
                # attack('Baby Sandworm',2)

    if n==3:
        point=[-244179.546875,554150,-47173.3671875]

        # 副本判断
        if not is_fb():
            print('不在副本')
            into_fb()
            return

        tl_api.path_move_position(*point)
        # time.sleep(5)2
        
        list = tl_api.get_sorted_list("Soon-to-Hatch Sandworm Egg")
        if list and list[0].m_id > 0:
            tl_api.active_npc('Soon-to-Hatch Sandworm Egg')
            time.sleep(6)

        ecs=tl_api.get_sorted_list('Enraged Chief Sandworm')
        if ecs and ecs[0].m_id > 0:
            print('===攻击===')
            tl_api.attack_target(ecs[0])
        
    if n==4:
        if not is_fb():
            print('不在副本')
            into_fb()
            return

        print('===对话Harrison===')
        point = [-244389, 554278.9375, -47171.5390625]

        # if tl_api.find_text("Darn, I shouldn't have come here"):
        #     tl_api.clear_chat(2)
        #     return
        
        if tl_api.point_distance(*point, n=3) > 200:
            tl_api.move_position(*point)
            return
        
        tl_api.active_npc('Harrison', active=True, z=200)
        time.sleep(1)
        tl_api.clear_chat(2)






