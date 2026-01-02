import os
import time

from tlapi import TLApi

QUESTPATH = f'{os.getcwd()}\\resource'


def execute_tasks(quest_number, tl_api: TLApi):
    if not tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 in ("Sanctuary Oasis"):
        tl_api.teleport("Sanctuary Oasis")
        return
    if quest_number == 1:
        tl_api.path_move_position(-129611.890625, 566756.5625, -41666.60546875)
        time.sleep(0.5)
        tl_api.active_npc("Elleia")
        time.sleep(1)
        tl_api.clear_animation('f',esc=False)
    if quest_number == 2:
        tl_api.path_move_position(-138929, 570607, -40454)
        time.sleep(0.5)
        tl_api.active_npc("Omid")
        time.sleep(1)
        tl_api.clear_animation('f',esc=False)
    if quest_number == 3:
        point = [
            [-132505, 578822, -41760],
            [-137420, 579012, -41775],
            [-138240, 578417, -41782],
            [-143108, 579761, -40980],  # 3 钩子
            [-142207, 580830, -39356],  # 4 飞
            [-143358, 579036, -39967],  # 5 交互
        ]
        fly_point = [
            [-143358, 579036, -39967]
        ]
        a = tl_api.format_point(point)
        b = tl_api.get_nearest_point(a)
        for k in range(b, len(a)):
            if not tl_api.move_position(a[k].x, a[k].y, a[k].z): return
            if k == 3:
                time.sleep(0.5)
                tl_api.use_grap_ring("Piton", 0)
            elif k == 4:
                time.sleep(0.5)
                tl_api.fly_moving(fly_point)
            elif k == 5:
                time.sleep(0.5)
                tl_api.active_npc("Rayton",z=200)
                time.sleep(1)
                tl_api.clear_animation('f', esc=False)
    if quest_number == 4:
        waypoint = tl_api.get_sorted_list("Waypoint")
        if tl_api.point_distance(waypoint[0].m_x, waypoint[0].m_y, waypoint[0].m_z) > 2000:
            tl_api.teleport("Sanctuary Oasis")
            return
        tl_api.path_move_position(-137733, 582757, -41146)
        time.sleep(0.5)
        tl_api.active_npc("Lukas")
        time.sleep(1)
        tl_api.clear_animation('f',esc=False)
        time.sleep(2)
