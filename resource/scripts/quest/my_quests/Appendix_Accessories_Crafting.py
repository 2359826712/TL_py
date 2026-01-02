import os
import time

from tlapi import TLApi

QUESTPATH = f'{os.getcwd()}\\resource'


def execute_tasks(quest_number, tl_api: TLApi):
    if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Kastleton":
        tl_api.teleport("Kastleton")
        return
    if quest_number == 1:
        tl_api.make_equipment("Marianne","Accessories","Necklace","Necklace of Endurance")
        time.sleep(1)
        tl_api.wear_equipment("Necklace of Endurance",tl_api.af_api.api_GetLocalPlayer().m_weaponIndex)
    if quest_number == 2:
        if tl_api.find_text("Shop"):
            tl_api.click_keyboard("esc")
            if tl_api.find_png("other\\tip_set_page.bmp"):
                tl_api.click_keyboard("esc")
            time.sleep(1)
            return
        if tl_api.find_text("Tax Rate"):
            tl_api.click_keyboard("esc")
            time.sleep(1)
            return
        if tl_api.point_distance(-476324.9375, 568234.1875, -49605.78515625) > 300:
            if not tl_api.path_move_position(-476324.9375, 568234.1875, -49605.78515625):return
            return
        tl_api.active_npc("Marianne")
        time.sleep(1)
        if tl_api.find_text("Look what I made!",1):
            time.sleep(1)
            tl_api.clear_animation("f",esc=False)