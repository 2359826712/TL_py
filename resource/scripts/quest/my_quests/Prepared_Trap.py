import time
from tlapi import TLApi

def execute_tasks(n, tl_api:TLApi):
    print(f"主线任务：【Prepared Trap】---{n}")

    if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8!="Moonlight Desert":
        tl_api.teleport("Moonlight Desert")
        time.sleep(2)
        return


    if n==1:
        point=[-208385,602586,-44912]


        tl_api.path_move_position(*point)
        tl_api.hit_hatred_monster()

        print('===对话Large Bomb Chest===')
        tl_api.active_npc('Large Bomb Chest')
        time.sleep(1)
        tl_api.clear_animation('f')