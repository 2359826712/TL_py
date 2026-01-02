import time

from tlapi import TLApi


def execute_tasks(n, tl_api: TLApi):
    if tl_api.af_api.api_GetLocalPlayer().m_isAnimation: tl_api.clear_animation("f")
    def move(x, y, z):
        if tl_api.get_point_distance(tl_api.af_api.api_GetLocalPlayer().m_x, tl_api.af_api.api_GetLocalPlayer().m_y,
                                     tl_api.af_api.api_GetLocalPlayer().m_z, x, y, z) > 200:
            if not tl_api.path_move_position(x, y, z): return
            time.sleep(0.1)
        return True

    if n == 1:
        if tl_api.point_distance(-31767.5234375, 510762.90625, -31640.33984375) < 100:
            if tl_api.move_position(-31767.5234375, 510762.90625, -31640.33984375) == False: return
            f_list = [
                [-33450.9765625, 510534.375, -31855.294921875],
                [-36380.59375, 510137.34375, -32903.20703125],
            ]
            tl_api.fly_moving(f_list)
            time.sleep(1)
            if not move(-37056.921875,508212.84375,-33912.91015625): return
            return
        else:
            li1 = tl_api.get_sorted_list("Key Pouch")
            if li1 and tl_api.target_distance(li1[0]) < 10:
                fly_point = [
                    [-37025.2265625, 509706.09375, -33851.921875]
                ]
                tl_api.fly_moving(fly_point)
                if tl_api.path_move_position(-37056.921875, 508212.84375, -33912.91015625) == False: return
                tl_api.active_npc("Drunk Akidu Orc Soldier")
                time.sleep(1)
                tl_api.clear_animation("f")
            else:
                tl_api.teleport("Akidu Valley")
                time.sleep(1)
                tl_api.click_keyboard("f")
                position = [
                    [-37685.7578125, 492745.4375, -35360.796875],
                    [-36938.2109375, 504491.84375, -33926.55078125],
                    [-37056.921875, 508212.84375, -33912.91015625]
                ]
                position = tl_api.format_point(position)
                for k in range(0, len(position)):
                    if tl_api.path_move_position(position[k].x, position[k].y, position[k].z) == False: return
                # move({'x' :-37056.921875, 'y' :508212.84375, 'z' :-33912.91015625})
                tl_api.active_npc("Drunk Akidu Orc Soldier")
                time.sleep(1)
                tl_api.clear_animation("f")

    if n == 2:
        li1 = tl_api.get_sorted_list("Drunk Akidu Orc Soldier")
        if li1 and tl_api.target_distance(li1[0]) < 10:
            position = [
                [-37056.921875, 508212.84375, -33912.91015625],
                [-36938.2109375, 504491.84375, -33926.55078125],
                [-37685.7578125, 492745.4375, -35360.796875],
            ]
            position = tl_api.format_point(position)
            for k in range(0, len(position)):
                if tl_api.path_move_position(position[k].x, position[k].y, position[k].z) == False: return
            if not move(-52208.8515625,500169.65625,-35366.57): return
            tl_api.active_npc("Orc Building")
            time.sleep(0.1)
            tl_api.clear_chat(5)
            tl_api.clear_animation("f")
            return
        
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Akidu Valley":
            tl_api.teleport("Akidu Valley")
            time.sleep(1)
            return
        # tl_api.click_keyboard("f")
        point = [-52208.8515625, 500169.65625, -35366.57031]
        if tl_api.point_distance(*point, n=3) > 200:
            if not tl_api.path_move_position(*point): return
        # if not move(-52208.8515625,500169.65625, -35366.57031): return
        tl_api.active_npc("Orc Building")
        time.sleep(0.1)
        tl_api.clear_chat(5)
        tl_api.clear_animation("f")
