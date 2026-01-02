import time
from tlapi import TLApi


def execute_tasks(n, tl_api: TLApi):
    if tl_api.af_api.api_GetLocalPlayer().m_isAnimation: tl_api.clear_animation("f")


    def go_to_light_house():
        def move_light(x, y, z, n=2):
            if (tl_api.point_distance(x, y, z, n=1) > 200):
                if n != 2:
                    if not tl_api.move_position(x, y, z):
                        return False
                if n == 2:
                    if not tl_api.path_move_position(x, y, z):
                        return False
                time.sleep(0.1)
            return True
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 not in ("Windhill Shores", "Spiral Cliff Lighthouse 1F", "Spiral Cliff Lighthouse 2F"):
            tl_api.teleport("Windhill Shores")
            return False
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Spiral Cliff Lighthouse 1F" and tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Spiral Cliff Lighthouse 2F":
            point = [
                [-415573.78125, 648439, -47135.0078125],
                [-416059.0625, 655455.5, -45673.703125],
                [-415543.9375, 653890.25, -44527.09765625],
                [-414380, 653077, -43597],
                [-412988.78125, 653476.375, -42680.70703125],
                [-412388.96875, 653019.4375, -42614.46875],
                [-411326, 652631, -41431]
            ]
            a = tl_api.format_point(point)
            b = tl_api.get_nearest_point(a, m=3)     
            for v in range(b, len(a)):
                print(v)
                if v in (0, 1):
                    if not move_light(a[v].x, a[v].y, a[v].z):return False
                if v == 2:
                    if not move_light(a[v].x, a[v].y, a[v].z):return False
                    time.sleep(1)
                    if not tl_api.use_grap_ring("Grappling Ring", 0):
                        tl_api.teleport("Windhill Shores")
                    return False
                if v == 3:
                    if not move_light(a[v].x, a[v].y, a[v].z, n=3):return False
                    if not tl_api.use_grap_ring("Grappling Ring", 1):
                        tl_api.teleport("Windhill Shores")
                    return False
                if v == 4:
                    if not move_light(a[v].x, a[v].y, a[v].z, n=3):return False
                if v == 5:
                    if not move_light(a[v].x, a[v].y, a[v].z):return False
                    if not tl_api.use_grap_ring("Grappling Ring", 0):
                        tl_api.teleport("Windhill Shores")
                    return False  
                if v == 6:
                    if tl_api.af_api.api_GetLocalPlayer().m_z < -41600:
                        print("xia")
                        if not move_light(a[5].x, a[5].y, a[5].z, n=3):return False
                        if not tl_api.use_grap_ring("Grappling Ring", 0):
                            tl_api.teleport("Windhill Shores")
                        return False
                    if not move_light(a[v].x, a[v].y, a[v].z, n=3):return False
                    tl_api.active_npc("Lighthouse")
                    time.sleep(0.1)
                    tl_api.clear_chat(2)
                    tl_api.clear_animation("f")
            return False
        return True
    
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
                return False
            if tl_api.point_distance(-465164, 562054, -49636,n=1)>100:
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
            tl_api.active_npc("Kastleton Infirmary")
            return False
            # time.sleep(1)
            # tl_api.clear_animation("f")
            # if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Kastleton Infirmary":
            #     return False
        return True

    point = [
        [-410444.6875, 653274.875, -41430.75390625],
        [-410902.28125, 653414.375, -40475.234375],
    ]

    if n == 1:
        if not go_to_light_house(): return
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 == "Spiral Cliff Lighthouse 1F":
            tl_api.list_move(point)
        tl_api.active_npc("Old Chair")
        time.sleep(0.5)
        tl_api.clear_animation("f")

    if n == 2:
        if not go_to_light_house(): return
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 == "Spiral Cliff Lighthouse 1F":
            tl_api.list_move(point)
        tl_api.active_npc("Infinity Wheel")
        time.sleep(0.1)
        tl_api.clear_animation("esc")

    if n == 3:
        tl_api.exit_dungeon()

    if n == 4:
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 not in ("Kastleton", "Kastleton Infirmary"):
            tl_api.teleport("Kastleton")
            return
        if not KastletonInfirmary():return
        # fs: widget:1de328dd270  rect:1122 , 229 , 333 , 21  text:Read Martinay's Letter
        if tl_api.find_text("Speak with Mina"):
            point = [-465007.125, 561474.5, -49637.1953125]
            if tl_api.point_distance(point[0],point[1], point[2]) > 200:
                if tl_api.path_move_position(point[0],point[1], point[2]) == False: return
                return
            time.sleep(0.1)
            tl_api.active_npc("Mina")
            time.sleep(0.1)
            tl_api.clear_animation("f")
        if tl_api.find_text("Read Martinay's Letter"):
            point = [-465007.125, 561474.5, -49637.1953125]
            if tl_api.point_distance(point[0],point[1], point[2]) > 200:
                if tl_api.path_move_position(point[0],point[1], point[2]) == False: return
                return
            time.sleep(0.1)
            potion = tl_api.get_sorted_list("Martinay's Letter")
            if potion:
                for k in potion:
                    tl_api.af_api.api_FacingCoordinates(potion[0].m_x, potion[0].m_y, potion[0].m_z - 200)
                    tl_api.af_api.api_SelectObject(potion[0].m_id)
                    time.sleep(0.2)
                    tl_api.click_keyboard("f")
            time.sleep(0.1)
            tl_api.clear_chat(4)
            tl_api.clear_animation("f")
            time.sleep(0.1)
        if tl_api.find_text("Speak with Mina again"):
            point = [-465007.125, 561474.5, -49637.1953125]
            if tl_api.point_distance(point[0],point[1], point[2]) > 200:
                if tl_api.path_move_position(point[0],point[1], point[2]) == False: return
                return
            time.sleep(0.1)
            tl_api.active_npc("Mina")
            time.sleep(0.1)
            tl_api.clear_animation("f")

    if n == 5:
        tl_api.exit_dungeon()
        # if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 not in "Kastleton":
        #     tl_api.teleport("Kastleton")
        #     return
