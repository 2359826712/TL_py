import time
from tlapi import TLApi

def execute_tasks(n, tl_api:TLApi):
    print(f"主线任务：【Marcia's Request】---{n}")

    if n==1:
        point_list=[
            [-208790.015625,611786.125,-45009.859375],
            [-205773,611867,-43179]
        ]
         # 传送
        if not tl_api.get_sorted_list("Marcia"):
            tl_api.teleport('Moonlight Desert')
            time.sleep(1)

        plist=tl_api.format_point(point_list)

        tl_api.path_move_position(plist[0].x,plist[0].y,plist[0].z)
        tl_api.path_move_position(plist[1].x,plist[1].y,plist[1].z)

        print('===对话Marcia===')
        tl_api.active_npc('Marcia')
        time.sleep(1)
        tl_api.clear_animation('f')
