import time

from tlapi import TLApi


def execute_tasks(n, tl_api: TLApi):
    def move(x, y, z, n=2):
        if (tl_api.point_distance(x, y, z, n=1) > 200):
            if n != 2:
                if not tl_api.move_position(x, y, z):
                    return False
                time.sleep(0.1)
            else:
                if not tl_api.path_move_position(x, y, z):
                    return False
                time.sleep(0.1)
        return True
    
    def go_to_light_house():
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
                    if not move(a[v].x, a[v].y, a[v].z):return False
                if v == 2:
                    if not move(a[v].x, a[v].y, a[v].z):return False
                    time.sleep(1)
                    if not tl_api.use_grap_ring("Grappling Ring", 0):
                        tl_api.teleport("Windhill Shores")
                    return False
                if v == 3:
                    if not move(a[v].x, a[v].y, a[v].z, n=3):return False
                    if not tl_api.use_grap_ring("Grappling Ring", 1):
                        tl_api.teleport("Windhill Shores")
                    return False
                if v == 4:
                    if not move(a[v].x, a[v].y, a[v].z, n=3):return False
                if v == 5:
                    if not move(a[v].x, a[v].y, a[v].z):return False
                    if not tl_api.use_grap_ring("Grappling Ring", 0):
                        tl_api.teleport("Windhill Shores")
                    return False  
                if v == 6:
                    if tl_api.af_api.api_GetLocalPlayer().m_z < -41600:
                        print("xia")
                        if not move(a[5].x, a[5].y, a[5].z, n=3):return False
                        if not tl_api.use_grap_ring("Grappling Ring", 0):
                            tl_api.teleport("Windhill Shores")
                        return False
                    if not move(a[v].x, a[v].y, a[v].z, n=3):return False
                    tl_api.active_npc("Lighthouse")
                    time.sleep(0.1)
                    tl_api.clear_chat(2)
                    tl_api.clear_animation("f")
            return False
        return True
    
    if tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
        tl_api.clear_animation("f")


    if n == 1:
        tl_api.click_keyboard("w")
        if not go_to_light_house(): return

    if n == 2:
        if not go_to_light_house(): return
        time.sleep(2)
        m_list = tl_api.get_sorted_list(["Cavalry Soldier","Search Squad Captain Neira"])
        if m_list:
            for k in m_list:
                tl_api.attack_target(k)

    if n == 3:
        if not go_to_light_house(): return
        position = {'x': -410830, 'y': 654243, 'z': -41430}
        if tl_api.get_point_distance(tl_api.af_api.api_GetLocalPlayer().m_x, tl_api.af_api.api_GetLocalPlayer().m_y, tl_api.af_api.api_GetLocalPlayer().m_z, position['x'], position['y'], position['z']) > 200:
            if tl_api.path_move_position(position['x'], position['y'], position['z']) == False: return
            return


        for i in range(5):
            time.sleep(1)
            tl_api.active_npc("Worn Research Paper",active=True,z=100)
            time.sleep(0.5)
            tl_api.clear_animation("f")
            if tl_api.GetTaskByID("Clues Left by Adriana",2):
                print("子任务完成")
                return
        tl_api.teleport("Windhill Shores")

    if n == 4:
        if not go_to_light_house(): return
        position = {'x' :-410227.40625, 'y' :653680.125, 'z' :-41430.62890625}
        if tl_api.get_point_distance(tl_api.af_api.api_GetLocalPlayer().m_x, tl_api.af_api.api_GetLocalPlayer().m_y, tl_api.af_api.api_GetLocalPlayer().m_z, position['x'], position['y'], position['z']) > 200:
            if tl_api.path_move_position(position['x'], position['y'], position['z']) == False: return
            return
        time.sleep(1)
        tl_api.active_npc("Faded Journal",active=True,z=100)
        time.sleep(0.5)
        tl_api.clear_animation("f")
