import time
from tlapi import TLApi

def execute_tasks(n, tl_api:TLApi):
    print(f"主线任务：【Victims' Stone】---{n}")

    if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8!="Moonlight Desert":
        tl_api.teleport("Moonlight Desert")
        time.sleep(2)
        return

    if n==1:
        point_list=[
            [-204929,611875,-42768],
            [-205976,612862,-43281]
        ]

        plist=tl_api.format_point(point_list)
        a=tl_api.get_nearest_point(plist)

        for i in range(a,len(plist)):
            print(f'前往第{i+1}个坐标')
            tl_api.path_move_position(plist[i].x,plist[i].y,plist[i].z)
            if i==1:
                print("===对话Victims' Stone===")
                tl_api.active_npc("Victims' Stone")
                time.sleep(2)
                tl_api.clear_chat(5)
