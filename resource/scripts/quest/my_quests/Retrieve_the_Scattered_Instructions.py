import os
import time

from tlapi import TLApi

QUESTPATH = f'{os.getcwd()}\\resource'


def execute_tasks(quest_number, tl_api: TLApi):
    if quest_number == 1:
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Urstella Fields":
            tl_api.teleport("Urstella Fields")
            return
        tl_api.path_move_position(-392631.5, 548850.5, -46102.890625)
        monster=tl_api.get_sorted_list("Goblin Agitator")
        if monster:
            if tl_api.target_distance(monster[0])<=12:
                tl_api.attack_target(monster[0])
                time.sleep(0.2)
        tl_api.hit_hatred_monster()
        document = tl_api.get_sorted_list("Secret Goblin Document")
        if document:
            tl_api.active_npc("Secret Goblin Document", active=True, z=200)
            tl_api.clear_animation()
    if quest_number == 2:
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Urstella Fields":
            tl_api.teleport("Urstella Fields")
            return
        tl_api.path_move_position(-397674.03125, 528828.9375, -47152.21875)
        time.sleep(0.5)
        tl_api.active_npc("Goblin Meeting Point")
        time.sleep(7)
    if quest_number==3:
        ui_list3 = [
            "Approach the Somewhat Different Goblin",
            "Talk to Ariella",
            "Morph into a Goblin with Ariella's help",
            "Take a place at the Starlight Stone where",
            "Use the right Goblin Dance skill",
            "Use Goblin Dance: Finale to end the ritual",
            "Obtain the Arkeum's Order",
        ]
        index = tl_api.serach_ui(ui_list3)
        
        ctime = time.time()
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Urstella Fields":
            tl_api.teleport("Urstella Fields")
            return
        if not tl_api.in_dungeon():
            print("不在副本")
            tl_api.path_move_position(-397674.03125, 528828.9375, -47152.21875)
            time.sleep(0.5)
            tl_api.active_npc("Goblin Meeting Point")
            time.sleep(7)
            return
        if index == 0:
        # if tl_api.find_text("Approach the Somewhat Different Goblin"):
            if tl_api.point_distance(-396655.34375, 527673.0625, -47202.93359375) > 200:
                tl_api.path_move_position(-396655.34375, 527673.0625, -47202.93359375)
            time.sleep(1)
            return
        if index == 1:
        # if tl_api.find_text("Talk to Ariella"):
            time.sleep(0.5)
            tl_api.active_npc("Ariella")
            time.sleep(1)
            tl_api.clear_animation('f',esc=False)
            return
        if index == 2:
        # if tl_api.find_text("Morph into a Goblin with Ariella's help"):
            time.sleep(1)
            return
        if index == 3:
        # if tl_api.find_text("Take a place at the Starlight Stone where"):
            if tl_api.point_distance(-392615.6875, 527748.875, -47110.28125, n=3) > 200:
                tl_api.path_move_position(-392615.6875, 527748.875, -47110.28125)
                time.sleep(1)
            return
        if index == 4:
        # if tl_api.find_text("Use the right Goblin Dance skill"):
            ctime = time.time()
            while True:
                tl_api.af_api.api_FacingCoordinates(-392615.6875, 527748.875, -50000.28125)
                mini_ui = [
                    "0/3",
                    "1/3",
                    "2/3",

                ]
                mini_index = tl_api.serach_ui(mini_ui)
                print("找UI")
                if mini_index == 0 :
                    if tl_api.find_text("try again, brother"):
                        print("0/3")
                        time.sleep(12)
                        tl_api.click_keyboard('3')
                if mini_index == 1:
                    if tl_api.find_text("try again, brother"):
                        print("1/3")
                        time.sleep(6.75)
                        tl_api.click_keyboard("4")
                if mini_index == 2:
                    if tl_api.find_text("try again, brother"):
                        time.sleep(6.15)
                        tl_api.click_keyboard("2")
                if tl_api.point_distance(-392615.6875, 527748.875, -47110.28125,n=3) > 200:
                    tl_api.path_move_position(-392615.6875, 527748.875, -47110.28125)
                    time.sleep(1)
                    return
                if not tl_api.find_text("Use the right Goblin Dance skill"):
                    return
                if time.time()-ctime>5*60:
                    tl_api.teleport("B")
                    return
        if index == 5:
            tl_api.af_api.api_FacingCoordinates(-392615.6875, 527748.875, -50000.28125)
            if tl_api.find_text("try again, brother"):
                time.sleep(3.65)
                tl_api.click_keyboard("1")
            if time.time()-ctime>2*60:
                tl_api.teleport("B")
                return
        if index == 6:
        # if tl_api.find_text("Obtain the Arkeum's Order"):
            tl_api.path_move_position(-392544.4375, 527634.9375, -47182.0859375)
            time.sleep(0.5)
            tl_api.active_npc("Orders: The Last Sentence")
            time.sleep(10)

