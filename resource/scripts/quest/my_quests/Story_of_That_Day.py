import os
import time

from tlapi import TLApi

QUESTPATH = f'{os.getcwd()}\\resource'


def execute_tasks(quest_number, tl_api: TLApi):
    def goto_dungeon():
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
                tl_api.clear_animation("esc",esc=False)
        return
    if not tl_api.in_dungeon():
        goto_dungeon()
        return
    if quest_number == 1:
        if not tl_api.move_position(-98965.1171875, 533273.5625, -27576.662109375): return
        time.sleep(0.5)
        tl_api.active_npc("Incinerated Risieth", z=200)
        time.sleep(0.5)
        tl_api.clear_chat(3)
    if quest_number == 2:
        if not tl_api.move_position(-99705.9140625, 533050.75, -27558.345703125): return
        time.sleep(0.5)
        tl_api.active_npc("Infinity Wheel", z=200)
        time.sleep(0.5)
        tl_api.clear_animation('esc',esc=False)
