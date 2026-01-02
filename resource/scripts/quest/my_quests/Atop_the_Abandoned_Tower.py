import os
import time

from tlapi import TLApi

QUESTPATH = f'{os.getcwd()}\\resource'


def execute_tasks(quest_number, tl_api: TLApi):
    # 区域传送
    if not tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 in ("Abandoned Tower", "Daybreak Shore"):
        tl_api.teleport("Daybreak Shore")
        return

    # 进入副本
    def enter_dungeon():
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
            [-48302, 575398, -45976],  # 15 钩子
            [-49075, 576448, -43965],
            [-48792, 576739, -44060],
            [-49398, 577690, -43463],
            [-50718, 578440, -42617],
            [-53016, 578357, -41721],
            [-52804, 577253, -41670],  # 21 交互
        ]
        fly_point = [
            [-58619, 595725, -50891],
        ]
        a = tl_api.format_point(point)
        b = tl_api.get_nearest_point(a)
        for k in range(b, len(a)):
            if not tl_api.move_position(a[k].x, a[k].y, a[k].z, distance=100): return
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
                time.sleep(1)
                tl_api.use_grap_ring("Piton", 1)
                time.sleep(0.1)
                return
            elif k == 21:
                time.sleep(0.5)
                # active_npc("Pedestal of the Covenant", -200)
                if quest_number == 5:
                    tl_api.active_npc("Demon Summoning Scroll", z=300, active=True)
                    time.sleep(0.5)
                else:
                    tl_api.active_npc("Pedestal of the Covenant", z=200, active=True)
                    time.sleep(0.5)
                    tl_api.clear_chat(5)

    if tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
        tl_api.clear_animation()
        return

    if quest_number == 1:
        # 判断是否在副本
        if not tl_api.in_dungeon():
            enter_dungeon()
            return

    if quest_number == 2:
        # 判断是否在副本
        if not tl_api.in_dungeon():
            enter_dungeon()
            return
        tl_api.active_npc("Shadowmancers' Book", active=True, z=200)
        time.sleep(0.5)

    if quest_number == 3:
        ui_list3 = [
            "Ignite the first fire of the Altar",
            "Ignite the second fire of the Altar",
            "Ignite the third fire of the Altar",
            "Witness the Shadowmancer's ritual",
            "Reproduce the ritual in the Shadowmancers' Book",
        ]
        index = tl_api.serach_ui(ui_list3)
        # 判断是否在副本
        if not tl_api.in_dungeon():
            enter_dungeon()
            return
        if index == 3:
            time.sleep(1)
            return

        if index == 0:
            if tl_api.point_distance(-50388, 576823, -41670, n=3) > 500:
                tl_api.path_move_position(-50388, 576823, -41670)
                return
            time.sleep(1)
            tl_api.active_npc("Gurges Oil Jar", active=True, z=200)
            time.sleep(0.5)
            tl_api.clear_chat(5)
            return

        if index == 1:
            if tl_api.point_distance(-53190, 576015, -41670, n=3) > 500:
                tl_api.path_move_position(-53190, 576015, -41670)
                return
            time.sleep(1)
            tl_api.active_npc("Bloody Sword", active=True, z=200)
            time.sleep(0.5)
            tl_api.clear_chat(5)
            return

        if index == 2:
            if tl_api.point_distance(-51581, 577831, -41670, n=3) > 500:
                tl_api.path_move_position(-51581, 577831, -41670)
                return
            time.sleep(1)
            tl_api.active_npc("Deer Bone", active=True, z=200)
            time.sleep(0.5)
            tl_api.clear_chat(5)
            return
        if index == 4:
            if tl_api.point_distance(-51640, 576485, -41670, n=3) > 500:
                tl_api.path_move_position(-51640, 576485, -41670)
                return
            time.sleep(1)
            tl_api.active_npc("Altar", active=True, z=200)
            time.sleep(0.5)
            tl_api.clear_chat(5)
            return

    if quest_number == 4:
        ui_list4=[
            "Witness the Shadowmancer's ritual",
            "Investigate the Charred Body",
        ]
        index=tl_api.serach_ui(ui_list4)
        # 判断是否在副本
        if not tl_api.in_dungeon():
            enter_dungeon()
            return
        if index == 0:
            time.sleep(1)
            return

        if index == 1:
            if tl_api.point_distance(-51197, 575541, -41670, n=3) > 500:
                tl_api.path_move_position(-51197, 575541, -41670)
                return
            time.sleep(2)
            tl_api.active_npc("Charred Body", z=300, active=True)
            time.sleep(0.5)
            tl_api.clear_chat(5)
    if quest_number == 5:
        if abs(tl_api.af_api.api_GetLocalPlayer().m_z)>abs(-41670):
            enter_dungeon()
            return
        tl_api.move_position(-52804, 577253, -41670,distance=100)
        tl_api.active_npc("Pedestal of the Covenant", z=200, active=True)
        time.sleep(0.5)
        tl_api.clear_chat(7)
