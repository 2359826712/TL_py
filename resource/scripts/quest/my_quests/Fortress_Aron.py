import time

from tlapi import TLApi


def execute_tasks(n, tl_api: TLApi):
    tl_api.click_keyboard("w")

    def end_move():
        list1 = tl_api.get_sorted_list("Practice Dummy")
        if list1 and tl_api.target_distance(list1[0]) <= 2:
            return True
        return False

    if n == 1:
        if tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
            tl_api.clear_animation("f")
            return
        tl_api.path_move_position(-877617.0625, 609333.875, -46410.75)
        time.sleep(1)
        tl_api.active_npc("Lottie")
        
    if n == 2:
        if tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
            tl_api.clear_animation("f")
            return
        
        # 到Lottie 附近停止
        def move_to_lottie():
            Lottie = tl_api.get_sorted_list("Lottie")
            if not Lottie:
                return False
            if tl_api.target_distance(Lottie[0]) < 2:
                return True

        Lottie = tl_api.get_sorted_list("Lottie")
        Door = tl_api.get_sorted_list("Training Ground")
        Chest = tl_api.get_sorted_list("Resistance Weapon Chest")

        Lottie_Door = 9999999
        Lottie_Chest = 9999999
        if Lottie and Door and Chest:
            Lottie_Door = tl_api.get_point_distance(Lottie[0].m_x, Lottie[0].m_y, Lottie[0].m_z, Door[0].m_x, Door[0].m_y, Door[0].m_z, n=3)
            Lottie_Chest = tl_api.get_point_distance(Lottie[0].m_x, Lottie[0].m_y, Lottie[0].m_z, Chest[0].m_x, Chest[0].m_y, Chest[0].m_z)
            print("Lottie_Chest", Lottie_Chest)

        if not Door or (Lottie_Door >= 400 and Lottie_Chest > 1500):
            if Lottie:
                tl_api.path_move_position(Lottie[0].m_x, Lottie[0].m_y, Lottie[0].m_z, move_to_lottie)
            print("查找Lottie失败")
            return
        
        if Lottie_Door < 400 and Lottie_Chest > 1500:
            door_point = [-876281.5625, 601644.6875, -47960.16796875]
            if tl_api.point_distance(*door_point, n=3) > 200:
                tl_api.path_move_position(*door_point)
                return
            print("交 互 门")
            tl_api.active_npc("Training Ground", active=True, z=100)
            return
        
        if Lottie_Chest < 700:
            chest_point = [-877640, 600438, -47960]
            if tl_api.point_distance(*chest_point, n=3) > 200:
                tl_api.path_move_position(*chest_point)
                return
            print("交 互 箱 子")
            tl_api.active_npc("Resistance Weapon Chest", active=True, z=100)
            tl_api.wait_for_active()


    if n == 3:
        # 判断副武器是否穿戴
        item_name2 = tl_api.get_second_weapon_name("white")
        if not tl_api.is_equipment(item_name2):
            tl_api.check_secont_weapon_equipment()
            return
        tl_api.skill_switch()
        mos = tl_api.get_sorted_list("Practice Dummy")
        if mos:
            tl_api.change_game_mode("Action Mode enabled.")
            tl_api.af_api.api_FacingCoordinates(mos[0].m_x, mos[0].m_y, mos[0].m_z)
            tl_api.move_position(mos[0].m_x, mos[0].m_y, mos[0].m_z, end_move)
            time.sleep(0.1)
            tl_api.af_api.api_SelectObject(mos[0].m_id)
            time.sleep(0.1)
            tl_api.click_keyboard("e")
            time.sleep(0.1)
            end_time = time.time() + 60
            while True:
                if tl_api.find_text("Move closer to Lottie"):
                    tl_api.click_keyboard("x")
                    return
                tl_api.use_skill()
                if time.time() >= end_time:  # 检查是否达到结束时间
                    print("已达到固定时间，退出循环。")
                    break  # 跳出循环

    if n == 4:
        if tl_api.find_text("Move closer to Lottie"):
            p_list = [
                [-876926.4375, 601509.125, -47960.3515625],
                [-873805.0625, 601989.75, -47960.34765625]
            ]
            tl_api.path_move_position(*p_list[1])

    if n == 5:
        lottie = tl_api.get_sorted_list("Lottie")
        if lottie and tl_api.target_distance(lottie[0]) > 22:
            tl_api.path_move_position(-870990.5625, 600865, -48044.875)
            return
        time.sleep(1)
        print("等待门开移动")

