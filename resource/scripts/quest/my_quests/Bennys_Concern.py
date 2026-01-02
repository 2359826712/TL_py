import random
import string
import random
import time
from tlapi import TLApi
from datetime import datetime


def execute_tasks(n, tl_api: TLApi):
    def set_character_name():
        tl_api.mouse_sim_click(220,435,isrange=False)
        time.sleep(0.5)
        random_string = tl_api.get_name_text()
        tl_api.paste_text(random_string)
        time.sleep(0.5)
        tl_api.mouse_sim_click(360, 431, isrange=False)
        time.sleep(0.5)
        tl_api.click_keyboard("enter")


    def in_story():
        if tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
            return True
        return False

    if n == 1:
        if tl_api.find_text("Use this name?"):
            tl_api.click_keyboard("y")
            time.sleep(0.5)
            return
        if tl_api.find_png("other\\set_name.bmp"):
            set_character_name()
            return
        if tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
            tl_api.click_keyboard("f")
            time.sleep(0.2)
            tl_api.click_keyboard("esc")
            return
        tl_api.move_position(-875784.0, 632911.4375, -51083.9921875, in_story)
            

    if n == 2:
        tl_api.clear_animation('esc')
        maps = tl_api.get_sorted_list("Map")
        if maps:
            tl_api.path_move_position(-877233.3125, 633157.5625, -51078.875, in_story)
            time.sleep(0.2)
            tl_api.active_npc("Map")
            time.sleep(1)
        elif in_story():
            # 打开地图
            if tl_api.find_png("other\\tip_map.bmp"):
                tl_api.click_keyboard("m")
            # 关闭地图
            if tl_api.find_png("teleport\\Map.bmp"):
                tl_api.click_keyboard("esc")
            time.sleep(1)
        else:
            tl_api.move_position(-877312.3125, 632842.5625, -51077.47265625, in_story)
            tl_api.move_position(-881549, 632953, -50553, in_story)
            tl_api.clear_animation('esc')
