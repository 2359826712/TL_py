import time
from tlapi import TLApi


def execute_tasks(n, tl_api: TLApi):
    # tl_api.click_keyboard("w")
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
    
    def lighthouse():
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Windhill Shores":
            return True
        return False

    def ornate_book():
        if tl_api.find_png("other\\Investigate.bmp"):
            return True
        return False


    def go_to_light_house():
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 not in ("Windhill Shores", "Spiral Cliff Lighthouse 1F", "Spiral Cliff Lighthouse 2F"):
            tl_api.teleport("Windhill Shores")
            return False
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
                print(3)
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
        return True

    point = [
        [-410902.28125, 653414.375, -40475.234375],
    ]
    if not tl_api.in_dungeon():
        go_to_light_house()
        return
    if n == 1:
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 == "Spiral Cliff Lighthouse 1F":
            tl_api.list_move(point)
        tl_api.active_npc("Wrought Iron Chest")
        time.sleep(1)
        tl_api.clear_animation("f")

    if n == 2:
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 == "Spiral Cliff Lighthouse 1F":
            tl_api.list_move(point)
        position = {'x': -411077, 'y': 653557, 'z': -40475}
        if tl_api.get_point_distance(tl_api.af_api.api_GetLocalPlayer().m_x, tl_api.af_api.api_GetLocalPlayer().m_y, tl_api.af_api.api_GetLocalPlayer().m_z, position['x'], position['y'], position['z']) > 200:
            if tl_api.path_move_position(position['x'], position['y'], position['z']) == False: return
            return

        time.sleep(0.2)
        li1 = tl_api.get_sorted_list("Ornate Book")
        if li1:
            tl_api.af_api.api_FacingCoordinates(li1[0].m_x, li1[0].m_y, li1[0].m_z + 200)
            tl_api.af_api.api_SelectObject(li1[0].m_id)
            time.sleep(1)
            tl_api.click_keyboard("f")
        time.sleep(0.5)
        tl_api.clear_chat(4)
        time.sleep(1)

    if n == 3:
        tl_api.set_window_topmost(tl_api.game_hwnd)
        if ornate_book():
            tl_api.mouse_down_up(789, 429, click_sleep=2)
            time.sleep(3)
            tl_api.mouse_down_up(819, 486,  click_sleep=2)
            time.sleep(3)
            if tl_api.find_png("other\\Investigate.bmp"):
                tl_api.click_keyboard("esc")
        else:
            position = {'x': -411077, 'y': 653557, 'z': -40475}
            if tl_api.get_point_distance(tl_api.af_api.api_GetLocalPlayer().m_x, tl_api.af_api.api_GetLocalPlayer().m_y, tl_api.af_api.api_GetLocalPlayer().m_z, position['x'], position['y'], position['z']) > 200:
                if tl_api.path_move_position(position['x'], position['y'], position['z']) == False: return
                return
            time.sleep(0.2)
            li2 = tl_api.get_sorted_list("Ornate Book")
            if li2:
                tl_api.af_api.api_FacingCoordinates(li2[0].m_x, li2[0].m_y, li2[0].m_z)
            tl_api.active_npc("Ornate Book")
            time.sleep(0.5)
            tl_api.clear_chat(2)
            time.sleep(1)

    if n == 4:
        if tl_api.find_text("Investigate"):
            tl_api.click_keyboard("esc")
            time.sleep(1)
            return

        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 == "Spiral Cliff Lighthouse 1F":
            tl_api.list_move(point)
        if ornate_book():
            tl_api.click_keyboard("esc")
        position = {'x': -410940, 'y': 653337, 'z': -40475}
        if tl_api.get_point_distance(tl_api.af_api.api_GetLocalPlayer().m_x, tl_api.af_api.api_GetLocalPlayer().m_y, tl_api.af_api.api_GetLocalPlayer().m_z, position['x'], position['y'], position['z']) > 200:
            if tl_api.path_move_position(position['x'], position['y'], position['z']) == False: return
            return
        time.sleep(0.2)
        tl_api.active_npc("Wrought Iron Chest")
        time.sleep(3)

    if n == 5:
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 == "Spiral Cliff Lighthouse 1F":
            tl_api.list_move(point)
        if ornate_book():
            tl_api.click_keyboard("esc")
        position = {'x': -410940, 'y': 653337, 'z': -40475}
        if tl_api.get_point_distance(tl_api.af_api.api_GetLocalPlayer().m_x, tl_api.af_api.api_GetLocalPlayer().m_y, tl_api.af_api.api_GetLocalPlayer().m_z, position['x'], position['y'], position['z']) > 200:
            if tl_api.path_move_position(position['x'], position['y'], position['z']) == False: return
            return
        time.sleep(0.2)
        tl_api.active_npc("Wrought Iron Chest")
        time.sleep(3)
        tl_api.clear_animation("f")
