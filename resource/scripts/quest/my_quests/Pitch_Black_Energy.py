# -*- coding: utf-8 -*-
from tlapi import TLApi
import time
def execute_tasks(quest_number, tl_api: TLApi):
    if quest_number == 1:
        if tl_api.af_api.api_GetLocalPlayer():
            if not tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
                if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Ruins of Turayne":
                    tl_api.teleport("Ruins of Turayne")
                    return
                if tl_api.point_distance(-415636.5625, 454887.875, -53544.578125, n=1) > 200:
                    tl_api.path_move_position(-415636.5625, 454887.875, -53544.578125, None)
                tl_api.active_npc("The Source of Nightmares")
                time.sleep(1)
            tl_api.clear_animation("f")
        pass
    if quest_number == 2:
        if tl_api.af_api.api_GetLocalPlayer():
            if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Ruins of Turayne":
                tl_api.teleport("Ruins of Turayne")
                return
            if tl_api.point_distance(-412840.03125, 449120.84375, -54753.68359375) > 9000:
                tl_api.path_move_position(-412840.03125, 449120.84375, -54753.68359375)
            objects = tl_api.get_sorted_list("The Source of Nightmares")
            if objects:
                for obj in objects:
                    if tl_api.target_distance(obj) > 3:
                        tl_api.path_move_position(obj.m_x, obj.m_y, obj.m_z)
                        tl_api.active_npc("The Source of Nightmares")
                        tl_api.wait_for_active()
                        # time.sleep(2.5)
                        return
            else:
                tl_api.path_move_position(-412840.03125, 449120.84375, -54753.68359375)
        pass
    if quest_number == 3:
        def active_waypoint():
            tl_api.path_move_position(-388404.4375, 405121.625, -52693.08203125)
            tl_api.active_npc('Waypoint')
            time.sleep(1.5)
            tl_api.clear_animation("f")
        if tl_api.af_api.api_GetLocalPlayer():
            if not tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
                if tl_api.is_waypoint_open("Shadowed Crypt") == False:
                    # 如果在哪些地图，可以不用传送，直接跑
                    if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 in ("Ruins of Turayne", "Shadowed Crypt"):
                        active_waypoint()
                        return
                    tl_api.teleport("Ruins of Turayne")  # 传送最近的传送点
                    time.sleep(1)
                    return
                if "Shadowed Crypt" not in tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8:
                    tl_api.teleport("Shadowed Crypt")
                    time.sleep(1)
                    return
                # 技能升级
                skill_list = {
                    "DaVinci's Courage" : 11,
                    "Nature's Blessing" : 6,
                    "Healing Touch" : 6,
                    "Valiant Brawl" : 6,
                    "Stunning Blow" : 6,
                    "Strafing" : 6,
                    "Zephyr's Nock" : 6,
                    "Death Blow" : 6,
                    "Willbreaker" : 6,
                    "Gaia Crash" : 6,#Gaia Crash
                    "Devastating Smash" : 6,
                    "Ensnaring Arrow" : 6,
                    "Robust Constitution" : 6,
                    "Vital Force" : 6,
                    "Cold Warrior" : 6,
                    "Victor's Morale" : 6,
                    "Devoted Shield" : 6,
                    "Earth's Blessing" : 6,
                    "Indomitable Armor" : 6,
                    "Iron Point Parry" : 6,
                    "Raging Frenzy": 6,
                }

                # 强化装备
                def upgrade_equipment():
                    png_list = {
                        # '类型': ['图片', '强化等级']
                        "Broadsword of the Resistance": 9,  # 大剑
                        "Visor of the Resistance": 9,  # 头盔
                        "Greaves of the Resistance": 9,  # 裤子
                        "Gauntlets of the Resistance": 8,  # 手套
                        "Sabatons of the Resistance": 2,  # 鞋子
                        "Rutaine's Ring of Wonder": 9,  # 戒指
                        
                    }
                    tl_api.strengthen_equipment(png_list)
                    # if tl_api.find_text("Equipment Enchanting"):
                    #     tl_api.click_keyboard("esc")
                    #     time.sleep(1)

                # tl_api.skill_update(skill_list)

                # if tl_api.find_text("Skill"):
                #     tl_api.click_keyboard("esc")
                upgrade_equipment()
                
                if tl_api.point_distance(-393490.5, 407695.90625, -53119.70703125) > 200:
                    tl_api.path_move_position(-393490.5, 407695.90625, -53119.70703125, None)
                    time.sleep(0.5)
                tl_api.active_npc("The Source of Nightmares")
                tl_api.wait_for_active()
                time.sleep(1.5)
            tl_api.clear_animation("f")
    if quest_number == 4:
        if tl_api.af_api.api_GetLocalPlayer():
            if not tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
                if len(tl_api.get_sorted_list("Massive Black Energy")) <= 0:
                    tl_api.teleport("Shadowed Crypt")
                    return
                target = tl_api.get_sorted_list("Massive Black Energy")
                if len(target) <= 0 or tl_api.target_distance(target[0]) > 2:
                    tl_api.path_move_position(-389985.59375, 409392.625, -52983.890625, None)
                tl_api.active_npc("Massive Black Energy")
                tl_api.clear_chat(2)
                time.sleep(1)
            tl_api.clear_animation("f")

