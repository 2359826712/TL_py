import time

from tlapi import TLApi



def execute_tasks(n, tl_api: TLApi):
    def use_grap_ring(ring_name, rin_number):
        # 切换为经典模式
        tl_api.change_game_mode("Classic Mode enabled.")

        z = 0
        ring_list = tl_api.get_sorted_list(ring_name)
        current_time = time.time()
        if tl_api.af_api.api_GetLocalPlayer():
            z = tl_api.af_api.api_GetLocalPlayer().m_z

        for i in range(0, 5):
            if not tl_api.af_api.api_GetLocalPlayer():
                time.sleep(0.5)
                continue
            if tl_api.af_api.api_GetLocalPlayer().m_hp == 0:
                return
            if z < tl_api.af_api.api_GetLocalPlayer().m_z:
                return
            time.sleep(0.5)
            # tl_api.af_api.api_SelectObject(ring_list[rin_number].m_id)
            tl_api.af_api.api_FacingCoordinates(ring_list[rin_number].m_x, ring_list[rin_number].m_y, ring_list[rin_number].m_z)
            time.sleep(0.2)
            tl_api.click_keyboard("f")
            time.sleep(1)
            if time.time() - current_time > 5:
                print("钩锁失败")
                return


    if tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
        tl_api.clear_animation("f")
    def move(x, y, z):
        if tl_api.get_point_distance(tl_api.af_api.api_GetLocalPlayer().m_x, tl_api.af_api.api_GetLocalPlayer().m_y,
                                     tl_api.af_api.api_GetLocalPlayer().m_z, x, y, z) > 200:
            if not tl_api.path_move_position(x, y, z): return
            time.sleep(0.1)
        return True

    def search_UI_list(lists):
        for ac in range(len(lists)):
            if tl_api.find_text(lists[ac]):
                return ac

    def in_position():
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 not in (
                "Watcher's Post", "Fonos Basin"):
            tl_api.teleport("Watcher's Post")
            return
        if not tl_api.in_dungeon():
        # if tl_api.find_text("Talk to Zarek^ on the byway north of the Watcher's Post^ to continue the adventure"):
            if not move(-433560.09375,417264.5625,-42919.453125): return
            tl_api.active_npc("Zarek")
            tl_api.clear_animation("f")
            return

    if n == 1:
        if not tl_api.in_dungeon():
            in_position()
            return
        if not move(-427018.0625,413804.84375,-43116.43359375): return
        time.sleep(0.2)
        tl_api.active_npc("Zarek")
        time.sleep(0.2)
        tl_api.clear_animation("f")
        time.sleep(5)

    if n == 2:
        if not tl_api.in_dungeon():
            in_position()
            return

        UI_list = [
            "Use Relic to activate Transcending Power:",  # 0
            "Enter the cave, watching out for Fire Orc",  # 1
            "Speak with Zarek inside the cave",  # 2
            "Follow Zarek into the cave"
        ]
        index_ui = tl_api.serach_ui(UI_list)
        print(index_ui)
        if index_ui == 0:
            if not move(-427175.0625,413725.5625, -43111.83984375): return
            time.sleep(0.2)
            tl_api.active_npc("Red Relic")
            time.sleep(8)
        if index_ui == 1:
            li1 = tl_api.get_sorted_list("Fonos Settlement Gate")
            if li1 and tl_api.target_distance(li1[0]) < 30:
                if not move(-412981.15625,401408.65625, -41558.22265625): return
                mos = tl_api.get_sorted_list("Orc")
                if mos:
                    for k, value in enumerate(mos):
                        if tl_api.target_distance(value) < 12:
                            tl_api.attack_target(value)
                if not move(-412981.15625,401408.65625,-41558.22265625): return
                tl_api.active_npc("Fonos Settlement Gate")
                time.sleep(5)
                tl_api.path_move_position(-411140.15625, 398685.28125, -41985.0234375)
            else:
                p_list = [
                    [-426011.25, 412574.09375, -43141.6015625],
                    [-422366.8125, 410870.71875, -42815.7109375],
                    [-420088.375, 408634.9375, -42680.82421875],
                    [-412981.15625, 401408.65625, -41558.22265625],
                ]
                p_list = tl_api.format_point(p_list)
                for k in range(0, len(p_list)):
                    tl_api.path_move_position(p_list[k].x, p_list[k].y, p_list[k].z)
                return
        if index_ui == 2:
            if not move(-411032.03125, 398718, -41987.0468): return
            time.sleep(0.2)
            tl_api.active_npc("Zarek")
            time.sleep(0.2)
            tl_api.clear_animation("f")
            time.sleep(5)
        if index_ui == 3:
            time.sleep(5)

    if n == 3:
        if not tl_api.in_dungeon():
            in_position()
            return
        time.sleep(2)
        UI_list = [
            "Speak with Zarek inside the cave",  # 0
            "Collect the measuring device hidden in a brazier",
            "Collect the measuring device hidden in a high place",
            "Collect measuring device hidden beyond the cliff",
        ]
        index_ui = tl_api.serach_ui(UI_list)
        print(index_ui)
        if index_ui == 0:
            if not move(-411032.03125,398718,-41987.04): return
            time.sleep(0.2)
            tl_api.active_npc("Zarek")
            time.sleep(0.2)
            tl_api.clear_animation("f")
            time.sleep(5)
        elif index_ui == 1:
            if not move(-408001.875,394103.34375,-42122.1445): return
            mos = tl_api.get_sorted_list("Orc")
            if mos:
                for k, value in enumerate(mos):
                    if tl_api.target_distance(value) < 12:
                        tl_api.attack_target(value)
            time.sleep(0.2)
            tl_api.active_npc("Blackened Brazier")
            time.sleep(1)
            tl_api.clear_chat(3)
        elif index_ui == 2:
            tl_api.path_move_position(-407607.125, 390648.6875, -42097.30078125)
            tl_api.af_api.api_FacingCoordinates(-407710.5, 387845, -42785.578125)
            f_list = [
                [-407885.25, 387921.40625, -42791.8125]
            ]
            tl_api.fly_moving(f_list)
            time.sleep(1)
            p_list = [
                [-408461.625, 386102.6875, -42171.0546875],
                [-408665.3125, 386173.59375, -41970.19921875],
                [-408837.09375, 386623.96875, -41883.296875],
            ]
            p_list = tl_api.format_point(p_list)
            for k in range(0, len(p_list)):
                if tl_api.move_position(p_list[k].x, p_list[k].y, p_list[k].z) == False: return
            if tl_api.path_move_position(-409595.34375, 387262.09375, -41874.984375) == False: return
            tl_api.active_npc("Flimsy Chest")
            time.sleep(1)
            tl_api.clear_chat(4)
        elif index_ui == 3:
            def my_z():
                if abs(tl_api.af_api.api_GetLocalPlayer().m_z)>abs(-43455):
                    return True
                return False
            
            # 在上一个目标点附近
            junk = tl_api.get_sorted_list(["Junk"])
            if junk:
                distance_junk = tl_api.point_distance(junk[0].m_x,junk[0].m_y,junk[0].m_z,n=3)
            if tl_api.point_distance(-409595.34375, 387262.09375, -41874.984375, n=3) < 1000 or distance_junk > 1000:
                if tl_api.move_position(-409623.75, 387937.0625, -41910.26171875) == False: return
                f_list = [
                    [-407353.09375, 389978.34375, -42636.5390625],
                    [-404170.5625, 391736.71875, -44380.890625],
                    # [-401571.8125, 391634.6875, -45779.55078125],
                    [-400596.03125, 391464.40625, -45059.85546875]
                ]
                tl_api.fly_moving(f_list)
                use_grap_ring("Piton", 0)
                time.sleep(1)
                use_grap_ring("Piton", 1)
                p_list = [
                    [-403046.8125, 393783.25, -42974.046875],
                    [-404420.5625, 393846.65625, -43010.28125],
                ]
                tl_api.list_move(p_list, 1)
                use_grap_ring("Piton", 0)
                time.sleep(2)

                f_list1 = [
                    [-401993.875, 390400.25, -43303.46875],
                ]
                tl_api.fly_moving(f_list1, space=True)
                time.sleep(1)
                return
            
            # 判断人物z坐标高度， 如果人物不在平台上
            if my_z():
                print("不在目标物平台")
                tl_api.teleport("Watcher's Post")
                return

            print("在目标物台子上面")
            distance = tl_api.point_distance(-401924.15625, 390168.03125, -43305,n=3)
            distance1 = tl_api.point_distance(-401924.15625, 390168.03125, -43305, n=2)
            print(distance, distance1)
            if distance > 150:
                if not tl_api.move_position(-401924.15625, 390168.03125, -43305, n=3):return
                return
            time.sleep(1)
            tl_api.active_npc("Junk", active=True, z=200)
            time.sleep(1)
            tl_api.clear_chat(4)
            return




            # distance = tl_api.point_distance(tl_api.get_sorted_list("Junk")[0].m_x,tl_api.get_sorted_list("Junk")[0].m_y,tl_api.get_sorted_list("Junk")[0].m_z,n=3)
            # if not tl_api.get_sorted_list("Junk") or distance>1000:
            #     if tl_api.move_position(-409623.75, 387937.0625, -41910.26171875) == False: return
            #     f_list = [
            #         [-407353.09375, 389978.34375, -42636.5390625],
            #         [-404170.5625, 391736.71875, -44380.890625],
            #         # [-401571.8125, 391634.6875, -45779.55078125],
            #         [-400596.03125, 391464.40625, -45059.85546875]
            #     ]
            #     tl_api.fly_moving(f_list)
            #     use_grap_ring("Piton", 0)
            #     time.sleep(1)
            #     use_grap_ring("Piton", 1)
            #     p_list = [
            #         [-403046.8125, 393783.25, -42974.046875],
            #         [-404420.5625, 393846.65625, -43010.28125],
            #     ]
            #     tl_api.list_move(p_list, 1)
            #     use_grap_ring("Piton", 0)
            #     time.sleep(2)

            #     f_list1 = [
            #         [-401993.875, 390400.25, -43303.46875],
            #     ]
            #     tl_api.fly_moving(f_list1, space=True)
            #     time.sleep(1)
            #     return

            # if tl_api.point_distance(-401924.15625, 390168.03125, -43305,n=1) > 200:
            #     if not tl_api.move_position(-401924.15625, 390168.03125, -43305, my_z):return
            #     return
            # time.sleep(1)
            # tl_api.active_npc("Junk",z=200)
            # time.sleep(1)
            # tl_api.clear_chat(4)

    if n == 4:
        if not tl_api.in_dungeon():
            in_position()
            return
        time.sleep(5)
        UI_list = [
            "Bring collected devices to Zarek",  # 0
            "Defeat the Fire Orc Chief Priest",
        ]
        index_ui = tl_api.serach_ui(UI_list)
        print(index_ui)
        if index_ui == 0:
            li2 = tl_api.get_sorted_list("Zarek")
            if not li2:
                tl_api.exit_dungeon()
                return
            if not move(-410891.125,397868.3125,-42129.6): return
            time.sleep(0.2)
            tl_api.active_npc("Zarek")
            time.sleep(0.2)
            tl_api.clear_animation("f")
            time.sleep(1)
        if index_ui == 1:
            mos = tl_api.get_sorted_list("Fire Orc Chief Priest")
            if mos:
                for k, value in enumerate(mos):
                    tl_api.attack_target(value)
            time.sleep(0.2)

    if n == 5:
        if not tl_api.in_dungeon():
            in_position()
            time.sleep(2)
            return
        if not move(-410092.65625,394943.15625, -42206.316406): return
        tl_api.active_npc("Zarek")
        time.sleep(0.2)
        tl_api.clear_animation("f")
        time.sleep(1)
