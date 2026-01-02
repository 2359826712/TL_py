import os
import time

from tlapi import TLApi

QUESTPATH = f'{os.getcwd()}\\resource'


def execute_tasks(quest_number, tl_api: TLApi):
    if quest_number == 1:
        # 传送区域
        if not tl_api.is_waypoint_open("The Raging Wilds"):
            tl_api.path_move_position(-179244, 517691, -38268)
            time.sleep(1)
            tl_api.active_npc("Waypoint")
            time.sleep(2)
            tl_api.clear_animation('esc')
            return
        else:
            if not tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 in ("The Raging Wilds"):
                tl_api.teleport("The Raging Wilds")
                return

        def desert_flower():
            snake_list = tl_api.get_sorted_list(["Violent Tentacle Desert Flower", "Tentacle Desert Flower"])
            if snake_list:
                if tl_api.target_distance(snake_list[0]) < 2:
                    return True
            return False

        def f_b_crimosa():
            Fully_Bloomed_Crimosa = tl_api.get_sorted_list(["Fully Bloomed Crimosa"])
            if Fully_Bloomed_Crimosa:
                if tl_api.target_distance(Fully_Bloomed_Crimosa[0]) < 4.5:
                    return True
            return False

        def crimosa():
            crimosa = tl_api.get_sorted_list(["Crimosa"])
            if crimosa:
                if tl_api.target_distance(crimosa[0]) < 2.5:
                    return True
            return False

        def have_crimosa():
            Fully_Bloomed_Crimosa = tl_api.get_sorted_list(["Crimosa"])
            if Fully_Bloomed_Crimosa:
                return True
            return False

        # 采集可采集目标
        Fully_Bloomed_Crimosa = tl_api.get_sorted_list(["Fully Bloomed Crimosa"])
        if Fully_Bloomed_Crimosa:
            tl_api.path_move_position(Fully_Bloomed_Crimosa[0].m_x, Fully_Bloomed_Crimosa[0].m_y, Fully_Bloomed_Crimosa[0].m_z, f_b_crimosa)
            time.sleep(1)
            print("可 以 采 集 目 标")
            tl_api.active_npc("Fully Bloomed Crimosa")
            time.sleep(5)
            return

        # 移动到不可采集目标,寻找最近怪物激活
        Crimosa = tl_api.get_sorted_list(["Crimosa"])
        if Crimosa:
            tl_api.path_move_position(Crimosa[0].m_x, Crimosa[0].m_y, Crimosa[0].m_z, crimosa)
            Flower = tl_api.get_sorted_list(["Violent Tentacle Desert Flower", "Tentacle Desert Flower"])
            if Flower:
                tl_api.path_move_position(Flower[0].m_x, Flower[0].m_y, Flower[0].m_z, desert_flower)
                tl_api.af_api.api_SelectObject(Flower[0].m_id)
                tl_api.click_keyboard("e")
                time.sleep(2)
                tl_api.path_move_position(Crimosa[0].m_x, Crimosa[0].m_y, Crimosa[0].m_z, f_b_crimosa)
                time.sleep(1)
                return
        else:
            print("附近没有任务采集物，回传送点")
            tl_api.teleport("The Raging Wilds", 1)
            time.sleep(2)
            point = [
                [-170333.96875, 523163.09375, -39160.484375],
                [-164159.703125, 523786.1875, -39075.07421875]
            ]
            a = tl_api.format_point(point)
            for k in range(len(a)):
                print(not tl_api.path_move_position(a[k].x, a[k].y, a[k].z, have_crimosa))
                if not tl_api.path_move_position(a[k].x, a[k].y, a[k].z, have_crimosa):
                    break
            Crimosalist = tl_api.get_sorted_list(["Crimosa"])
            if not Crimosalist:
                print("附近没有任务采集物，回传送点重新跑")
                return
            print("找到采集物")
            return
    if quest_number == 2:
        if not tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 in ("Moonlight Desert", "The Raging Wilds"):
            tl_api.teleport("Moonlight Desert")
            time.sleep(1)
            return

        tl_api.path_move_position(-168507, 551860, -41307)
        time.sleep(1)
        tl_api.active_npc("Grudran")
        time.sleep(1)
        tl_api.clear_animation('f',esc=False)
