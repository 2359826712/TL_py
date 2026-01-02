# -*- coding: utf-8 -*-
from tlapi import TLApi
import time
def execute_tasks(quest_number, tl_api: TLApi):
    if quest_number == 1:
        if tl_api.af_api.api_GetLocalPlayer():
            if not tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
                if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Canina Village":
                    tl_api.teleport("Canina Village")
                    return
                # 领取奖励
                if not tl_api.item_is_got("Sabatons of the Resistance"):
                    tl_api.receive_the_reward(9, 2)
                    return
                
                # 传承装备
                if tl_api.item_level("Augmented Leather Boots") < 6:
                    print("老 鞋 子 强 化 等 级 小 于 6")
                    tl_api.strengthen_equipment({"Augmented Leather Boots": 6})
                    
                # 穿戴装备
                if not tl_api.is_equipment("Sabatons of the Resistance"):
                    tl_api.wear_equipment("Sabatons of the Resistance", tl_api.af_api.api_GetLocalPlayer().m_weaponIndex)
                    time.sleep(1)
                    return

                tl_api.transfer_item("Sabatons of the Resistance", "Augmented Leather Boots")

                tl_api.add_attribute_points(1)
                time.sleep(1)
                target = tl_api.get_sorted_list("Hannah")
                if len(target) <= 0 or tl_api.target_distance(target[0]) > 2 and not tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
                    tl_api.path_move_position(-118544.0546875, 486879.28125, -33823.203125, None)
                tl_api.active_npc("Hannah")
                time.sleep(1)
            tl_api.clear_animation("f")