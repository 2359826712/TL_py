import time
from tlapi import TLApi

def execute_tasks(n, tl_api:TLApi):
    print(f"主线任务：【The Mystical Tomb of Hamel】---{n}")
    # 传送区域
    if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8!="Blackhowl Plains":
        tl_api.teleport('Blackhowl Plains')
        time.sleep(1)
        return

    if n == 1:
        point=[
            [-448459.3125, 480709.5, -49368.8671875], # 塔底
            [-447753.84375, 479183, -45811.984375], # 塔顶
        ]
        if tl_api.point_distance(*point[len(point)-1], n=3) > 200:
            if not tl_api.path_move_position(*point[0]):
                return
            if not tl_api.path_move_position(*point[1], morph=False):
                return
        tl_api.active_npc("Hunting Contest Beacon Fire", active=True, z=200)
        tl_api.wait_for_active()

    if n == 2:
        point_list=[[-448005.8125, 478982.96875, -45811.98046875],
                    [-448382.96875, 466474.375, -48270.546875]]
        plist=tl_api.format_point(point_list)

        print("起飞点")
        if tl_api.point_distance(plist[0].x,plist[0].y,plist[0].z,n=1)<500:
            tl_api.path_move_position(plist[0].x,plist[0].y,plist[0].z)
            fly_point=[[-448382.96875, 466474.375, -48270.546875]] # 起飞点
            tl_api.fly_moving(fly_point)

        time.sleep(2)
        tl_api.path_move_position(plist[1].x,plist[1].y,plist[1].z)
        print("===交互Radiant Antler Fragment===")
        raf=tl_api.get_sorted_list('Radiant Antler Fragment')
        if raf:
            print('===找到Radiant Antler Fragment===')
            tl_api.active_npc('Radiant Antler Fragment')
            time.sleep(4)
            tl_api.clear_animation('esc')

