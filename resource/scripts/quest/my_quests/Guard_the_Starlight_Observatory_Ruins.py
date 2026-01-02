# -*- coding: utf-8 -*-
import time
from tlapi import TLApi

def execute_tasks(quest_number, tl_api: TLApi):
    def is_dungeon():
        if tl_api.af_api.api_GetLocalPlayer():
            # ui=[
            #     "Use ^<keyicon=B>Return to travel to Starlight Observatory Ruins, and then inform the Laslan Guard by the entrance about the attack.",
            #     "Speak with Stephen at the Starlight Observatory Ruins entrance to continue the adventure"
            # ]
            # for k in ui:
            if not tl_api.in_dungeon():
                if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 not in ("Starlight Observatory Ruins","Urstella Fields"):
                    tl_api.teleport("Starlight Observatory Ruins")
                    return "刷新"
                if tl_api.point_distance(-349208.15625, 554469.125, -45084.71484375,n=3) > 200:
                    print("移动")
                    if not tl_api.path_move_position(-349208.15625, 554469.125, -45084.71484375, tl_api.in_dungeon):
                        return "刷新"
                if tl_api.find_text("You must hear about the attack!"):
                    tl_api.clear_chat(4)
                tl_api.active_npc("Stephen")
                time.sleep(0.5)
                
                return "刷新"
                

    if tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
        tl_api.clear_animation("f")

    if quest_number == 1:
        def is_equipment_existence(equipment_name):
            for item in tl_api.af_api.api_get_inventory():
                if item.m_name == equipment_name:
                    return True
            return False
        if tl_api.af_api.api_GetLocalPlayer():
            tl_api.add_attribute_points(1)
            time.sleep(0.5)
            if not tl_api.item_is_got("Guardian Warblade"):
                tl_api.make_equipment("Ragere", "Weapon", "Sword", "Guardian Warblade")
                time.sleep(0.5)
                return
            
            if not tl_api.is_equipment("Guardian Warblade"):
                # tl_api.change_weaponindex(0)
                tl_api.wear_equipment("Guardian Warblade", 0)
                return
            time.sleep(0.5)
            is_dungeon()

    elif quest_number == 2:
        if is_dungeon()=="刷新":return
        if tl_api.af_api.api_GetLocalPlayer():
            if tl_api.find_text("Guard the Starlight Observatory Ruins Entrance"):
                tl_api.path_move_position(-346393.09375, 552640.6875, -44095.625)
                return
            if tl_api.find_text("Activate the Magic Trap to"):
                tl_api.path_move_position(-345219.59375, 551573.4375, -43524.0078125)
                time.sleep(0.5)
                tl_api.active_npc("Magic Trap")
                tl_api.clear_chat(4)
                tl_api.wait_for_active()
                tl_api.path_move_position(-344913.75, 551983.875, -43495.08203125)
                time.sleep(0.5)
                tl_api.active_npc("Magic Trap")
                tl_api.clear_chat(4)
                tl_api.wait_for_active()
                return
            if tl_api.find_text("Help the Watchman lure the goblins"):
                tl_api.path_move_position(-344831.0625, 550998.9375, -43200.203125)
                return
            if tl_api.find_text("Use the Magic Trap Detonator to eliminate"):
                tl_api.path_move_position( -344657.78125, 550840.625, -43117.55078125)
                time.sleep(0.5)
                tl_api.active_npc("Magic Trap Detonator")
                tl_api.clear_chat(4)
                tl_api.wait_for_active()
    elif quest_number == 3:
        if is_dungeon()=="刷新":return
        if tl_api.af_api.api_GetLocalPlayer():
            tl_api.path_move_position(-342371.09375, 552511.5, -40186.04296875, None)
            time.sleep(7)
            tl_api.active_npc("Incomplete Magic Trap")
            tl_api.clear_chat(4)
            tl_api.wait_for_active()
    elif quest_number == 4:
        # def GetTaskByName(task_name, tasks):
        #     for k in tasks:
        #         if k.m_Name == task_name:
        #             for id, value in enumerate(k.m_ExecutionList):
        #                 if value[3] == False:
        #                     return k.m_Name, id + 1
        #     return None, None
        if is_dungeon()=="刷新":return
        # if tl_api.in_dungeon():
        if tl_api.af_api.api_GetLocalPlayer():
            if tl_api.find_text("Sort out the situation with the Watchmen"):
                tl_api.path_move_position(-339218.0625, 551307.75, -41452.41015625)
                time.sleep(8)
            if tl_api.find_text("Defeat the Goblin Shaman that's"):
                tl_api.path_move_position(-349642.78125, 555020.5625, -45157.32421875)#  -347932.4375, 553676, -44611.94140625
                time.sleep(1)
                objects = tl_api.get_sorted_list("Goblin Shaman")
                print("数量为：", len(objects))
                if len(objects) > 0:
                    for obj in objects:
                        tl_api.attack_target(obj)
                        
            if tl_api.find_text("Defeat Gnoller"):
                objects = tl_api.get_sorted_list("Gnoller")
                if len(objects) > 0:
                    for obj in objects:
                        tl_api.attack_target(obj)
                        while True:
                            if tl_api.is_game_disconnected():
                                print("掉线")
                                break
                            objects = tl_api.get_sorted_list("Gnoller")
                            if len(objects) > 0:
                                for obj1 in objects:
                                    if obj1.m_hp > obj1.m_hpMax * 0.5:
                                        print("Gnoller剩余血量大于50%,复活重新打")
                                        return
                            else:
                                print("未找到Gnoller")
                                return
                            if tl_api.af_api.api_GetLocalPlayer().m_hp != 0:
                                return
                            print("等待Gnoller死亡，再复活")
                            time.sleep(3)
                            # tasks = tl_api.af_api.API_GetTasks(0)
                            zi = tl_api.GetTaskByID("Guard the Starlight Observatory Ruins", 3)
                            if zi :
                                break
                        return

    elif quest_number == 5:
        if is_dungeon()=="刷新":return
        if tl_api.af_api.api_GetLocalPlayer():
            tl_api.path_move_position(-350044.625, 555541.3125, -45308.81640625, None)
            tl_api.active_npc("Gnoller's Staff")
            tl_api.clear_chat(2)
        pass
