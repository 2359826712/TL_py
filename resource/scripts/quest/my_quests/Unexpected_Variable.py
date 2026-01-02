import time
from tlapi import TLApi

def execute_tasks(n, tl_api:TLApi):
    print(f"主线任务：【Unexpected Variable】---{n}")



    if n==1:
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8!="Moonlight Desert":
            tl_api.teleport("Moonlight Desert")
            time.sleep(2)
            return

        point=[-172130,555803,-41300]

        tl_api.path_move_position(point[0],point[1],point[2])

        print('===对话Josephine===')
        tl_api.active_npc('Josephine')
        tl_api.click_keyboard('f')
        time.sleep(1)
        tl_api.clear_animation('f')