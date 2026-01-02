import time

from tlapi import TLApi


def execute_tasks(n, tl_api: TLApi):
    def move(x, y, z):
        if (
            tl_api.get_point_distance(
                tl_api.af_api.api_GetLocalPlayer().m_x,
                tl_api.af_api.api_GetLocalPlayer().m_y,
                tl_api.af_api.api_GetLocalPlayer().m_z,
                x,
                y,
                z,
                1,
            )
            > 100
        ):
            if not tl_api.path_move_position(x, y, z):
                return False
            time.sleep(0.1)
        return True
    

    def to_position():
        position = [
            [-68868.8984375, 491795.78125, -37530.64453125],
            [-48828.33984375, 491512.15625, -36226.61328125],
            [-42530.875, 491666.3125, -35366.11328125],
            [-34254.7109375, 499030.1875, -34189.05078125],
            # [-83977.578125, 491925.4375, -36880.43359375], # 0
            # [-81731.1796875, 491537.34375, -36942.37109375], # 1
            # [-77461.3984375, 490831.875, -36913.5078125], # 2
            # [-74133.171875, 490758.09375, -36767.6015625], # 3
            # [-70706.828125, 490927.375, -36982.37109375], # 4
            # [-67514.6640625, 493619.375, -37652.32421875], # 5
            # [-65295.9375, 496379.875, -37654.78515625], # 6
            # [-63434.42578125, 499970.875, -36700.46875], # 7
            # [-60976.2109375, 501473.15625, -36445.30859375], # 8
            # [-57629.015625, 498499.9375, -36254.43359375], # 9
            # [-55858.953125, 496569.09375, -36259.90234375], # 10
            # [-52710.8125, 494309.09375, -36260.56640625], # 11
            # [-49030.359375, 492308.75, -36260.6015625], # 12
            # [-47469.78125, 494365.375, -35399.55078125], # 13
            # [-45588.30078125, 491420.1875, -35365.953125], # 14
            # [-42428.85546875, 491650.4375, -35362.33984375], # 15
            # [-38783.1171875, 492637.375, -35394.16796875], # 16
            # [-34742.02734375, 493888.90625, -35498.96484375], # 17
            # [-31647.53125, 496495.0625, -35461.828125], # 18
            # [-32805.83984375, 499026.4375, -34139.3359375], # 19
            # [-34399.23046875, 499429.0625, -34183.81640625], # 20
            [-37159.23046875, 504442.25, -33927.234375],  # 21
        ]
        position = tl_api.format_point(position)
        a = tl_api.get_nearest_point(position)
        for k in range(a, len(position)):
            if not tl_api.path_move_position(position[k].x, position[k].y, position[k].z):
                return

    if n == 1:
        if tl_api.af_api.api_GetLocalPlayer().m_z < -39000:
            return
        
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 not in (
            "Akidu Valley",
            "Canina Village",
        ):
            tl_api.teleport("Akidu Valley")
            return
        li1 = tl_api.get_sorted_list("Benny's Bag")
        if li1 and tl_api.target_distance(li1[0]) < 450 and tl_api.af_api.api_GetLocalPlayer().m_z > -39000:
            position = [
                [-37769.15625, 506019.3125, -33913.74609375], # 0
                [-38784.6796875, 508423.1875, -33910.18359375], # 1
                [-40160.7265625, 511000.40625, -33877.8046875], # 2
                [-41727.2109375, 513145.03125, -33963.8203125], # 3
                [-42971.140625, 514396.75, -33961.296875], # 4
                [-43027.28125, 514516.875, -33961.48046875] # 5
            ]
            position = tl_api.format_point(position)
            a = tl_api.get_nearest_point(position, m=3)
            for k in range(a, len(position)):
                if not tl_api.move_position(position[k].x, position[k].y, position[k].z):
                    return
                if k == 5:
                    tl_api.active_npc("Benny's Bag")
                    time.sleep(0.5)
                    tl_api.clear_chat(5)
        else:
            tl_api.teleport("Akidu Valley")
            to_position()
            position = [
                [-37769.15625, 506019.3125, -33913.74609375], # 0
                [-38784.6796875, 508423.1875, -33910.18359375], # 1
                [-40160.7265625, 511000.40625, -33877.8046875], # 2
                [-41727.2109375, 513145.03125, -33963.8203125], # 3
                [-42971.140625, 514396.75, -33961.296875], # 4
                [-43027.28125, 514516.875, -33961.48046875] # 5
            ]
            position = tl_api.format_point(position)
            a = tl_api.get_nearest_point(position, m=3)
            for k in range(a, len(position)):
                if not tl_api.move_position(position[k].x, position[k].y, position[k].z):
                    return
                if k == 5:
                    tl_api.active_npc("Benny's Bag")
                    time.sleep(0.5)
                    tl_api.clear_chat(5)

    if n == 2:
        li1 = tl_api.get_sorted_list("Drunk Akidu Orc Soldier")
        if li1 and tl_api.target_distance(li1[0]) < 100:
            if not move(-37056.921875, 508212.84375, -33912.91015625):
                return
            tl_api.active_npc("Drunk Akidu Orc Soldier")
            time.sleep(1)
            tl_api.clear_animation("f")
        else:
            if tl_api.af_api.api_GetLocalPlayer().m_z < -39000:
                tl_api.teleport("Akidu Valley")
                return
            to_position()
            if not move(-37056.921875, 508212.84375, -33912.91015625):
                return

    if n == 3:
        if (
            tl_api.point_distance(-36938.2109375, 504491.84375, -33926.55078125) > 300
            or tl_api.af_api.api_GetLocalPlayer().m_z < -39000
        ):
            if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Akidu Valley":
                tl_api.teleport("Akidu Valley")
                return
            to_position()
            return
        else:
            if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Akidu Valley":
                tl_api.teleport("Akidu Valley")
                return
            to_position()
            if not move(-37159.23046875, 504442.25, -33927.234375):return
            if not tl_api.use_grap_ring("Piton", 0):return
            time.sleep(1)
            if tl_api.af_api.api_GetLocalPlayer().m_z < -33300 and tl_api.point_distance(-36965.8671875, 506839.34375, -33904.60546875, n=3) > 600:
                return 
            def jump_move(x,y,z,num):
                for k in range(num):
                    if tl_api.point_distance(x,y,z, n=3) <= 200:
                        print("到点")
                        break
                    tl_api.click_keyboard("w", 1)
                    time.sleep(0.05)
                    tl_api.click_keyboard("space")
                    tl_api.click_keyboard("w", 2)
                    time.sleep(0.05)
                time.sleep(1)

            p_list = [
                [-36560.6875, 504735.84375, -33097.9453125],
                [-36445.0703125, 505102.65625, -32926.453125],
                [-36764.59375, 505541.4375, -32782.34765625],
                [-36878.3515625, 506370.65625, -32489.236328125],
                [-36965.8671875, 506839.34375, -33904.60546875],

            ]
            for k, point in enumerate(p_list):

                if not tl_api.move_position(*point): return
                if k == 0:
                    tl_api.af_api.api_FacingCoordinates(-36370.09375, 505121.71875, -32919.34765625)
                    time.sleep(0.5)
                    jump_move(-36370.09375, 505121.71875, -32919.34765625,1)
                if k == 1:
                    tl_api.af_api.api_FacingCoordinates(-36764.59375, 505541.4375, -32782.34765625)
                    time.sleep(0.5)
                    jump_move(-36764.59375, 505541.4375, -32782.34765625,1)
                if k == 2:
                    tl_api.af_api.api_FacingCoordinates(-36878.3515625, 506370.65625, -32489.236328125)
                    jump_move(-36878.3515625, 506370.65625, -32489.236328125,4)

            for k in range(5):
                if tl_api.point_distance(*p_list[4], n=3) > 200:
                    tl_api.move_position(*p_list[4])
                tl_api.active_npc("Benny's Journal", z=200)
                time.sleep(1)
                if tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
                    break
                
            tl_api.clear_animation("f")

    if n == 4:
        # 判断任务坐标
        def check_palyer_z():
            my_z = abs(tl_api.af_api.api_GetLocalPlayer().m_z)
            if my_z < 32000:
                print("up")
                return "up"
            if my_z > 32000 and my_z < 34000:
                print("middle")
                return "middle"
            if my_z > 39000:
                return "down"
            
        def get_cast_id():
            for k in range(20):
                if tl_api.af_api.api_GetLocalPlayer().m_castID:
                    return True
                time.sleep(0.1)
            print("交互失败，等下次交互")
            return False

        def get_key():
            mos = tl_api.get_sorted_list(["Orc Shadowmancer", "Orc Spearmaster"])
            if mos and tl_api.target_distance(mos[0]) < 10:
                tl_api.attack_target(mos[0])
            if (
                tl_api.path_move_position(-37025.2265625, 509706.09375, -33851.921875)
                == False
            ):
                return
            time.sleep(0.1)
            tl_api.active_npc("Drawbridge Lever")
            if not get_cast_id():
                return
            time.sleep(3)
            if tl_api.move_position(-34412.875, 511249.625, -33622.29296875) == False:
                return
            time.sleep(2)
            tl_api.use_grap_ring("Upward Piton", 0)
            f_list = [
                # [-31229.171875, 510963.71875, -31420.658203125],
                [-30748.05859375, 511360.1875, -31436.271484375]
            ]
            tl_api.fly_moving(f_list)
            time.sleep(1)
            tl_api.click_keyboard("s")
            if not tl_api.move_position(-31229.171875, 510963.71875, -31420.658203125):
                return
            time.sleep(0.5)
            tl_api.active_npc("Key Pouch")
            time.sleep(0.5)
            tl_api.clear_chat(2)

        # 判断在不在上一步洞里
        benny = tl_api.get_sorted_list("Benny's Journal")
        if benny and tl_api.target_distance(benny[0]) < 5:
            print("在上一步洞里..")
            time.sleep(1)
            tl_api.use_grap_ring("Piton", 0)
            time.sleep(1.5)
            point = [-38085.09765625, 506519.71875, -33913.46484375]
            tl_api.move_position(*point)

            get_key()
            return
        print("不在上一步附近")

        # 判断在不在目标附近
        keys = tl_api.get_sorted_list("Key Pouch")
        if keys and abs(tl_api.af_api.api_GetLocalPlayer().m_z) < 32000 and tl_api.target_distance(keys[0]) < 20:
            move(-31285.6640625, 510894.125, -31417.904296875)
            tl_api.active_npc("Key Pouch")
            time.sleep(0.5)
            tl_api.clear_chat(2)
            return

        # 判断在不在范围,
        lever_point = [-37025.2265625, 509706.09375, -33851.921875]
        if tl_api.point_distance(*lever_point, n=3) > 10000:
            tl_api.teleport("Akidu Valley")
            to_position()
            return
        
        # 判断在不在机关,
        if tl_api.point_distance(*lever_point, n=3) > 200:
            tl_api.path_move_position(*lever_point)
            return
        
        get_key()
