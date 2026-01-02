import time
from tlapi import TLApi


def execute_tasks(n, tl_api: TLApi):
    if tl_api.af_api.api_GetLocalPlayer().m_isAnimation: tl_api.clear_animation("f")
    if n == 1:
        position = {'x': -463216, 'y': 567225, 'z': -49910}
        if tl_api.get_point_distance(tl_api.af_api.api_GetLocalPlayer().m_x, tl_api.af_api.api_GetLocalPlayer().m_y, tl_api.af_api.api_GetLocalPlayer().m_z, position['x'], position['y'], position['z']) > 200:
            if tl_api.path_move_position(position['x'], position['y'], position['z']) == False: return
            return
        time.sleep(1)
        tl_api.active_npc("Grace")
        time.sleep(1)
        if tl_api.find_text("Talk to the Priestess.", 1):
            tl_api.clear_animation("f")
        else:
            tl_api.click_keyboard('esc')

    if n == 2:
        position = {'x': -467354, 'y': 567355, 'z': -50016}
        if tl_api.get_point_distance(tl_api.af_api.api_GetLocalPlayer().m_x, tl_api.af_api.api_GetLocalPlayer().m_y, tl_api.af_api.api_GetLocalPlayer().m_z, position['x'], position['y'], position['z']) > 200:
            if tl_api.path_move_position(position['x'], position['y'], position['z']) == False: return
            return
        time.sleep(1)
        tl_api.active_npc("Scott")
        time.sleep(1)
        if tl_api.find_text("I am looking for a red flower", 1):
            tl_api.clear_animation("f")
        else:
            tl_api.click_keyboard('esc')

    if n == 3:
        position = {'x': -477223, 'y': 564525, 'z': -49610}
        if tl_api.get_point_distance(tl_api.af_api.api_GetLocalPlayer().m_x, tl_api.af_api.api_GetLocalPlayer().m_y, tl_api.af_api.api_GetLocalPlayer().m_z, position['x'], position['y'], position['z']) > 200:
            if tl_api.path_move_position(position['x'], position['y'], position['z']) == False: return
            return
        time.sleep(1)
        tl_api.active_npc("Adrian")
        time.sleep(1)
        if tl_api.find_text("I am looking for a red flower", 1):
            tl_api.clear_animation("f")
        else:
            print("未找到对话图片..")
            tl_api.click_keyboard('esc')
