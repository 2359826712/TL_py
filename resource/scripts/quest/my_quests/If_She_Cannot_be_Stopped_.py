import time
from tlapi import TLApi

def execute_tasks(n, tl_api:TLApi):
    print(f"主线任务：【If She Cannot be Stopped...】---{n}")

    def open_tp(x,y,z):
        print('===传送石开启===')
        tl_api.path_move_position(x,y,z)
        tl_api.active_npc("Waypoint")
        time.sleep(6)
        tl_api.clear_animation('esc')


    if n==1:
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8!="Moonlight Desert":
            tl_api.teleport("Moonlight Desert")
            time.sleep(2)
            return

        point=[-203638.765625,614421.125,-43204.15625]

        tl_api.path_move_position(*point)

        print('===交互===')
        npc=tl_api.get_sorted_list("Marcia's Journal")
        if npc:
            tl_api.active_npc("Marcia's Journal")
            time.sleep(1)
            tl_api.clear_animation('f')

    if n==2:
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8!="Moonlight Desert":
            tl_api.teleport("Moonlight Desert")
            time.sleep(2)
            return

        point=[-203114,614187,-43204]

        tl_api.path_move_position(*point)

        print('===交互Old Wooden Knife===')
        tl_api.active_npc('Old Wooden Knife')
        time.sleep(1)
        tl_api.clear_animation('f')

    if n==3:
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8!="Sandworm Lair":
            tl_api.teleport("Sandworm Lair")
            time.sleep(2)
            return

        point=[-211918.453125, 588489.6875, -44649.609375]
        tl_api.path_move_position(point[0],point[1],point[2])


        print('===交互Glenn===')
        tl_api.active_npc('Glenn')
        time.sleep(1)
        tl_api.clear_animation('f')