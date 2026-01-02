from tlapi import TLApi
import time

def execute_tasks(quest_number, tl_api: TLApi):
    if tl_api.in_dungeon():
        tl_api.exit_dungeon()
        return
    
    # 传送区域
    map = ["Titanreach Ruins", "Stonegard Castle"]
    if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 not in map:
        tl_api.teleport("Stonegard Castle")
        return
    
    if quest_number == 1:
        p1 = [
            [-204951.5625, 674045.3125, -33023.48828125], #0 第一个钩锁点
            [-204168.34375, 674346.3125, -32127.138671875], #1 第二个钩锁点
            [-203880.84375, 674181.0625, -31765.3359375], #2 
        ]

        # 剧情处理
        if tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
            tl_api.clear_animation('f')
            return

        #超过目标点范围之外移动
        if tl_api.point_distance(*p1[0], n=3) > 1700:
            print('范 围 外 移 动')
            tl_api.path_move_position(*p1[0])
            return
        
        fp = tl_api.format_point(p1)
        a = tl_api.get_nearest_point(fp)
        for k in range(a, len(p1)):
            tl_api.move_position(*p1[k])
            if k in [0, 1]:
                print('钩锁', k)
                tl_api.use_grap_ring("Piton", k)
                time.sleep(0.5)
                if k==1 and tl_api.point_distance(*p1[1], n=3) > 300:
                    print("未 钩 上" ,k)
                    break
                return
        if tl_api.point_distance(*p1[2], n=3) > 500:
            print('未 上 最 终 平 台')
            tl_api.path_move_position(*p1[0])
            return
        # 目标交互
        tl_api.active_npc("Broken Golem Remains", active=True, z=200)
        

    