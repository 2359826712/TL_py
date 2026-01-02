import time
from tlapi import TLApi
def execute_tasks(n,tl_api: TLApi):
    print(f"主线任务：【Fisherman's Bait】---{n}")

    tl_api.change_weaponindex(0)

    if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8!="Windhill Shores":
        tl_api.teleport("Windhill Shores")
        time.sleep(2)
        return

    if n==1:
        point=[-398134.25, 609303.6875, -51116.74609375]
        tl_api.path_move_position(point[0],point[1],point[2])

        print("===交互Shipwreck Chest===")
        tl_api.active_npc("Shipwreck Chest")
        time.sleep(5)

    if n==2:
        point=[-395937.59375, 620808, -51081.62890625]
        tl_api.path_move_position(point[0],point[1],point[2])

        print("===交互Washed-Up Chest===")
        tl_api.active_npc("Washed-Up Chest")
        time.sleep(5)