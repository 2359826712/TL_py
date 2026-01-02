# -*- coding: utf-8 -*-
import time
from tlapi import TLApi

def execute_tasks(quest_number, tl_api: TLApi):
    point = [
        (-305176.84375, 548784, -44754.6328125),
        (-305006.375, 548478.25, -44733.91796875),
    ]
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
                    if not tl_api.is_animal_morphology():
                        tl_api.click_keyboard("shift")
            return "刷新"

    # 判断在山崖上或者山崖下
    def On_the_cliff_or_Under_the_cliff():
        if abs(tl_api.af_api.api_GetLocalPlayer().m_z) > abs(-43248.18359375) and abs(tl_api.af_api.api_GetLocalPlayer().m_z - (-43248.18359375)) > 500:
            tl_api.path_move_position(-301957.5, 547383.8125, -44360.59375)
            tl_api.path_move_position(-300801.5625, 547504.0625, -44235.53125, None)
            print("1111")
            tl_api.use_grap_ring("Grappling Ring", 1)
        else:
            circle = tl_api.get_sorted_list("Arkeum Magic Circle")
            if not circle or tl_api.target_distance(circle[0]) > 2:
                tl_api.move_position(-298364.5, 547705.375, -43188.30078125, None)
            time.sleep(0.5)
            objects = tl_api.get_active_list()
            if len(objects) > 0:
                for obj in objects:
                    tl_api.attack_target(obj)
                circle = tl_api.get_sorted_list("Arkeum Magic Circle")
                if not circle or tl_api.target_distance(circle[0]) > 2:
                    tl_api.move_position(-298364.5, 547705.375, -43188.30078125, None)
                    time.sleep(0.5)
            tl_api.active_npc("Arkeum Magic Circle")
            tl_api.clear_chat(2)
            time.sleep(4)
    
    if tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
        tl_api.clear_animation("f")

    if quest_number == 1:
        def skill_esc():
            if tl_api.find_text("Enchat Skill"):
                tl_api.click_keyboard("k")
                time.sleep(1)
            if tl_api.find_text("Skills"):
                tl_api.click_keyboard("k")
                time.sleep(1)
        skill_list = {
            "DaVinci's Courage" : 6,
            "Nature's Blessing" : 6,
            "Robust Constitution" : 6,
        }

        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Syleus's Abyss 2F":
            if in_the_tree_or_outside_the_tree() == "刷新" :return
            On_the_cliff_or_Under_the_cliff()
        else:
            # tl_api.skill_update(skill_list)

            if tl_api.find_text("Defeat Arkeum Legion fighting"):
                if tl_api.get_point_distance(tl_api.af_api.api_GetLocalPlayer().m_x, tl_api.af_api.api_GetLocalPlayer().m_y, tl_api.af_api.api_GetLocalPlayer().m_z, -316904, 510731, -58837) > 200:
                    tl_api.path_move_position(-316904, 510731, -58837)

                objects = tl_api.get_sorted_list("Infiltration Unit")
                if len(objects) > 0:
                    for obj in objects:
                        if tl_api.target_distance(obj) < 10:
                            tl_api.attack_target(obj)
                pass
            if tl_api.find_text("Defeat the Arkeum Legion"):
                if tl_api.get_point_distance(tl_api.af_api.api_GetLocalPlayer().m_x, tl_api.af_api.api_GetLocalPlayer().m_y, tl_api.af_api.api_GetLocalPlayer().m_z, -316904, 510731, -58837) > 200:
                    tl_api.path_move_position(-318102, 508252, -58857)
                objects = tl_api.get_sorted_list("Infiltration Unit")
                if len(objects) > 0:
                    for obj in objects:
                        if tl_api.target_distance(obj) < 20:
                            tl_api.attack_target(obj)
                pass
            if tl_api.find_text("Help Robert defeat the Arkeum Legion and"):
                target = tl_api.get_sorted_list("Robert")
                if len(target) <= 0 or tl_api.target_distance(target[0]) > 2:
                    tl_api.path_move_position(-319118, 507870, -58819, None)
                    time.sleep(0.5)
                tl_api.active_npc("Robert")
                time.sleep(1)
                tl_api.clear_animation("f")
                pass
    elif quest_number == 2:
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Syleus's Abyss 2F":
            if in_the_tree_or_outside_the_tree() == "刷新":return
            On_the_cliff_or_Under_the_cliff()
        else:
            if tl_api.find_text("Investigate Children's Tracks"):
                print("1")
                target = tl_api.get_sorted_list("Bloodstain")
                if len(target) <= 0 or tl_api.target_distance(target[0]) > 2:
                    tl_api.path_move_position(-325613.53125, 513640.15625, -58873.92578125, None)
                    time.sleep(0.5)
                tl_api.active_npc("Bloodstain")
                tl_api.clear_chat(2)
                time.sleep(7)
                pass
            pass
            if tl_api.find_text("Travel with Robert"):
                print("2")
                tl_api.path_move_position(-327252.8125, 512005.0625, -58873.90625, None)
                time.sleep(1)
                pass
            pass
            if tl_api.find_text("Defeat the converging Arkeum"):
                print("3")
                if tl_api.point_distance(-328866, 510383, -58874) > 2000:
                    tl_api.path_move_position(-328866, 510383, -58874)
                objects = tl_api.get_sorted_list("Infiltration Unit")
                if len(objects) > 0:
                    for obj in objects:
                        if tl_api.target_distance(obj) < 50 and obj.m_hp > 0:
                            tl_api.attack_target(obj)
                            return
                pass
            if tl_api.find_text("Speak with DaVinci Aron"):
                print("4")
                target = tl_api.get_sorted_list("DaVinci Aron")
                if len(target) <= 0 or tl_api.target_distance(target[0]) > 2:
                    tl_api.path_move_position(-330709.21875, 508520.9375, -58873.8984375, None)
                    time.sleep(0.5)
                tl_api.active_npc("DaVinci Aron")
                time.sleep(1)
                tl_api.clear_animation("f")
                pass
            if tl_api.find_text("Follow DaVinci Aron"):
                def dis():
                    target = tl_api.get_sorted_list("DaVinci Aron")
                    if len(target) <= 0:
                        if tl_api.target_distance(target[0]) < 2.5:
                            return True
                        if tl_api.find_text("Defeat the Arkeum Legion to save the"):
                            return True
                    return False
                print("5")
                tl_api.click_keyboard("w")
                if tl_api.get_point_distance(tl_api.get_sorted_list("DaVinci Aron")[0].m_x, tl_api.get_sorted_list("DaVinci Aron")[0].m_y, tl_api.get_sorted_list("DaVinci Aron")[0].m_z, -338343, 498613, -58417) > 3000:
                    time.sleep(1)
                    tl_api.path_move_position(tl_api.get_sorted_list("DaVinci Aron")[0].m_x, tl_api.get_sorted_list("DaVinci Aron")[0].m_y, tl_api.get_sorted_list("DaVinci Aron")[0].m_z, dis)
                pass
            if tl_api.find_text("Defeat the Arkeum Legion to save the"):
                print("6")
                point = [
                    (-338246.0625, 499863.3125, -58405.1171875),
                    (-335535.0625, 503779.53125, -58645.8515625),
                    (-338246.0625, 499863.3125, -58405.1171875),
                ]
                # a = tl_api.format_point(point)
                # index = tl_api.get_nearest_point(a)
                print("111", tl_api.point_distance(-338246.0625, 499863.3125, -58405.1171875))
                if tl_api.point_distance(-338246.0625, 499863.3125, -58405.1171875) > 2500:
                    print("等待怪物分散仇恨")
                    time.sleep(30)
                # for p in range(index, len(a)):
                if tl_api.point_distance(-338246.0625, 499863.3125, -58405.1171875) > 1500:
                    tl_api.path_move_position(-338246.0625, 499863.3125, -58405.1171875)
                        # if p <= 1:
                        #     time.sleep(8)
                objects = tl_api.get_sorted_list("Infiltration Unit")
                if len(objects) > 0:
                    for obj in objects:
                        if tl_api.target_distance(obj) < 50 and obj.m_hp > 0:
                            tl_api.attack_target(obj)
                        if tl_api.get_active_list():
                            for obj1 in tl_api.get_active_list():
                                tl_api.attack_target(obj1)
                        return
                pass
            pass
    elif quest_number == 3:
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Syleus's Abyss 2F":
            if in_the_tree_or_outside_the_tree() == "刷新":return
            On_the_cliff_or_Under_the_cliff()
        else:
            
            if tl_api.find_text("Rescue Children in Jail"):
                print("1")
                if tl_api.get_point_distance(tl_api.af_api.api_GetLocalPlayer().m_x, tl_api.af_api.api_GetLocalPlayer().m_y, tl_api.af_api.api_GetLocalPlayer().m_z, -336464.5625, 498978.90625, -58507.22265625) > 200:
                    tl_api.path_move_position(-336464.5625, 498978.90625, -58507.22265625)
                    time.sleep(0.5)
                tl_api.active_npc("Wooden Prison")
                tl_api.clear_chat(2)
                time.sleep(3)
                pass
            if tl_api.find_text("Speak with DaVinci Aron"):
                print("2")
                target = tl_api.get_sorted_list("DaVinci Aron")
                if len(target) <= 0 or tl_api.target_distance(target[0]) > 2:
                    tl_api.path_move_position(-338343, 498613, -58417, None)
                    time.sleep(0.5)
                tl_api.active_npc("DaVinci Aron")
                tl_api.clear_chat(2)
                time.sleep(0.5)
                tl_api.clear_animation("f")
                pass
            if tl_api.find_text("Go inside the Hideout"):
                print("3")
                tl_api.path_move_position(-344899.0625, 497776.9375, -58297.8515625, None)
                pass
            if tl_api.find_text("Track down and defeat the Arkeum"):
                print("4")
                if tl_api.get_point_distance(tl_api.af_api.api_GetLocalPlayer().m_x, tl_api.af_api.api_GetLocalPlayer().m_y, tl_api.af_api.api_GetLocalPlayer().m_z, -344794, 500095, -58290) > 200:
                    tl_api.path_move_position(-344794, 500095, -58290)
                objects = tl_api.get_sorted_list("Zaroth")
                if len(objects) > 0:
                    for obj in objects:
                        if tl_api.target_distance(obj) < 50 and obj.m_hp > 0:
                            tl_api.attack_target(obj)
                time.sleep(4)
                pass
        pass
    elif quest_number == 4:
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Syleus's Abyss 2F":
            if in_the_tree_or_outside_the_tree() == "刷新":return
            On_the_cliff_or_Under_the_cliff()
        else:
            if tl_api.find_text("Speak with DaVinci Aron"):
                print("1")
                target = tl_api.get_sorted_list("DaVinci Aron")
                if len(target) <= 0 or tl_api.target_distance(target[0]) > 2:
                    tl_api.path_move_position(-344794, 500095, -58290, None)
                    time.sleep(0.5)
                tl_api.active_npc("DaVinci Aron")
                time.sleep(1)
                tl_api.clear_animation("f")
            pass
        pass
    elif quest_number == 5:
        tl_api.exit_dungeon()
        # if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Vienta Village":
        #     tl_api.teleport("Vienta Village")
        #     return
        pass
