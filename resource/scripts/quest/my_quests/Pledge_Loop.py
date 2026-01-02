import math
import time

from tlapi.tlapi import TLApi


def execute_tasks(n, tl_api: TLApi):
    if tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
        for k in range(0, 50):
            time.sleep(0.1)
            tl_api.find_text("Let me explain the situation...", 1)
            tl_api.find_text("What happened to Ezekiel?", 1)
            tl_api.click_keyboard("f")
            if tl_api.find_png("other\\Esc_Skip_A.bmp"):
                tl_api.click_keyboard("esc")
            if not tl_api.af_api.api_GetLocalPlayer().m_isAnimation:return
            
    def open_TP():
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 == "Temple of Sylaveth Entrance":
            if (
                tl_api.path_move_position(-245602.015625, 704575.0625, -36778.890625)
                == False
            ):
                return
            tl_api.active_npc("Waypoint")
            time.sleep(2)
            tl_api.clear_animation("esc")
        else:
            if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Stonegard Castle":
                tl_api.teleport("Stonegard Castle")
                return
            p_list = [
                [-239384, 702098, -31919],  # 0
                [-241164, 703078, -32662],  # 1
                [-245102, 704934, -36779],  # 2
            ]
            p_list = tl_api.format_point(p_list)
            a = tl_api.get_nearest_point(p_list)
            for k in range(a, len(p_list)):
                if k == 0:
                    if (
                        tl_api.path_move_position(p_list[k].x, p_list[k].y, p_list[k].z)
                        == False
                    ):
                        return
                if k == 1:
                    if (
                        tl_api.move_position(p_list[k].x, p_list[k].y, p_list[k].z)
                        == False
                    ):
                        return
                    f_list = [
                        [-245102, 704934, -36779],
                    ]
                    tl_api.fly_moving(f_list)
                if k == 2:
                    time.sleep(0.5)
                    tl_api.active_npc("Waypoint")
                    time.sleep(2)
                    tl_api.clear_animation("esc")

    def go_to_Hall():
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Hall of Oaths":
            if (
                tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8
                != "Temple of Sylaveth Entrance"
            ):
                tl_api.teleport("Temple of Sylaveth")
                return
            position = {"x": -247542, "y": 699753, "z": -36669}
            if (
                tl_api.get_point_distance(
                    tl_api.af_api.api_GetLocalPlayer().m_x,
                    tl_api.af_api.api_GetLocalPlayer().m_y,
                    tl_api.af_api.api_GetLocalPlayer().m_z,
                    position["x"],
                    position["y"],
                    position["z"],
                )
                > 100
            ):
                if (
                    tl_api.path_move_position(
                        position["x"], position["y"], position["z"],tl_api.in_dungeon
                    )
                    == False
                ):
                    return
            time.sleep(0.2)
            tl_api.active_npc("Ezekiel's Seal")
            time.sleep(0.2)
            tl_api.clear_animation("f")
            return

    # def move(x, y, z):
    #     if (tl_api.point_distance(x, y, z, n=1) > 200):
    #         if not tl_api.path_move_position(x, y, z, tl_api.in_dungeon):
    #             return False
    #         time.sleep(0.1)
    #     return True

    if n == 1:
        if not tl_api.is_waypoint_open("Temple of Sylaveth"):
            open_TP()
            return
        

        if (
            tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8
            not in "Temple of Sylaveth Entrance"
        ):
            tl_api.teleport("Temple of Sylaveth")
            return
        if (tl_api.point_distance(-247542, 699753, -36669, n=1) > 200):
            if not tl_api.path_move_position(-247542, 699753, -36669, tl_api.in_dungeon):
                return 
        time.sleep(0.2)
        tl_api.active_npc("Ezekiel's Seal")
        time.sleep(0.2)
        tl_api.clear_animation("f")

    if n == 2:

        def move_position_loop(x, y, z, callback=None):
            if tl_api.af_api.api_GetLocalPlayer():
                if tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
                    print("剧情中不移动...")
                    tl_api.click_keyboard("f")
                    time.sleep(0.1)
                    tl_api.click_keyboard("esc")
                    return
                count = 0
                current_time = time.time()
                current_x = tl_api.af_api.api_GetLocalPlayer().m_x
                current_y = tl_api.af_api.api_GetLocalPlayer().m_y
                current_z = tl_api.af_api.api_GetLocalPlayer().m_z
                while True:
                    # if tl_api.is_game_disconnected():
                    #     return
                    if tl_api.af_api.api_GetLocalPlayer().m_hp == 0:
                        print("移 动 中 人 物 死 亡 . .")
                        return False
                    distance = tl_api.point_distance(x, y, z)
                    if distance < 200:
                        break
                    tl_api.af_api.api_FacingCoordinates(x, y, z)
                    if not tl_api.af_api.api_GetLocalPlayer().m_isMove:
                        tl_api.click_keyboard("/")
                    if callable(callback) == True:
                        if callback() == True:
                            if tl_api.af_api.api_GetLocalPlayer().m_isMove:
                                tl_api.click_keyboard("/")
                            return False
                    # 每隔2秒判断移动失败
                    my_time = time.time()
                    if my_time - current_time >= 2:
                        if tl_api.point_distance(current_x, current_y, current_z) < 500:
                            print(f"移 动 失 败 A . . {count}")
                            tl_api.click_keyboard("space")
                            if tl_api.in_dungeon():
                                print("副本地图")
                                count += 0.2
                            elif tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
                                tl_api.click_keyboard("f")
                                time.sleep(0.1)
                                tl_api.click_keyboard("esc")
                            else:
                                count += 1
                            time.sleep(0.5)
                            if 0.8<count < 1.2:
                                if tl_api.af_api.api_GetLocalPlayer().m_isMove:
                                    tl_api.click_keyboard("/")
                                time.sleep(0.2)
                                npc = tl_api.get_sorted_list("Memory Sign")
                                def dis():
                                    if npc:
                                        if tl_api.point_distance(npc[0].m_x, npc[0].m_y, npc[0].m_z, n=3)<200:
                                            return True
                                    return False
                                if npc:
                                    tl_api.move_position(npc[0].m_x,npc[0].m_y,npc[0].m_z,dis)
                                return False
                            if count > 3:
                                return False
                        else:
                            count = 0
                            current_time = time.time()
                            current_x = tl_api.af_api.api_GetLocalPlayer().m_x
                            current_y = tl_api.af_api.api_GetLocalPlayer().m_y
                            current_z = tl_api.af_api.api_GetLocalPlayer().m_z
                if tl_api.af_api.api_GetLocalPlayer().m_isMove:
                    tl_api.click_keyboard("/")
                return True

        def get():
            p_list = [
                [-207607, 685782, -51281],  # 1 交互
                [-206306, 689421, -50719],  # 2
                [-206972, 690852, -50750],  # 3
                [-210120, 689338, -50750],  # 4 交互
                [-209583, 688375, -50674],  # 5 钩爪
                [-209193.828125, 686204.0625, -50284.5078125],  # 6 飞
                # [-208923.9375, 685605.75, -50277],  # 7
                [-209029.015625, 685710.5625, -50430.80078125],
                [-209252, 684817, -50096],  # 8 飞
                [-209978.0625, 682442.5625, -50749.48828125],  # 9
                [-209768, 681027, -50750],  # 10
                [-205199, 681024, -50750],  # 11
                [-204328, 682133, -50750],  # 12
                [-204328, 682133, -50750],  # 13 交互
                [-204801, 683042, -50674],  # 14
                [-205516, 683625, -50694],  # 15
                [-206134, 684047, -50497],  # 16 钩爪
                [-207323, 685065, -49599],  # 17
            ]
            p_list = tl_api.format_point(p_list)
            a = tl_api.get_nearest_point(p_list)
            for k in range(a, len(p_list)):
                if k!=5:
                    if not move_position_loop(p_list[k].x, p_list[k].y, p_list[k].z):
                        # time.sleep(2)
                        # tl_api.teleport("Temple of Sylaveth")
                        return
                print(k)
                if k == 0:
                    
                    tl_api.active_npc("Memory Sign")
                    time.sleep(0.2)
                    tl_api.clear_chat(3)
                elif k == 3:
                    # if not move_position_loop(p_list[k].x, p_list[k].y, p_list[k].z):
                    #     return
                    time.sleep(10)
                    tl_api.active_npc("Memory Sign")
                    time.sleep(0.2)
                    tl_api.click_keyboard("f")
                    time.sleep(6)
                elif k == 4:
                    # if not move_position_loop(p_list[k].x, p_list[k].y, p_list[k].z):
                    #     tl_api.teleport("Temple of Sylaveth")
                    #     return
                    tl_api.use_grap_ring("Piton", 0)
                    time.sleep(0.1)
                    if not move_position_loop(p_list[5].x, p_list[5].y, p_list[5].z):
                        return
                elif k == 5:
                    tl_api.af_api.api_FacingCoordinates(
                        p_list[k + 1].x, p_list[k + 1].y, p_list[k + 1].z
                    )
                    tl_api.click_keyboard("w", 1)
                    time.sleep(0.1)
                    tl_api.click_keyboard("space")
                    time.sleep(0.1)
                    tl_api.click_keyboard("space")
                    time.sleep(0.1)
                    tl_api.click_keyboard("space")
                    time.sleep(0.1)
                    tl_api.click_keyboard("w", 2)
                    time.sleep(0.5)
                    # move_position_loop(p_list[6].x, p_list[6].y, p_list[6].z)
                elif k == 7:
                    # if not move_position_loop(p_list[k].x, p_list[k].y, p_list[k].z):
                    #     return
                    tl_api.af_api.api_FacingCoordinates(
                        p_list[k + 1].x, p_list[k + 1].y, p_list[k + 1].z
                    )
                    time.sleep(0.1)
                    tl_api.click_keyboard("w", 1)
                    time.sleep(0.1)
                    tl_api.click_keyboard("space", click_n=5)
                    time.sleep(0.5)
                    tl_api.click_keyboard("w", 2)
                    time.sleep(0.1)
                elif k == 12:
                    # if not move_position_loop(p_list[k].x, p_list[k].y, p_list[k].z):
                    #     return
                    time.sleep(10)
                    tl_api.active_npc("Memory Sign")
                    tl_api.click_keyboard("f")
                    time.sleep(6)
                elif k == 15:
                    # if not move_position_loop(p_list[k].x, p_list[k].y, p_list[k].z):
                    #     return
                    tl_api.use_grap_ring("Piton", 0)
                    time.sleep(0.1)
                elif k == 16:
                    # if not move_position_loop(p_list[k].x, p_list[k].y, p_list[k].z):
                    #     return
                    tl_api.active_npc("Pledge Artifact")
                    tl_api.click_keyboard("f")
                # else:
                #     if not move_position_loop(p_list[k].x, p_list[k].y, p_list[k].z):
                #         return

        go_to_Hall()
        UI_list = [
            "Track down Ezekiel's whereabouts",  # 0
            "Follow Scarla's Ghost inside the Hall",  # 1
            "Investigate the Memory Sign",  # 2
            "Use the Memory Sign to lift Ezekiel's Seal",  # 3
            "Follow Scarla's Ghost inside the Hall",  # 4
            "Speak with Scarla's Ghost",  # 5
            "Activate the Memory Sign",  # 6
            "Examine the Floating Thought",  # 7
            "Examine the Energy-Infused Necklace ",  # 8
        ]
        index = tl_api.serach_ui(UI_list)
        print(index)
        if index == 0:
            if (tl_api.point_distance(-220580, 685840, -50121, n=1) > 200):
                if not tl_api.path_move_position(-220580, 685840, -50121):return
            time.sleep(0.2)
            tl_api.active_npc("Memory Fragment")
            time.sleep(0.2)
            tl_api.clear_chat(3)
            tl_api.clear_animation("f")
            time.sleep(5)
        elif index == 1:
            if not tl_api.path_move_position(-218311, 685867, -49958):
                return
            time.sleep(0.2)
            li1 = tl_api.get_sorted_list("Scarla's Ghost")
            if li1 and tl_api.target_distance(li1[0]) > 20:
                if not tl_api.path_move_position(-207677, 685801, -51281):
                    return
            time.sleep(3)
        elif index == 2:
            p_list = [
                [-218311, 685867, -49958],  # 0
                [-216982, 685871, -49958],  # 1
            ]
            p_list = tl_api.format_point(p_list)
            a = tl_api.get_nearest_point(p_list)
            for k in range(a, len(p_list)):
                if not tl_api.path_move_position(p_list[k].x, p_list[k].y, p_list[k].z):
                    return
                if k == 0:
                    tl_api.active_npc("Memory Sign")
                    time.sleep(0.2)
                    tl_api.clear_chat(3)
                if k == 1:
                    tl_api.active_npc("Ezekiel's Seal")
                    time.sleep(0.2)
                    tl_api.click_keyboard("f")
            time.sleep(5)
        elif index == 3:
            time.sleep(0.2)
            li1 = tl_api.get_sorted_list("Scarla's Ghost")
            if li1 and tl_api.target_distance(li1[0]) > 30:
                if not tl_api.path_move_position(-218311, 685867, -49958):
                    return
            if not tl_api.path_move_position(-207677, 685801, -51281):
                return
            time.sleep(3)
        elif index == 4:
            time.sleep(0.2)
            if not tl_api.path_move_position(-207677, 685801, -51281):
                return
            time.sleep(3)
        elif index == 5:
            if not tl_api.path_move_position(-207677, 685801, -51281):
                return
            tl_api.active_npc("Scarla's Ghost")
            time.sleep(1)
        elif index == 6:
            tl_api.active_npc("Memory Sign")
            tl_api.clear_chat(1)
            time.sleep(3)
            get()
            time.sleep(2)
        elif index == 7:
            if -51300 < tl_api.af_api.api_GetLocalPlayer().m_z < -51200:
                if not tl_api.path_move_position(-207607, 685782, -51281):
                    return
                tl_api.active_npc("Memory Sign")
                tl_api.clear_chat(1)
                time.sleep(3)
            get()
            time.sleep(2)
        elif index == 8:
            if not tl_api.path_move_position(-207607, 685782, -51281):
                return
            tl_api.active_npc("Energy-Infused Necklace")
            time.sleep(0.1)
            tl_api.click_keyboard("f")
            time.sleep(5)

    if n == 3:
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Hall of Oaths":
            go_to_Hall()
        UI_list = [
            "Go inside the Hall of Oaths",
            "Activate the Memory Sign",
            "Track down Ezekiel's",
            "Examine the Second Thought",
            "Examine the Energy-Infused Sword",
        ]
        index = tl_api.serach_ui(UI_list)
        print(index)
        if index == 0:
            if not tl_api.path_move_position(-197220, 685798, -50741):
                return
        elif index == 1:
            position = {"x": -196753.6875, "y": 685784.125, "z":-50649.44140625}
            if (
                tl_api.get_point_distance(
                    tl_api.af_api.api_GetLocalPlayer().m_x,
                    tl_api.af_api.api_GetLocalPlayer().m_y,
                    tl_api.af_api.api_GetLocalPlayer().m_z,
                    position["x"],
                    position["y"],
                    position["z"],
                )
                > 200
            ):
                if not tl_api.path_move_position(
                    position["x"], position["y"], position["z"]
                ):
                    return
                return
            time.sleep(0.2)
            tl_api.active_npc("Memory Sign")
            time.sleep(3)
        elif index == 2:
            p_list = [
                [-195739, 685171, -50750],
                [-195120, 685857, -50750],
                [-195761, 686709, -50750],
            ]
            # p_list = tl_api.format_point(p_list)
            # a = tl_api.get_nearest_point(p_list)
            # for k in range(a, len(p_list)):
            for k in p_list:
                if not tl_api.path_move_position(*k):#p_list[k].x, p_list[k].y, p_list[k].z
                    return
                tl_api.active_npc("Memory Sign")
                time.sleep(0.2)
                tl_api.clear_chat(2)
                time.sleep(6)
        elif index == 3:
            if not tl_api.path_move_position(-196620, 685997, -50750):
                return
            tl_api.active_npc("Pledge Artifact")
            tl_api.click_keyboard("f")
            time.sleep(3)
        elif index == 4:
            if not tl_api.path_move_position(-196620, 685997, -50750):
                return
            tl_api.active_npc("Energy-Infused Sword")
            tl_api.click_keyboard("f")
            time.sleep(3)

    if n == 4:
        go_to_Hall()
        UI_list = [
            "Go inside the Hall of Oaths",
            "Speak with Scarla's Ghost",
            "Activate the Memory Sign",
            "Examine the Energy-Infused Dagger",
        ]
        index = tl_api.serach_ui(UI_list)
        print(index)
        if index == 0:
            if (
                tl_api.get_point_distance(
                    tl_api.af_api.api_GetLocalPlayer().m_x,
                    tl_api.af_api.api_GetLocalPlayer().m_y,
                    tl_api.af_api.api_GetLocalPlayer().m_z,
                    -196902,
                    692864,
                    -51881,
                )
                < 1000
            ):
                if not tl_api.path_move_position(-197222, 699401, -52378):
                    return
                tl_api.active_npc("Pledge Artifact")
                tl_api.click_keyboard("f")
                time.sleep(3)
            else:
                if not tl_api.path_move_position(-197153, 691779, -51776):
                    return
                li1 = tl_api.get_sorted_list("Scarla's Ghost")
                if not li1:
                    if not tl_api.path_move_position(-197222, 699401, -52378):
                        return
        elif index == 1:
            if not tl_api.path_move_position(-196942, 692853, -51881):
                return
            time.sleep(0.2)
            tl_api.active_npc("Scarla's Ghost")
            time.sleep(0.5)
            # tl_api.find_text("What happened to Ezekiel?", 1)
            # tl_api.clear_chat(3)
            # if not tl_api.path_move_position(-197178, 692608, -51881):
            #     return
            # time.sleep(10)
        elif index == 2:
            if not tl_api.path_move_position(-196902, 692864, -51881):
                return
            time.sleep(0.1)
            tl_api.active_npc("Memory Sign")
            tl_api.click_keyboard("f")
            time.sleep(5)
        elif index == 3:
            if not tl_api.path_move_position(-197223, 700963, -52337):
                return
            tl_api.active_npc("Energy-Infused Dagger")
            tl_api.click_keyboard("f")
            time.sleep(3)
            tl_api.clear_animation("esc")

    if n == 5:

        def attack_target(target):
            # 判断是否停止移动
            def end_move():
                list = tl_api.get_sorted_list(target.m_utf8name)
                if list and tl_api.target_distance(list[0]) <= 2:
                    return True
                return False

            # 切换为动作模式
            tl_api.change_game_mode("Action Mode enabled.")

            target_list = tl_api.get_sorted_list([target.m_utf8name])
            # 移动到目标附近
            if tl_api.target_distance(target_list[0]) > 2:
                if not tl_api.path_move_position_a(
                    target_list[0].m_x, target_list[0].m_y, target_list[0].m_z, end_move
                ):
                    return
            a = 0
            current_time = time.time()
            current_hp = target_list[0].m_hp
            print(f"攻 击 目 标 : {target_list[0].m_utf8name}")
            while True:
                # if tl_api.is_game_disconnected():
                #     print("攻 击 中 游 戏 掉 线 . .")
                #     return False
                # 人物死亡
                if tl_api.af_api.api_GetLocalPlayer().m_hp == 0:
                    print("攻 击 中 人 物 死 亡 . .")
                    return True

                # 目标不存在， 退出攻击
                if tl_api.is_target_death(target_list[0]):
                    tl_api.click_keyboard("x", click_n=3)
                    return True

                # 攻击中处于变身状态， 退出攻击
                if tl_api.is_animal_morphology():
                    return True

                # 根据ID实时查询目标信息
                selected_target = tl_api.get_sort_list_id(target_list[0].m_id)
                if not selected_target:
                    print("目标不存在， 退出攻击")
                    tl_api.click_keyboard("x", click_n=3)
                    return True
                if tl_api.target_distance(selected_target[0]) > 2:
                    if not tl_api.path_move_position_a(
                        selected_target[0].m_x,
                        selected_target[0].m_y,
                        selected_target[0].m_z,
                        end_move,
                    ):
                        return
                tl_api.af_api.api_FacingCoordinates(
                    selected_target[0].m_x,
                    selected_target[0].m_y,
                    selected_target[0].m_z,
                )
                tl_api.af_api.api_SelectObject(target_list[0].m_id)

                li1 = tl_api.get_sorted_list("Pledge Artifact")
                if li1:
                    print(f"li1: {len(li1)}")
                    if not tl_api.path_move_position(
                        li1[0].m_x, li1[0].m_y, li1[0].m_z
                    ):
                        return
                    tl_api.active_npc("Pledge Artifact")
                else:
                    # 每隔300毫秒判断释放技能
                    if a % 3 == 0:
                        print(f"HP: {selected_target[0].m_hp} / {current_hp}")
                        tl_api.use_skill()
                    time.sleep(0.1)
                    a += 1
                    # 20 秒怪无伤 认定打怪失败卡点
                    if time.time() - current_time > 20:
                        print("判断怪物状态")
                        if selected_target[0].m_hp == current_hp:
                            if tl_api.af_api.api_GetLocalPlayer().m_level > 4:
                                print(f"20 秒 怪 无 伤, 攻 击 失 败 . .")
                                tl_api.click_keyboard("w", 1)
                                time.sleep(0.5)
                                tl_api.click_keyboard("w")
                                time.sleep(0.5)
                                tl_api.teleport("B")
                                time.sleep(0.5)
                            tl_api.click_keyboard("w")
                            time.sleep(0.5)
                            return False
                        else:
                            print("更新时间统计")
                            current_time = time.time()
                            current_hp = selected_target[0].m_hp

        go_to_Hall()
        UI_list = [
            "Defeat the Vampire Leonardas with the",
            "Defeat Vampire Leonardas",
        ]
        index = tl_api.serach_ui(UI_list)
        print(index)
        if index in (0, 1):
            
            target = tl_api.get_sorted_list("Leonardas")
            li1 = tl_api.get_sorted_list("Pledge Artifact")
            if target or li1:
                if target:
                    print(f"target: {len(target)}")
                    attack_target(target[0])
                elif li1:
                    print(f"li1: {len(li1)}")
                    if not tl_api.path_move_position(li1[0].m_x, li1[0].m_y, li1[0].m_z):
                        return
                    tl_api.active_npc("Pledge Artifact")
            else:
                if not tl_api.path_move_position(-197232, 700842, -52337):
                    return
                time.sleep(2)
