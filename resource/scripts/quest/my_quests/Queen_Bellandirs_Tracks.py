import time
from tlapi import TLApi

def execute_tasks(n, tl_api:TLApi):
    print(f"主线任务：【Queen Bellandir's Tracks】---{n}")

    # 传送
    if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8!='Sandworm Lair':
        tl_api.teleport('Sandworm Lair')
        time.sleep(2)
        return


    if n==1:

        point=[-208611,582194,-44911] # 对话

        tl_api.path_move_position(point[0],point[1],point[2])
        print('===Destroyed House对话===')
        tl_api.active_npc('fffDestroyed House')
        time.sleep(1)
        tl_api.clear_chat(3)


    if n==2:
        point=[-237018.484375, 578733.3125, -44810.3515625] # 对话

        if tl_api.point_distance(*point,n=1)>200:
            tl_api.path_move_position(*point)
            return

        tl_api.active_npc('Warning Sign')
        time.sleep(1)
        tl_api.clear_chat(3)

    if n==3:
        point=[-236595,582373,-44810]

        tl_api.path_move_position(*point)

        tl_api.active_npc('Marco')
        time.sleep(1)
        tl_api.clear_animation('f')

