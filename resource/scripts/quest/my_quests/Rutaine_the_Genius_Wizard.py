# -*- coding: utf-8 -*-
import time


def execute_tasks(quest_number, tl_api):
    if quest_number == 1:
        def active_waypoint():
            point=[
                [-317514.46875, 532710.625, -48330.5625],
                [-308145.96875, 516119.0625, -48364.38671875]
            ]
            a = tl_api.format_point(point)
            index = tl_api.get_nearest_point(a)
            for k in range(index, len(a)):
                tl_api.path_move_position(a[k].x, a[k].y, a[k].z)
            # tl_api.path_move_position(-308145.96875, 516119.0625, -48364.38671875)
            tl_api.active_npc('Waypoint')
            time.sleep(1.5)
            tl_api.clear_animation("esc")
        if tl_api.af_api.api_GetLocalPlayer():
            # 传送点是否开启
            if tl_api.is_waypoint_open("Carmine Forest") == False:
                # 如果在哪些地图，可以不用传送，直接跑
                if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 in ("Urstella Fields", "Starlight Observatory Ruins", "Carmine Forest"):
                    active_waypoint()
                    return
                tl_api.teleport("Starlight Observatory Ruins")  # 传送最近的传送点
                time.sleep(1)
                return
            if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Carmine Forest":
                tl_api.teleport("Carmine Forest")
                return
            target = tl_api.get_sorted_list("Rutaine")
            if len(target) <= 0 or tl_api.target_distance(target[0]) > 3:
                tl_api.path_move_position(-303037.75, 514351.46875, -47225.9765625, None)
                time.sleep(0.5)
            tl_api.active_npc("Rutaine")
            tl_api.clear_chat(2)
            time.sleep(0.5)
            tl_api.clear_animation("f")
        pass