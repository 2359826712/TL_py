from tlapi import TLApi
import time

def execute_tasks(quest_number, tl_api: TLApi):
    # 进入剧情地图
    def join_dungeon():
        if tl_api.point_distance(-173852.59375, 659429.625, -32228.986328125) > 33000:
            tl_api.teleport("Abandoned Stonemason Town")
            return
        
        p1 = [
            [-177491.71875, 657648.75, -33967.859375], #0
            [-177633.921875, 656072.4375, -33649.64453125], #1
            [-176023.90625, 656740.5, -33155.2890625], #2
            [-175832.09375, 657499.0625, -33095.02734375], #3 第一个钩锁
            [-175530.46875, 657904.5, -32762.73828125], #4
            [-175607.78125, 659412.625, -32781.39453125], #5 第二个钩锁
            [-176223.46875, 659372, -31242.94921875], #6
            [-173887.546875, 659415.4375, -32229.10546875], #7
        ]

        #超过目标点范围之外移动
        if tl_api.point_distance(*p1[len(p1)-1], n=3) > 4500:
            print('范 围 外 移 动')
            tl_api.path_move_position(*p1[0])
            return
        
        # 路径点移动
        p_list = tl_api.format_point(p1)
        a = tl_api.get_nearest_point(p_list)
        print("a", a)
        for k in range(a, len(p1)):
            if k == 0:
                tl_api.path_move_position(*p1[k])
            elif k == 7 and tl_api.point_distance(*p1[k]) > 300:
                if tl_api.point_distance(*p1[6]) > 3400:
                    tl_api.teleport("Abandoned Stonemason Town")
                    return
                tl_api.click_keyboard("w", 2)
                tl_api.fly_moving([p1[k]])
            elif k in (1, 2, 3, 4, 5, 6):
                if not tl_api.move_position(*p1[k]): return
            
            if k == 3 or k == 5:
                tl_api.active_npc("Piton")
                time.sleep(2)
                return
            
        tl_api.active_npc("Teleport Magic Circle", z=200)
        time.sleep(1)
        tl_api.clear_chat(1)
        time.sleep(1)
        tl_api.clear_animation("f")

   

    # 传送区域
    map = "Abandoned Stonemason Town", "Old Chapel"
    if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 not in map:
        tl_api.teleport("Abandoned Stonemason Town")
        return
    
    # 切换武器
    tl_api.change_weaponindex(0)
    
    if quest_number == 1:
        join_dungeon()

    if quest_number == 2:        
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Old Chapel":
            join_dungeon()
            return
        
        list  = tl_api.get_sorted_list("Arkeum Wizard")
        if list:
            tl_api.attack_target(list[0])
        
        list1  = tl_api.get_sorted_list("Arkeum")
        if list1:
            for k in list1:
                tl_api.attack_target(k)
        
    
    if quest_number == 3:
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Old Chapel":
            join_dungeon()
            return

        p3 = [-187041.015625, 652017.3125, -46070.67578125]
        if tl_api.point_distance(*p3) > 200:
            tl_api.path_move_position(*p3)
        
        tl_api.active_npc("Forgotten Altar")
        time.sleep(1)
        if tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
            tl_api.clear_chat(5)


    if quest_number == 4:
        tl_api.set_game_window()
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Old Chapel":
            join_dungeon()
            return

        if tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
            if tl_api.find_text("Investigate"):
                time.sleep(1)
                if tl_api.find_text("This piece of heart"):
                    tl_api.close_animation_ui()
                    return
                if tl_api.find_text("The Heart Fragments you collected have been arranged."):
                    tl_api.mouse_down_up(873, 609, click_sleep=1)
                    time.sleep(1)
                elif tl_api.find_text("The blue stone and the heart fragment have fused into one."):
                    tl_api.mouse_down_up(879, 390, click_sleep=1)
                    time.sleep(1)
                elif tl_api.find_text("The second fragment has also fused with the blue stone."):
                    tl_api.mouse_down_up(650, 384, click_sleep=1)
                    time.sleep(1)
                else:
                    print("没有找到任务UI")
        else:
            p4 = [-187041.015625, 652017.3125, -46070.67578125]
            if tl_api.point_distance(*p4) > 200:
                tl_api.path_move_position(*p4)
            
            tl_api.active_npc("Forgotten Altar")
            time.sleep(1)
            tl_api.clear_chat(2)
        
    if quest_number == 5:
        def in_story():
            if tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
                return True
        
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Old Chapel":
            join_dungeon()
            return
        
        p5 = [-187010.171875, 656587.3125, -46252.23046875]
        if tl_api.point_distance(*p5) > 200:
            tl_api.path_move_position(*p5, in_story)
            if tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
                tl_api.clear_animation('esc')
                return
        
        list = tl_api.get_sorted_list("Arkeum Golem")
        if not list:
            return
        tl_api.af_api.api_FacingCoordinates(list[0].m_x, list[0].m_y, list[0].m_z)
        time.sleep(0.2)
        tl_api.af_api.api_SelectObject(list[0].m_id)
        tl_api.click_keyboard('w', 1)
        time.sleep(0.2)
        tl_api.click_keyboard('w', 2)
        time.sleep(0.2)
        tl_api.click_keyboard('1')
        time.sleep(1)
        tl_api.click_keyboard('2')
        time.sleep(1)
        tl_api.click_keyboard('3')
        time.sleep(1)




    