# -*- coding: utf-8 -*-
import time
from tlapi import TLApi


def execute_tasks(quest_number, tl_api:TLApi):
    fly_point=[
        [-313302, 561560, -45750]
    ]
    def disconnected():
        if abs(tl_api.af_api.api_GetLocalPlayer().m_z) > abs(-38805.26171875):  # 第一阶
            if tl_api.point_distance(-341336.15625, 557984.1875, -40309.6484375) > 200:
                if tl_api.path_move_position(-341336.15625, 557984.1875, -40309.6484375) == False:return
                time.sleep(0.5)
            tl_api.use_grap_ring("Grappling Ring", 0)
            time.sleep(1)
            return
        if abs(tl_api.af_api.api_GetLocalPlayer().m_z) > abs(-36672.6953125):  # 第二阶
            if tl_api.point_distance(-340354.4375, 559735.125, -38708.91015625) > 200:
                if tl_api.path_move_position(-340354.4375, 559735.125, -38708.91015625) == False:return
                time.sleep(0.5)
            tl_api.use_grap_ring("Grappling Ring", 0)
            time.sleep(1)
            return
        if abs(tl_api.af_api.api_GetLocalPlayer().m_z) > abs(-35148.76953125):  # 第三阶
            if tl_api.point_distance(-340554.3125, 560617.4375, -36672.6953125) > 200:
                if tl_api.path_move_position(-340554.3125, 560617.4375, -36672.6953125) == False:return
                time.sleep(0.5)
            tl_api.use_grap_ring("Grappling Ring", 1)
            time.sleep(1)
            return


    # 判断在树桩里面还是树桩外面
    def in_the_tree_or_outside_the_tree():
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 not in ("Nesting Grounds", "Starlight Observatory Ruins") :
            tl_api.teleport("Starlight Observatory Ruins")
            return "刷新"
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 == "Starlight Observatory Ruins":
            if abs(tl_api.af_api.api_GetLocalPlayer().m_z) > abs(-35148.76953125):  # 第三阶
                disconnected()
                return "刷新"
            if abs(tl_api.af_api.api_GetLocalPlayer().m_z) < abs(-35148.76953125):  # 第三阶
                tl_api.fly_moving(fly_point)
                return "刷新"
        a = tl_api.format_point(point)
        index = tl_api.get_nearest_point(a)
        if index == 0:
            for k in range(index, len(a)):
                if not tl_api.path_move_position(a[k].x, a[k].y, a[k].z, None):return "刷新"
                if k == 0:
                    time.sleep(0.5)
                    for k in range(5):
                        if tl_api.is_animal_morphology():
                            break
                        tl_api.click_keyboard("shift")
                        time.sleep(1)
            return "刷新"


    point = [
        (-305556.84375, 549199.875, -44804.63671875),
        (-304030.25, 547005.125, -44411.53515625),
    ]
    if tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
        tl_api.clear_animation("f")
    if quest_number == 1:
        if tl_api.af_api.api_GetLocalPlayer():
            if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 not in ("Nesting Grounds", "Starlight Observatory Ruins") :
                tl_api.teleport("Starlight Observatory Ruins")
                return 
            if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 == "Starlight Observatory Ruins":
                if abs(tl_api.af_api.api_GetLocalPlayer().m_z) > abs(-35148.76953125):  # 不在第三阶
                    disconnected()
                    return 
                if abs(tl_api.af_api.api_GetLocalPlayer().m_z) < abs(-35148.76953125):  # 在第三阶
                    tl_api.fly_moving(fly_point)
                    return 
            if tl_api.point_distance(-313302, 561560, -45750,n=1) > 200:
                time.sleep(0.5)
                tl_api.path_move_position(-313302, 561560, -45750, None)
                return
                # time.sleep(2)
                # objects = tl_api.get_active_list()
                # if len(objects) > 0:
                #     for obj in objects:
                #         tl_api.attack_target(obj)
                #         return
            tl_api.active_npc("Abandoned Cart")
            time.sleep(1)
            tl_api.clear_chat(3)
        
    if quest_number == 2:
        if tl_api.af_api.api_GetLocalPlayer():
            if not tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
                if in_the_tree_or_outside_the_tree() == "刷新":return
                target = tl_api.get_sorted_list("Mysterious Document")
                if len(target) <= 0 or tl_api.target_distance(target[0]) > 2:
                    tl_api.path_move_position(-305439.875, 546108.25, -44558.8984375, None)
                    time.sleep(0.5)
                objects = tl_api.get_active_list()
                if len(objects) > 0:
                    for obj in objects:
                        tl_api.attack_target(obj)
                        return
            tl_api.active_npc("Mysterious Document", z = 200)
            time.sleep(1)
            tl_api.clear_animation("f")
            
            
    if quest_number == 3:
        if tl_api.af_api.api_GetLocalPlayer():
            if not tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
                if in_the_tree_or_outside_the_tree() == "刷新":return
                target = tl_api.get_sorted_list("Mysterious Order")
                if len(target) <= 0 or tl_api.target_distance(target[0]) > 2:
                    tl_api.path_move_position(-302863.03125, 546464.6875, -44373.19921875, None)
                    time.sleep(0.5)
                objects = tl_api.get_active_list()
                if len(objects) > 0:
                    for obj in objects:
                        tl_api.attack_target(obj)
                        return
            tl_api.active_npc("Mysterious Order",z = 200)
            time.sleep(1)
            tl_api.clear_animation("f")
            
    if quest_number == 4 or quest_number == 5:
        if tl_api.af_api.api_GetLocalPlayer():
            if in_the_tree_or_outside_the_tree() == "刷新":return
            if abs(tl_api.af_api.api_GetLocalPlayer().m_z) > abs(-43248.18359375) and abs(tl_api.af_api.api_GetLocalPlayer().m_z - (-43248.18359375)) > 500:
                if not tl_api.path_move_position(-302822.34375, 547311.125, -44397.19140625, None):return
                if not tl_api.path_move_position(-300801.5625, 547504.0625, -44235.53125, None):return
                tl_api.use_grap_ring("Grappling Ring", 1)
                time.sleep(1)
            else:
                target = tl_api.get_sorted_list("Arkeum Magic Circle")
                if not target or tl_api.target_distance(target[0]) > 2:
                    tl_api.move_position(-298364.5, 547705.375, -43188.30078125, None)
                objects = tl_api.get_active_list()
                if len(objects) > 0:
                    for obj in objects:
                        tl_api.attack_target(obj)
                        return

                tl_api.active_npc("Arkeum Magic Circle")
                if quest_number == 4:
                    tl_api.clear_chat(3)
                elif quest_number == 5:
                    tl_api.clear_chat(2)
                    tl_api.wait_for_active()
                    for i in range(0,10):
                        time.sleep(1)
                        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 == "Syleus's Abyss 2F":
                            break
                    # time.sleep(4)
