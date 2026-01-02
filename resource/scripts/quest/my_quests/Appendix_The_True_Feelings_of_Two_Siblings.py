import time
from tlapi import TLApi

def execute_tasks(n, tl_api:TLApi):
    print(f"附录任务：【Appendix_The_True_Feelings_of_Two_Siblings】---{n}")


    def open_tp(x,y,z):
        print('===传送石开启===')
        tl_api.path_move_position(x,y,z)
        tl_api.active_npc("Waypoint")
        time.sleep(6)
        tl_api.clear_animation('esc')

    if n==1:
        point_list=[
            [-452173,457932,-48428],
            [-440827,429961,-44208], # 传送石
            [-440256.34375, 412718.59375, -44260.35546875], # 对话Mark
        ]

        plist=tl_api.format_point(point_list)
        a=tl_api.get_nearest_point(plist)

        # 传送
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 not in ("Blackhowl Plains","Watcher's Post"):
            tl_api.teleport('Blackhowl Plains')
            time.sleep(2)
            return



        # 开传送石
        if not tl_api.is_waypoint_open("Watcher's Post"):
            print('===传送石===')
            open_tp(plist[1].x,plist[1].y,plist[1].z)
            return
        print("Watcher's Post传送石已开")


        for i in range(a,len(plist)):
            print(f'前往第{i+1}个坐标')
            tl_api.path_move_position(plist[i].x,plist[i].y,plist[i].z)

            if i==2:
                print('===对话Mark===')
                tl_api.active_npc('Mark')
                time.sleep(1)
                tl_api.clear_animation('f')

