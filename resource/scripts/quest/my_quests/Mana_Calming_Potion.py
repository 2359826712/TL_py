import time

from tlapi import TLApi


def execute_tasks(n, tl_api: TLApi):
    def move(x, y, z):
        if tl_api.get_point_distance(tl_api.af_api.api_GetLocalPlayer().m_x, tl_api.af_api.api_GetLocalPlayer().m_y,
                                     tl_api.af_api.api_GetLocalPlayer().m_z, x, y, z) > 200:
            if not tl_api.path_move_position(x, y, z): return False
            time.sleep(0.1)
        return True

    def KastletonInfirmary():
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Kastleton Infirmary":
            if tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
                tl_api.clear_animation("f")
                return
            if not tl_api.path_move_position(-464988.46875, 565209.875, -50023.0625): return False
            point = [
                [-465017.09375, 563206.8125, -50016.60546875],
                [-466377.6875, 562970.0625, -50016.60546875],
                [-466402.8125, 562538.4375, -50007.8828125],
                [-465162.21875, 562547.625, -49811.9765625],
                [-465164, 562054, -49636],
            ]
            point = tl_api.format_point(point)
            for k in range(0, len(point)):
                print(k)
                if not tl_api.move_position(point[k].x, point[k].y, point[k].z): return False
            if not move(-465164, 562054, -49636): return False
            time.sleep(0.1)
            tl_api.active_npc("Kastleton Infirmary",active=True)
            time.sleep(2)
            tl_api.clear_animation("f")
            if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Kastleton Infirmary":
                return False
        return True

    if n == 1:
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Kastleton":
            tl_api.teleport("Kastleton")
            return
        if not KastletonInfirmary():return

    if n == 2:
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 not in ("Kastleton", "Kastleton Infirmary"):
            tl_api.teleport("Kastleton")
            return
        if not KastletonInfirmary():return
        tl_api.clear_animation("esc")
        point = [-465007.125, 561474.5, -49637.1953125]
        if tl_api.point_distance(point[0],point[1], point[2]) > 200:
            if tl_api.path_move_position(point[0],point[1], point[2]) == False: return
            return

        time.sleep(0.1)
        tl_api.active_npc("Martinay")
        time.sleep(0.1)
        tl_api.clear_animation("f")
        time.sleep(15)

    if n == 3:
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 not in ("Kastleton", "Kastleton Infirmary"):
            tl_api.teleport("Kastleton")
            return
        if not KastletonInfirmary():return
        tl_api.clear_animation("esc")
        point = [-465007.125, 561474.5, -49637.1953125]
        if tl_api.point_distance(point[0],point[1], point[2]) > 200:
            if tl_api.path_move_position(point[0],point[1], point[2]) == False: return
            return
 
        # if tl_api.find_text("Thanks for the Mana", 1):
        #     tl_api.clear_chat(2)
        #     return
        if tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
            tl_api.clear_animation("f")
            return
        tl_api.active_npc("Mana Calming Potion", z=200)
        time.sleep(2)
        tl_api.clear_chat(3)

    if n == 4:
        if tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
            tl_api.clear_animation("f")
            return
        
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 not in ("Kastleton", "Kastleton Infirmary"):
            tl_api.teleport("Kastleton")
            return
        if not KastletonInfirmary():return
        tl_api.clear_animation("esc")
        point = [-465007.125, 561474.5, -49637.1953125]
        if tl_api.point_distance(point[0],point[1], point[2]) > 200:
            if tl_api.path_move_position(point[0],point[1], point[2]) == False: return
            return
        time.sleep(0.1)
        tl_api.active_npc("Martinay")
        time.sleep(0.1)
        tl_api.clear_animation("f")

    if n == 5:
        tl_api.exit_dungeon()
        # if not KastletonInfirmary():return
        # tl_api.teleport("Windhill Shores")
