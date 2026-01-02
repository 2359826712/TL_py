import os
import time

from tlapi import TLApi

QUESTPATH = f'{os.getcwd()}\\resource'


def execute_tasks(quest_number, tl_api: TLApi):
    if quest_number == 1:
        if tl_api.find_text("Use the Magic Circle to go to Daybreak Shore"):
            if not tl_api.path_move_position(-156063.609375, 602664.4375, -43011.9375): return
            time.sleep(0.1)
            tl_api.active_npc("Teleport Magic Circle")
            tl_api.clear_animation("f", esc=False)

        if not tl_api.is_waypoint_open("Daybreak Shore"):
            if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 not in ("Daybreak Shore", "Sanctuary Oasis"):
                tl_api.teleport("B")
                if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 not in "Sanctuary Oasis":
                    tl_api.teleport("Sanctuary Oasis")
                return
            pointA = [
                [-90389, 596147, -42585],
                [-80950, 603892, -43973],  # 1 传送点
            ]
            a = tl_api.format_point(pointA)
            b = tl_api.get_nearest_point(a)
            for k in range(b, len(a)):
                tl_api.path_move_position(a[k].x, a[k].y, a[k].z)
                if k == 1:
                    time.sleep(2)
                    tl_api.active_npc("Waypoint")
                    time.sleep(2)
                    tl_api.clear_animation('esc',esc=False)
                    time.sleep(0.2)
            return
        if tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
            tl_api.clear_animation()
            return

        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Daybreak Shore":
            tl_api.teleport("Daybreak Shore")
            time.sleep(1)
            return

        point = [
            [-79799, 603818, -43982],
            [-78961, 603301, -43981],  # 1 飞
            [-58619, 595725, -50891],
            [-57076, 585786, -51124],
            [-44048, 579553, -51209],
            [-43292, 575539, -51209],
            [-44186, 575392, -51017],
            [-44315, 575966, -50847],
            [-44630, 575803, -50723],  # 8 跳
            [-45176, 575472, -50385],
            [-45141, 575218, -50401],  # 10 交互
        ]
        fly_point = [
            [-58619, 595725, -50891],
        ]
        a = tl_api.format_point(point)
        b = tl_api.get_nearest_point(a)
        for k in range(b, len(a)):
            if not tl_api.move_position(a[k].x, a[k].y, a[k].z,distance=100): return
            if k == 1:
                tl_api.fly_moving(fly_point)
            elif k == 8:
                tl_api.af_api.api_FacingCoordinates(a[k + 1].x, a[k + 1].y, a[k + 1].z)
                tl_api.click_keyboard("w", 1)
                tl_api.click_keyboard("space")
                time.sleep(0.8)
                tl_api.click_keyboard("w", 2)
            elif k == 10:
                time.sleep(0.5)
                tl_api.active_npc("Charred Body")
                time.sleep(1)
                # tl_api.clear_chat(6)
                tl_api.clear_animation("f", esc=False)
    if quest_number == 2:
        if tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
            tl_api.clear_animation()
            return
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Daybreak Shore":
            tl_api.teleport("Daybreak Shore")
            time.sleep(1)
            return
        point = [
            [-79799, 603818, -43982],
            [-78961, 603301, -43981],  # 1 飞
            [-58619, 595725, -50891],
            [-57076, 585786, -51124],
            [-44048, 579553, -51209],
            [-43292, 575539, -51209],
            [-44186, 575392, -51017],
            [-44315, 575966, -50847],
            [-44917, 575618, -50496],  # 8 跳
            [-44973, 575851, -50374],
            [-45078, 576671, -50028],
            [-45130.6328125, 575835.375, -49985.8671875],  # 11 跳
            [-45454.953125, 576066.25, -49611.88671875],
            [-45927, 575734, -49449],  # 13 钩子
            [-47182.8671875, 575340.875, -47203.88671875],  # 14 钩子
            [-48302, 575398, -45976],  # 15 交互
        ]
        fly_point = [
            [-58619, 595725, -50891],
        ]
        a = tl_api.format_point(point)
        b = tl_api.get_nearest_point(a)
        for k in range(b, len(a)):
            if not tl_api.move_position(a[k].x, a[k].y, a[k].z,distance=100): return
            if k == 1:
                tl_api.fly_moving(fly_point)
            elif k == 8 or k == 11:
                tl_api.af_api.api_FacingCoordinates(a[k + 1].x, a[k + 1].y, a[k + 1].z)
                time.sleep(0.5)
                tl_api.click_keyboard("w", 1)
                time.sleep(0.2)
                tl_api.click_keyboard("space")
                time.sleep(0.2)
                tl_api.click_keyboard("w", 2)
                time.sleep(0.5)
            elif k == 13:
                time.sleep(1)
                tl_api.use_grap_ring("Piton", 0)
                time.sleep(0.1)
                return
            elif k == 14:
                time.sleep(1)
                tl_api.use_grap_ring("Piton", 1)
                time.sleep(0.1)
                return
            elif k == 15:
                time.sleep(0.5)
                tl_api.active_npc("Burnt Parchment", active=True, z=200)
                time.sleep(0.5)
                tl_api.clear_animation(esc=False)
