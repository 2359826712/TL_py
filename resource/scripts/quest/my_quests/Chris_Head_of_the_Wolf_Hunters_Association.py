import time
from tlapi import TLApi

def execute_tasks(n, tl_api:TLApi):
    print(f"主线任务：【Chris, Head of the Wolf Hunters Association】---{n}")

    # 传送
    if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 not in ("Blackhowl Plains", "Kastleton"):
        tl_api.teleport('Kastleton')
        return

    if n == 1:
        point=[-454775.21875, 551195.5, -46571.0703125]

        if not tl_api.path_move_position(*point):return
        time.sleep(0.5)

        print('===对话Parrot Mail===')
        tl_api.active_npc("Parrot Mail")
        time.sleep(4)

    if n == 2:
        if not tl_api.get_sorted_list('Aged Herb Extract Jar'):
            point1=[-445894.375, 542285.25, -46610.8671875]
            tl_api.move_position(point1[0],point1[1],point1[2])

            point2=[-464709.90625, 539089.5625, -40610.35546875]
            tl_api.path_move_position(point2[0],point2[1],point2[2])
            return

        print("===交互Aged Herb Extract Jar===")
        tl_api.active_npc("Aged Herb Extract Jar")
        time.sleep(3.5)

    if n == 3:
        point = [-455537, 521096, -47410]
        if tl_api.point_distance(point[0], point[1], point[2]) > 200:
            tl_api.path_move_position(point[0], point[1], point[2])
            return
        
        print("开启传送石")
        tl_api.active_npc('Waypoint')
        time.sleep(1)
        tl_api.clear_animation('esc')

    if n==4:
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Blackhowl Plains":
            tl_api.teleport("Blackhowl Plains")
            time.sleep(1)
            return
        
        point=[-462109, 512265, -48172] # Chris对话

        if tl_api.point_distance(*point) > 250:
            tl_api.path_move_position(*point)
            return

        print('===和Chris对话===')
        tl_api.active_npc('Chris')
        time.sleep(1)
        tl_api.clear_animation('f')






