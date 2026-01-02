import time
from tlapi import TLApi


def execute_tasks(n, tl_api: TLApi):
    print(n)
    if n == 1:
        if tl_api.find_text("I've come in search of Martinay."):
            tl_api.find_text("I've come in search of Martinay.", 1)
            return

        if tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
            tl_api.clear_animation("f")
            return
        
        position = {'x': -466342.53125, 'y': 571593.75, 'z': -50016.609375}
        if tl_api.get_point_distance(tl_api.af_api.api_GetLocalPlayer().m_x, tl_api.af_api.api_GetLocalPlayer().m_y, tl_api.af_api.api_GetLocalPlayer().m_z, position['x'], position['y'], position['z']) > 200:
            if tl_api.path_move_position(position['x'], position['y'], position['z']) == False: return
            return

        tl_api.active_npc("Melki")
        time.sleep(1)



