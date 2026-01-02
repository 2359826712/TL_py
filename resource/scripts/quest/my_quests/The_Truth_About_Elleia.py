import os
import time

from tlapi import TLApi

QUESTPATH = f'{os.getcwd()}\\resource'

def execute_tasks(quest_number, tl_api: TLApi):
    def join_map():
        if not tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 in ("Hidden Hall", "Sanctuary Oasis"):
            tl_api.teleport("Sanctuary Oasis")
            return
        point = [
            [-129753.0, 568292.0625, -41560.0234375],
            [-130332.7890625, 565834.8125, -41566.359375],  # 1 钩子
            [-130434.484375, 564651.0, -40555.98046875],  # 2 钩子
            [-129489.890625, 563251.3125, -39317.76953125],  # 3 交互
        ]
        a = tl_api.format_point(point)
        b = tl_api.get_nearest_point(a)
        for k in range(b, len(a)):
            if k == 0:
                if not tl_api.path_move_position(a[k].x, a[k].y, a[k].z): return
            else:
                if not tl_api.move_position(a[k].x, a[k].y, a[k].z): return
            if k == 1:
                time.sleep(0.5)
                tl_api.use_grap_ring("Piton", 0)
                return
            elif k == 2:
                time.sleep(0.5)
                tl_api.use_grap_ring("Piton", 1)
                return
            elif k == 3:
                time.sleep(0.5)
                tl_api.active_npc("Teleport Magic Circle")
                time.sleep(0.5)
                tl_api.clear_animation()
        return
    if tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
        tl_api.clear_animation('f',esc=False)
        return

    if quest_number == 1:
        if tl_api.in_dungeon():
            tl_api.teleport("B")
            return
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Sanctuary Oasis":
            tl_api.teleport("Sanctuary Oasis")
            return
        if not tl_api.path_move_position(-129346.40625, 567633.625, -41566.67578125):
            return
        time.sleep(0.5)
        tl_api.active_npc("Ollis")
        time.sleep(1)
        tl_api.clear_animation('f',esc=False)
    if quest_number == 2:
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Sanctuary Oasis":
            tl_api.teleport("Sanctuary Oasis")
            return
        if not tl_api.path_move_position(-128764.15625, 566830.3125, -41566.67578125):
            return
        time.sleep(0.5)
        tl_api.active_npc("Elleia's Letter")
        time.sleep(0.5)
        tl_api.clear_animation(esc=False)
    if quest_number == 3:
        if not tl_api.in_dungeon():
            join_map()
            return
        
    if quest_number == 4:
        if not tl_api.in_dungeon():
            join_map()
            return
        point = [-98867.8125, 533230.375, -27576.44921875]
        if not tl_api.path_move_position(*point):
            return
        time.sleep(0.5)
        tl_api.active_npc("Elleia")
        time.sleep(1)
        tl_api.clear_animation('f')
        
    if quest_number == 5:
        if not tl_api.in_dungeon():
            join_map()
            return
        point = [-98867.8125, 533230.375, -27576.44921875]
        if not tl_api.path_move_position(*point):
            return

        monster = tl_api.get_sorted_list(["Risieth"])
        if monster:
            tl_api.attack_target(monster[0])
