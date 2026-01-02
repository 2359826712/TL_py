import math
import time

from tlapi import TLApi


def execute_tasks(n, tl_api: TLApi):
    def open_Relic():
        if tl_api.find_png("other\\Investigate.bmp"):
            return True
        return False
    def set_Relic_position():
        x, y = 700, 375
        tl_api.mouse_down_up(x, y, click_type=1)
        time.sleep(0.1)
        for i in range(50):
            tl_api.af_api.api_MoveTo(700 - i, 375)
            time.sleep(0.1)
            if tl_api.find_png("other\\test_2.bmp"):
                print("旋转完成")
                tl_api.mouse_down_up(x, y, click_type=2)
                return True
        tl_api.mouse_down_up(x, y, click_type=2)
        tl_api.click_keyboard("esc")
        print("旋转失败")
        return False
    def click_Relic():
        point_list = [
            [750, 427],
            [866, 460],
            [736, 561],
        ]
        for point in point_list:
            tl_api.mouse_down_up(*point, click_sleep=1.5)
            time.sleep(1)
    def find(): 
        tl_api.af_api.api_EnableRealMouse(0,5,80)
        if not open_Relic():
            tl_api.click_keyboard("f")
            time.sleep(1)
            return
        if not set_Relic_position():
            time.sleep(2)
            tl_api.close_animation_ui()
            return
        tl_api.af_api.api_EnableRealMouse(2,5,80)
        time.sleep(1)
        click_Relic()

    def fly_moving(point_list):
        # 默认处理w卡按下状态
        tl_api.click_keyboard('w', 2)

        #格式化传入的坐标列表
        plist = tl_api.format_point(point_list)
        #执行逻辑
        tl_api.af_api.api_FacingCoordinates(plist[0].x, plist[0].y, plist[0].z)
        time.sleep(1)
        end_time = time.time() + 30
        while True:
            time.sleep(0.05)
            if not tl_api.is_animal_morphology():
                if not tl_api.change_fly(plist[0]):
                    print("变身飞行失败")
                    return False
                continue
            
            for k, v in enumerate(plist):
                print(f"飞行中第 {k} 个点")
                if not tl_api.fly_x(v):
                    tl_api.click_keyboard('w', 2)
                    tl_api.click_keyboard('s', 2)
                    return False
            tl_api.fly_down()
            tl_api.click_keyboard('w', 2)
            tl_api.click_keyboard('s', 2)
            if time.time() >= end_time:  # 检查是否达到结束时间
                print("已达到固定时间，退出循环。")
                return False
            return True

    def use_grap_ring(ring_name, rin_number):
        # 切换为经典模式
        tl_api.change_game_mode("Classic Mode enabled.")

        x, y, z = 0, 0, 0
        ring_list = tl_api.get_sorted_list(ring_name)
        current_time = time.time()
        if tl_api.af_api.api_GetLocalPlayer():
            x, y, z = tl_api.af_api.api_GetLocalPlayer().m_x, tl_api.af_api.api_GetLocalPlayer().m_y, tl_api.af_api.api_GetLocalPlayer().m_z

        while True:
            # if tl_api.is_game_disconnected():
            #     return
            if not tl_api.af_api.api_GetLocalPlayer():
                time.sleep(0.5)
                continue
            
            if tl_api.af_api.api_GetLocalPlayer().m_hp == 0:
                print("人物死亡")
                return False
            
            if x != tl_api.af_api.api_GetLocalPlayer().m_x and y != tl_api.af_api.api_GetLocalPlayer().m_y and z != tl_api.af_api.api_GetLocalPlayer().m_z:
                print("钩锁成功")
                return True
            tl_api.af_api.api_FacingCoordinates(ring_list[rin_number].m_x, ring_list[rin_number].m_y, ring_list[rin_number].m_z)
            time.sleep(0.2)
            tl_api.click_keyboard("f")

            time.sleep(1)
            if time.time() - current_time > 5:
                print("钩锁失败")
                return False

    def list_move_position(plist):
        if tl_api.af_api.api_GetLocalPlayer():
            path_list = plist
            for k, value in enumerate(path_list):
                if k == 2:
                    tl_api.click_keyboard("shift")
                print("- - " * 10, k)
                count = 0
                current_time2 = time.time()
                current_x = tl_api.af_api.api_GetLocalPlayer().m_x
                current_y = tl_api.af_api.api_GetLocalPlayer().m_y
                current_z = tl_api.af_api.api_GetLocalPlayer().m_z
                end_time1 = time.time() + 240
                while True:
                    # if tl_api.is_game_disconnected():
                    #     return
                    if tl_api.compare_point_obj(value.x, value.y, value.z):
                        break
                    # if tl_api.skip_target(value.x, value.y, value.z):
                    #     break
                    if tl_api.af_api.api_GetLocalPlayer().m_hp == 0:
                        print("移 动 中 人 物 死 亡 . .")
                        return False
                    distance = tl_api.point_distance(value.x, value.y, value.z)
                    if distance < 100:
                        break
                    tl_api.af_api.api_FacingCoordinates(value.x, value.y, value.z)
                    if not tl_api.af_api.api_GetLocalPlayer().m_isMove:
                        tl_api.click_keyboard("/")

                    # 每隔2秒判断移动失败
                    my_time = time.time()
                    if my_time - current_time2 >= 0.35:
                        if tl_api.point_distance(current_x, current_y, current_z) < 100:
                            print(f"移 动 失 败 . . {count}")
                            tl_api.click_keyboard("space")
                            count += 1
                            time.sleep(0.1)
                            if count > 3:
                                if tl_api.af_api.api_GetLocalPlayer().m_level > 4:
                                    print("路 径 移 动 失 败, 回城！")
                                    tl_api.click_keyboard("w")
                                    time.sleep(0.5)
                                    tl_api.teleport("B")
                                    time.sleep(1)
                                tl_api.click_keyboard("w")
                                time.sleep(0.5)
                                return False
                        else:
                            count = 0
                            current_time2 = time.time()
                            current_x = tl_api.af_api.api_GetLocalPlayer().m_x
                            current_y = tl_api.af_api.api_GetLocalPlayer().m_y
                            current_z = tl_api.af_api.api_GetLocalPlayer().m_z
                    current_time1 = time.time()  # 获取当前时间
                    if current_time1 >= end_time1:  # 检查是否达到结束时间
                        print("已达到固定时间，退出循环。")
                        break  # 跳出循环
            if tl_api.af_api.api_GetLocalPlayer().m_isMove:
                print("停 止 移 动")
                tl_api.click_keyboard("/")
            return True

    def search_UI_list(lists):
        for k in range(len(lists)):
            if tl_api.find_text(lists[k]):
                return k

    def move(x, y, z):
        if (
            tl_api.get_point_distance(
                tl_api.af_api.api_GetLocalPlayer().m_x,
                tl_api.af_api.api_GetLocalPlayer().m_y,
                tl_api.af_api.api_GetLocalPlayer().m_z,
                x,
                y,
                z,
                n=1,
            )
            > 300
        ):
            if not tl_api.path_move_position(x, y, z):
                return False
            time.sleep(0.1)
        return True

    def to_task():
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Akidu Valley":
            tl_api.teleport("Akidu Valley")
            return
        if not move(-52145.046875, 499993.4375, -35366.71484375):
            return
        tl_api.active_npc("Orc Building")
        time.sleep(0.1)
        tl_api.clear_chat(5)
        tl_api.clear_animation("f")

    if n in (1, 2):
        UI_list = [
            "Speak with Benny",  # 0
            "Investigate the Relic brought by Talon",  # 1
            "Use Relic to activate Transcending Power:",  # 2
        ]

        # 进入副本
        if not tl_api.in_dungeon():
            to_task()
            return
        
        # 线索界面
        if tl_api.af_api.api_GetLocalPlayer().m_isAnimation and tl_api.find_text("Investigate"):
        # if tl_api.find_text("Hold and Drag"):
            
            find()
            tl_api.af_api.api_EnableRealMouse(2,5,80)
            return
        
        # 对话标记
        if tl_api.find_text("Zarek had a relic that looked like this."):
            tl_api.click_keyboard("f")
            return
        
        index_ui = tl_api.serach_ui(UI_list)
        print(index_ui)


        if index_ui == 0:
            ben = tl_api.get_sorted_list("Benny")
            if ben and tl_api.target_distance(ben[0]) > 50:
                if (
                    tl_api.path_move_position(ben[0].m_x, ben[0].m_y, ben[0].m_z)
                    == False
                ):
                    return
                mos = tl_api.get_sorted_list(20)
                if mos:
                    for k in range(0, len(mos)):
                        tl_api.attack_target(mos[k])
            else:
                if not move(-64678.4609375, 487769.0625, -51143.82421875):
                    return
                tl_api.active_npc("Benny")
                time.sleep(1)
                tl_api.clear_animation("f")

        if index_ui == 1:
            if not move(-66447.6171875, 488274.5, -50260.1640625):
                return
            tl_api.active_npc("Blue Relic")
            time.sleep(1)
            tl_api.clear_chat(3)

        if index_ui == 2:
            if not move(-66447.6171875, 488274.5, -50260.164062):
                return
            tl_api.active_npc("Blue Relic")
            tl_api.wait_for_active()
            time.sleep(2)


    if n == 3:
        # find()

        if tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
            tl_api.clear_animation("f")
            time.sleep(2)
            return

        UI_list = [
            "Use Relic to activate Transcending Power:",  # 0
            "Use the device on the cliff to lower the",  # 1
            "Speak with Benny and then escape",  # 2
        ]

        index_ui = tl_api.serach_ui(UI_list)
        print(index_ui)
        if not tl_api.in_dungeon():
            to_task()

        if index_ui == 2:
            Benny_point = [-66566.765625, 488358.59375, -50260.1484375]
            start_fly = [-62856.50390625, 486658.75, -46720.82421875]
            # 如果在上一個目標點附近
            if tl_api.point_distance(-62604.0546875, 486403.71875, -46716.6796875) < 300:
                if not tl_api.path_move_position(*start_fly): return
                time.sleep(0.1)
                tl_api.fly_moving([Benny_point])
                time.sleep(0.1)
                if not move(-66447.6171875, 488274.5, -50260.1):
                    return

                time.sleep(0.2)

                print("active 11111111111111")
                tl_api.active_npc("Benny", active=True, z=100)
                time.sleep(0.2)
                return
            
            if not tl_api.path_move_position(*Benny_point):
                return

            print("active 2222222222222222")
            tl_api.active_npc("Benny", active=True, z=100)
            time.sleep(0.2)


        if index_ui == 0:
            if not move(-66447.6171875, 488274.5, -50260):
                return
            tl_api.active_npc("Blue Relic")
            time.sleep(10)

        if index_ui == 1:
            time.sleep(15)
            end_time = time.time() + 300
            while True:
                # if tl_api.is_game_disconnected():
                #     return
                p_list = [
                    [-63314.5234375, 489692.5625, -50432.3828125],  # 0
                    [-62605.19921875, 489733.53125, -49895.0390625],  # 1
                    [-64327.07421875, 493828.9375, -49412.421875],  # 2
                    [-67256.6484375, 492957.5, -47925.546875],  # 3
                    [-67031.9140625, 492049.25, -46663.94140625],  # 4
                    [-64554.40625, 490455.4375, -46378.8515625],  # 5
                    [-62563.11328125, 488118.375, -46055.06640625],  # 6   旧-62605.69140625, 488561.4375, -45381.41796875
                    [-62578.2890625, 488008.78125, -46155.41015625],  # 7
                    [-62492.765625, 487309.6875, -46719.359375],  # 8
                    [-62804.55859375, 486525.96875, -46720.859375],  # 9
                    [-62604.0546875, 486403.71875, -46716.6796875],  # 10
                ]
                p_list = tl_api.format_point(p_list)
                for k in range(0, len(p_list)):
                    print(k)
                    if k in (0, 4, 6, 7, 8, 9):
                        if (
                            tl_api.move_position(p_list[k].x, p_list[k].y, p_list[k].z)
                            == False
                        ):
                            return
                    if k == 1:
                        if (
                            tl_api.path_move_position(
                                p_list[k].x, p_list[k].y, p_list[k].z
                            )
                            == False
                        ):
                            return
                        time.sleep(1)
                        if tl_api.af_api.api_GetLocalPlayer().m_z < -49900:
                            return
                        tl_api.active_npc("Mysterious Controlling Device")
                        time.sleep(8)
                    if k == 2:
                        p_list2 = [
                            [-62730.171875, 490507.125, -49917.796875],  # 0
                            [-62906.23046875, 491261.84375, -49609.80078125],  # 1
                            [-63701.125, 492068.53125, -49607.796875],  # 2
                            [-64215.62890625, 493996.1875, -49413.19921875],  # 3
                        ]
                        p_list1 = tl_api.format_point(p_list2)
                        
                        list_move_position(p_list1)
                        time.sleep(0.1)
                        if not use_grap_ring("Piton", 0):return
                    if k == 3:
                        tl_api.af_api.api_FacingCoordinates(
                            p_list[k].x, p_list[k].y, p_list[k].z
                        )
                        f_list = [
                            [-67256.6484375, 492957.5, -47925.546875],
                        ]
                        if not fly_moving(f_list):return
                        if (
                            tl_api.move_position(p_list[k].x, p_list[k].y, p_list[k].z)
                            == False
                        ):
                            return
                        time.sleep(0.01)
                        if not use_grap_ring("Piton", 0):return
                    if k == 5:
                        p_list2 = [
                            [-66983.1796875, 491934.59375, -46610.3125],  # 1
                            [-66844.3515625, 491577.71875, -46542.95703125],  # 2
                            [-66308.0546875, 491229.96875, -46398.01953125],  # 3
                            [p_list[k].x, p_list[k].y, p_list[k].z],
                        ]
                        p_list1 = tl_api.format_point(p_list2)
                        if not list_move_position(p_list1):return
                        if not use_grap_ring("Piton", 0):return
                        time.sleep(3)
                        f_list = [
                            [-62605.69140625, 488561.4375, -45381.41796875],
                        ]
                        if not fly_moving(f_list):return
                    if k == 10:
                        if (
                            tl_api.path_move_position(
                                p_list[k].x, p_list[k].y, p_list[k].z
                            )
                            == False
                        ):
                            return
                        tl_api.active_npc("Mysterious Controlling Device")
                        time.sleep(1)
                        end_time = time.time() + 60
                        while True:
                            # if tl_api.is_game_disconnected():
                            #     return
                            time.sleep(2)
                            if tl_api.find_text(
                                "Speak with Benny and then escape"
                            ):
                                return
                            current_time = time.time()  # 获取当前时间
                            if current_time >= end_time:  # 检查是否达到结束时间
                                print("已达到固定时间，退出循环。")
                                return  # 跳出循环
                current_time = time.time()  # 获取当前时间
                if current_time >= end_time:  # 检查是否达到结束时间
                    print("已达到固定时间，退出循环。")
                    return  # 跳出循环
    
    if n == 4:
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Canina Village":
            tl_api.teleport("Canina Village")
            return
        if not move(-108980.4609375, 484450.0625, -32975.5898):
            return
        tl_api.active_npc("Gideon")
        time.sleep(0.1)
        tl_api.clear_animation("f")

    if n == 5:
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Canina Village":
            tl_api.teleport("Canina Village")
        if not move(-112593.21875, 483159.875, -33166.601):
            return
        tl_api.active_npc("Benny")
        time.sleep(0.1)
        tl_api.clear_animation("f")
