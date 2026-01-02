import time
from tlapi import TLApi

def execute_tasks(n, tl_api:TLApi):
    print(f"主线任务：【Sanctuary Oasis Phantom】---{n}")

    # 领取新帽子
    if not tl_api.item_is_got("Visor of the Resistance"):
        tl_api.receive_the_reward(6, 2)
        return
    # 强化老帽子
    if tl_api.item_level("Blackened Plate Helmet") < 6:
        print("老 帽 子 强 化 等 级 小 于 6")
        tl_api.strengthen_equipment({"Blackened Plate Helmet" : 6})
    # 穿戴新帽子
    if not tl_api.is_equipment("Visor of the Resistance"):
        tl_api.wear_equipment("Visor of the Resistance", tl_api.af_api.api_GetLocalPlayer().m_weaponIndex)
        return
    # 传承
    tl_api.transfer_item("Visor of the Resistance", "Blackened Plate Helmet")

    def open_tp(x,y,z):
        print('===传送石开启===')
        tl_api.path_move_position(x,y,z)
        tl_api.active_npc("Waypoint")
        time.sleep(6)
        tl_api.clear_animation('esc')


    if n==1:
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 not in ("Vienta Village","Sandworm Lair"):
            tl_api.teleport('Vienta Village')
            time.sleep(1)
            return

        point1=[-213227,589325,-44724]

        if not tl_api.is_waypoint_open("Sandworm Lair"):
            open_tp(*point1)
            return
        print('Sanctuary Oasis传送石已开')

        point=[-211918.453125, 588489.6875, -44649.609375]
        tl_api.path_move_position(point[0],point[1],point[2])


        print('===对话Glenn===')
        tl_api.active_npc('Glenn')
        time.sleep(1)
        tl_api.clear_animation('f')
