import os
import time

from tlapi import TLApi

QUESTPATH = f'{os.getcwd()}\\resource'


def execute_tasks(quest_number, tl_api: TLApi):
    if tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
        tl_api.clear_animation("f")
        return
    
    if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Kastleton":
        tl_api.teleport("Kastleton")
        return
    
    tl_api.add_attribute_points(1)
    
    if quest_number == 1:
        tl_api.click_keyboard("w")

        point = [-487767.46875, 564868, -47739.828125]

        if tl_api.point_distance(*point) > 200:
            tl_api.path_move_position(*point)
            return
        
        tl_api.active_npc("Windswept Document", z=200)
        time.sleep(1)
        

            