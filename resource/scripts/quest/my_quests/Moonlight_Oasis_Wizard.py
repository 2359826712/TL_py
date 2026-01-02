import time
from tlapi import TLApi

def execute_tasks(n, tl_api:TLApi):
    print(f"主线任务：【Moonlight Oasis Wizard】---{n}")

    if n == 1:
        point=[-172177,555944,-41300]

        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8!='Moonlight Desert':
            tl_api.teleport('Moonlight Desert')
            time.sleep(1)
            return

        tl_api.path_move_position(*point)

        print('===交互===')
        tl_api.hit_hatred_monster()
        tl_api.active_npc('Josephine')
        time.sleep(1)
        tl_api.clear_animation('f')