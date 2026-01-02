import math
import time

from tlapi import TLApi


def execute_tasks(n, tl_api: TLApi):
    if tl_api.af_api.api_GetLocalPlayer().m_isAnimation: tl_api.clear_animation("f")
    if n == 1:
        tl_api.move_position(-840332.5625, 563930.625, -38978)
        time.sleep(0.1)
        tl_api.active_npc("Whispering Amitoi")
        time.sleep(0.1)
        tl_api.clear_animation("f")

    if n == 2:
        def check_my_z():
            my_z = abs(tl_api.af_api.api_GetLocalPlayer().m_z)
            if int(my_z) < 41760:
                print("最上面")
                return "up"
                # 使用第一1点飞行
            if int(my_z) in range(41760, 47560):
                print("中间")
                return "middle"
                # 使用飞行点2
            if int(my_z) >= 47560:
                print("最下面")
                return "down"
                # 直接往后执行
        point=[
            [-838502, 563944.0625, -39412.7265625],# 通道
            [-837004, 563952, -39196.75390625],# 断桥 飞行1点
            [-823997.5625, 563815.9375, -44340.21875], # 中转 # 飞行2点
        ]
        zz_point=[

            [-827594.25, 562861, -44434.9140625],
            [-823997.5625, 563815.9375, -44340.21875]
        ]
        p_list = [
            [-839629.8125, 563898.4375, -39290.375],
            [-837035.25, 563948.125, -39204.90625],
            [-837073, 563941.75, -39214.8359375]
        ]

        position = check_my_z()
        if position == "up":
            if tl_api.point_distance(*p_list[2], n=3) > 200:
                p_list = tl_api.format_point(p_list)
                a = tl_api.get_nearest_point(p_list)
                for k in range(a, len(p_list)):
                    print(k)
                    tl_api.move_position(p_list[k].x, p_list[k].y, p_list[k].z)
                    if k == 0:
                        tl_api.active_npc("Great Tree Whisperion")
                        tl_api.wait_for_active()
                return
            
            f_list = [
                [-831898.3125, 564576.5625, -41174.9140625],
                [-826396.5, 562278.25, -44160.546875],
                [-823892.0, 563947.5625, -44353.3125],
                [-807934.3125, 565116.9375, -50795.078125],
            ]
            tl_api.fly_moving(f_list)
            return
        if position == "middle":
            def mz():
                if check_my_z() != "middle":
                    return True
                return False
            if tl_api.point_distance(*point[2], n=3) > 200:
                # tl_api.path_move_position(*point[2], mz)
                zz_list = tl_api.format_point(zz_point)
                a = tl_api.get_nearest_point(zz_list)
                for k in range(a,len(zz_list)):

                    if k==0:
                        tl_api.move_position(*zz_point[k], mz)
                    else:
                        tl_api.path_move_position(*zz_point[k], mz)
                return
            
            f_list = [
                [-807934.3125, 565116.9375, -50795.078125],
            ]
            tl_api.fly_moving(f_list)
            return

    if n == 3:
        # fs: widget:2686a585bd0  rect:1111 , 242 , 280 , 15  text:Speak with Clay
        # if tl_api.find_text("Speak with Clay"):
        if tl_api.point_distance(-809816.1875, 564883.0625, -50779.109375) > 200:
            tl_api.path_move_position(-809816.1875, 564883.0625, -50779.109375)
            return
        
        time.sleep(0.1)
        tl_api.active_npc("Clay")
        time.sleep(0.1)
        tl_api.clear_animation("f")

