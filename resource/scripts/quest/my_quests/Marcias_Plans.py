import time
from tlapi import TLApi

def execute_tasks(n, tl_api:TLApi):
    print(f"主线任务：【Marcia's Plans】---{n}")

    if n==1:
        point_list=[
            [-208566,609766,-44981],
            [-205867,611702,-43183]
        ]


        # 传送
        if not tl_api.get_sorted_list("Marcia"):
            tl_api.teleport('Moonlight Desert')
            time.sleep(1)

        plist=tl_api.format_point(point_list)
        # a=tl_api.get_nearest_point(plist)

        for i in range(len(plist)):
            print(f'前往第{i+1}个坐标')
            tl_api.path_move_position(plist[i].x,plist[i].y,plist[i].z)

            if i==1:
                print('===对话Marcia===')
                tl_api.active_npc('Marcia')
                time.sleep(1)
                tl_api.clear_animation('f')
