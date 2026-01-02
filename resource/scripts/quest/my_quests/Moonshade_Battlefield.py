import math
import time

from tlapi import TLApi


def execute_tasks(n, tl_api: TLApi):
    # 剧情处理
    if tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
        tl_api.clear_animation("f")
        return

    # 获取npc攻击目标
    def get_npc_target(target_id=None):
        if not target_id:
            return False
        for target in tl_api.af_api.api_getRangeActors():
            if target.m_id == target_id:
                return target
        return False

    def monster_call():
        target = tl_api.get_sorted_list("Orc", distance=14)
        target_1 = tl_api.get_sorted_list("Infiltration", distance=14)
        if not target and not target_1:
            return False
        target_A = target + target_1
        for mon in target_A:
            if mon.m_utf8name:
                tl_api.attack_target(mon)
        if tl_api.get_sorted_list(["Clay"]):
            return True
        return False

    def clay_end():
        clay = tl_api.get_sorted_list(["Clay"])
        if clay and tl_api.target_distance(clay[0]) <= 2:
            return True
        return False

    if n == 1:
        # Piton = [-808622.3125, 562606.3125, -50630.8359375]
        Piton = [-808739.6875, 562752.75, -50536.56640625]
        end_point = [-807026.125, 561231.375, -50538.03515625]
        clay = tl_api.get_sorted_list(["Clay"])
        if not clay:
            print("未找到 Caly")
            return
        monster = get_npc_target(clay[0].m_hateTarget)
        if not monster:
            if tl_api.point_distance(*Piton, n=3) > 200:
                tl_api.path_move_position(*Piton)
                return
            if not tl_api.use_grap_ring("Piton", 0):
                return
            tl_api.move_position(*end_point)
            return

        tl_api.attack_target(monster)

    if n == 2:
        p_listA = [
            [-807026.125, 561231.375, -50538.03515625],
            [-805745.875, 560229.0625, -50417.484375],
            [-802600.375, 559282.375, -50519.3515625],
        ]
        a=tl_api.format_point(p_listA)
        index=tl_api.get_nearest_point(a)
        for k in range(index, len(a)):
            if k !=2:
                tl_api.path_move_position(a[k].x, a[k].y, a[k].z)
                monster_call()
        p_listB = [
            [-801767.3125, 559880.4375, -50502.13671875],
            [-796237.25, 559782.875, -50147.9609375]
        ]
        clay = tl_api.get_sorted_list(["Clay"])
        if not clay:
            print("未找到 Caly")
            tl_api.path_move_position(*p_listB[0], monster_call)
            return
        tl_api.path_move_position(clay[0].m_x, clay[0].m_y, clay[0].m_z, clay_end)
        monster_call()
    if n == 3:
        def end_move():
            if tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
                return True
            if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 == "The Dawn Spire":
                return True
            return False

        mos = tl_api.get_sorted_list("King Verte")
        if mos:
            tl_api.attack_target(mos[0])
            time.sleep(2)
            tl_api.clear_animation("f")
        else:
            tl_api.path_move_position(-802809.625, 565689.6875, -51009.83984375, end_move)
        tl_api.clear_animation("f")
