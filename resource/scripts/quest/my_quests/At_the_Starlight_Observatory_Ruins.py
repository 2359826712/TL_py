import os
import time

from tlapi import TLApi

QUESTPATH = f'{os.getcwd()}\\resource'

contract_list = [
    # 一步
    "Call Forth the Stone God",
    "Unsettling Weather",
    "Nothing Beats Quality Cast Iron!",
    "Wendy's Request",
    "Baddies in the Field",
    "Hat-Wearing Rascals",
    "Mystical Dual Axes",
    "Finely Crafted Axe Handle",
    "An Unexpected Collectible",
    "How to deal with Scoundrels",
    # 两步
    "Looted Food",
    "Shamans' Plot",
    "Powerful Ritual Tools",
    "Stolen Grain",
    "Destroy the Ritual Tools",
    "Shadow of the Stars"
]

def execute_tasks(quest_number, tl_api: TLApi):
    if quest_number == 1:

        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Golden Rye Pastures":
            tl_api.teleport("Golden Rye Pastures")
            return
        time.sleep(1)
        point = [
            [-453235.65625, 568786.4375, -49706.26171875],
            [-411932.21875, 571302.75, -47683.265625],
            [-397321.46875, 547270.125, -46159.734375],
        ]

        tl_api.list_move(point)
        time.sleep(0.5)
        tl_api.active_npc("Waypoint")
        time.sleep(2)
        tl_api.clear_animation('esc')
    if quest_number == 2:
        if not tl_api.is_waypoint_open("Starlight Observatory Ruins"):
            if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 == "Starlight Observatory Ruins":
                tl_api.path_move_position(-342589.03125, 553172.5625, -40152.234375)
                time.sleep(1)
                tl_api.active_npc("Waypoint")
                time.sleep(2)
                tl_api.clear_animation('esc')
                return
            elif tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 == "Urstella Fields":
                tl_api.teleport("B")
                time.sleep(1)
                return
            else:
                tl_api.teleport("Urstella Fields")
                time.sleep(1)
                return

        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Starlight Observatory Ruins":
            tl_api.teleport("Starlight Observatory Ruins")
            time.sleep(1)
            return

        tl_api.path_move_position(-342238.875, 559787.4375, -40189.4296875)
        tl_api.active_npc("Ilira")
        time.sleep(1)
        # if tl_api.find_text("Confirm whether they are a Contract Manager", 1):
        if tl_api.find_text("Are you the Contract Manager", 1):
            time.sleep(1)
        a = 0
        while not tl_api.find_text("Contract List"):
            if tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
                tl_api.click_keyboard("f")
            time.sleep(0.5)
            a = a + 1
            if a > 20:
                break
        time.sleep(1)
        tl_api.clear_animation("esc")
        time.sleep(1)
    if quest_number == 3:
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Starlight Observatory Ruins":
            tl_api.teleport("Starlight Observatory Ruins")
            time.sleep(1)
            return
        if not tl_api.find_text("Contract List"):
            tl_api.path_move_position(-342238.875, 559787.4375, -40189.4296875)
            time.sleep(0.2)
            tl_api.active_npc("Ilira")
        else:
            tl_api.find_text("Contract List", 1)
            tl_api.get_contract(contract_list)
    if quest_number==4:
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Starlight Observatory Ruins":
            tl_api.teleport("Starlight Observatory Ruins")
            time.sleep(1)
            return
        tl_api.path_move_position(-342238.875, 559787.4375, -40189.4296875)
        tl_api.active_npc("Ilira")
        time.sleep(1)
        tl_api.find_text("About the contracts I have...",1)
        time.sleep(0.5)
        tl_api.clear_animation('f',esc=False)
