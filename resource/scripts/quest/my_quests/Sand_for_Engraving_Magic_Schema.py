import time
from tlapi import TLApi

def execute_tasks(n, tl_api:TLApi):
    print(f"主线任务：【Sand for Engraving Magic Schema】---{n}")

    if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 not in ("Ant Nest Entrance","Moonlight Desert", "Sandworm Lair"):
        tl_api.teleport("Ant Nest")
        return

    if n==1:
        point=[-219992,554080,-34843]
        tl_api.path_move_position(*point)

        print('===交互Crescent Moon Sand Crystal===')
        tl_api.active_npc('Crescent Moon Sand Crystal')
        time.sleep(5)
    if n==2:
        # 目标点
        point1 = [[-211326,555123,-36872]]
        p1=tl_api.format_point(point1)
        # 边缘点
        point2=[[-218720,554303,-34843]]
        p2 = tl_api.format_point(point2)

        # print("- - - ",tl_api.point_distance(p2[0].x,p2[0].y,p2[0].z))

        if tl_api.point_distance(p2[0].x,p2[0].y,p2[0].z) < 500:
            tl_api.fly_moving(point1)
            return

        if tl_api.point_distance(p1[0].x,p1[0].y,p1[0].z, n=3) > 1000:
            print(f"离目标点太远")
            way = tl_api.get_sorted_list("Waypoint")
            if not way:
                tl_api.teleport("Ant Nest")
            elif tl_api.target_distance(way[0]) > 30:
                tl_api.teleport("Ant Nest")
            time.sleep(1)
            tl_api.path_move_position(p2[0].x,p2[0].y,p2[0].z)
            return
        print('===交互Waxing Moon Sand Crystal===')
        tl_api.active_npc('Waxing Moon Sand Crystal')
        time.sleep(5)
    if n==3:
        # 目标点
        # point1 = [[-218103.765625, 561769.75, -39141.39453125]]
        point1 = [[-220008, 561889.6875, -38425.0625]] # 白乌鸦坐标
        p1=tl_api.format_point(point1)
        # 边缘点
        point2=[[-219455,555103,-34845]]
        p2 = tl_api.format_point(point2)
        # 采集点
        point3=[[ -219375.03125, 561563.9375, -38394.125 ]]
        p3 =tl_api.format_point(point3)

        # 如果在飞行开始点附近，开始飞行
        if tl_api.point_distance(p2[0].x,p2[0].y,p2[0].z) < 500:
            tl_api.fly_moving(point1)
            return

        # 如果在飞行结束点附近，使用钩锁，并移动到采集点
        # if tl_api.point_distance(p1[0].x,p1[0].y,p1[0].z) < 200:
        #     print('===钩锁===')
        #     tl_api.click_keyboard('f',0,1)
        #     #移动
        #     return
        # 在采集点范围内，采集
        if tl_api.point_distance(p3[0].x,p3[0].y,p3[0].z, n=3) > 800:
            print(f"离目标点太远")
            tl_api.teleport("Ant Nest")
            time.sleep(2)
            tl_api.path_move_position(p2[0].x,p2[0].y,p2[0].z)
            return

        print('===交互Waning Moon Sand Crystal===')
        tl_api.active_npc('Waning Moon Sand Crystal')
        time.sleep(5)
    if n==4:
        # 移动到飞行平台
        def to_three():
            print("前往中转平台")
            if tl_api.point_distance(-219455,555103,-34845, n=3) > 200: # 判断p1点距离
                tl_api.teleport("Ant Nest")
                time.sleep(1)
                tl_api.path_move_position(-219455,555103,-34845)
                time.sleep(1)
            tl_api.fly_moving([[-220008, 561889.6875, -38425.0625]])
            time.sleep(1)
            if tl_api.point_distance(-219403.03125, 562196.0625, -38428.0390625, n=3) < 800: # 判断p1点距离
                print("到达中转平台")
                tl_api.path_move_position(-219403.03125, 562196.0625, -38428.0390625) #移动到飞行边缘点 p1
            if tl_api.point_distance(-219403.03125, 562196.0625, -38428.0390625, n=3) < 200: #判断p1点距离
                print("到达飞行开始点")
                return True
            return False

        # 边缘点
        # p1 = [[-219403.03125, 562196.0625, -38428.0390625]]
        # p1 = [[-219321.125, 561896.5, -38392.4375]]
        p1 = [[-219141.0625, 562113.375, -38413.5390625]]
        # 飞行目标点
        p2 = [[-220621.6875, 572145.5, -39922.2890625]]
        # 采集目标点
        point3=[[-220035.328125, 572657.625, -39825.390625]]
        p3 = tl_api.format_point(point3)

        # 不在中转平台和目标平台时,首先前往中转平台
        distance1 = tl_api.point_distance(-219375.03125, 561563.9375, -38394.125,n=3) #中专平台点距离
        distance2 = tl_api.point_distance(p3[0].x,p3[0].y,p3[0].z, n=3) # 采集平台点距离
        if distance1 > 800 and distance2 > 1200: # 判断是否在开始飞行平台
            if not to_three():
                return

        if tl_api.point_distance(p1[0][0], p1[0][1], p1[0][2], n=3) > 200 and distance2 > 800:
            tl_api.path_move_position(p1[0][0], p1[0][1], p1[0][2]) # 移动到飞行边缘点 p1
            return

        # 如果在飞行开始点附近，开始飞行
        if tl_api.point_distance(p1[0][0], p1[0][1], p1[0][2], n=3) < 200:
            if tl_api.af_api.api_GetLocalPlayer().m_stamina < 100: # 判断体力值
                print("等待恢复满体力")
                time.sleep(1)
                return
            tl_api.fly_moving(p2, key_f=True)
            time.sleep(2)
            return

        # 在采集点范围内，采集
        if tl_api.point_distance(p3[0].x,p3[0].y,p3[0].z, n=3) > 800:
            print(f"离目标点太远")
            return
        
        print('===交互Full Moon Sand Crystal===')
        tl_api.active_npc('Full Moon Sand Crystal')
        time.sleep(5)

    if n==5:
        point_list=[
            # [-230972,571835,-44660],
            # [-231847,572188,-42784]
            [-230649.421875, 571487.9375, -44663.5078125],
            [-231698.96875, 572204, -42788.59375]
        ]
        plist=tl_api.format_point(point_list)
        if tl_api.GetTaskByID("Sand for Engraving Magic Schema",4):
            print('任务完成！结束')
            return

        # 传送区域
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8!='Sandworm Lair':
            tl_api.teleport('Sandworm Lair')
            time.sleep(1)
            return

        # 距离上一步结束点的距离
        if tl_api.point_distance(-220035.328125, 572657.625, -39825.390625,n=3) < 1000:
            tl_api.teleport('Sandworm Lair')
            time.sleep(1)
            return

        if tl_api.point_distance(plist[1].x,plist[1].y,plist[1].z,n=3) > 1200:
            tl_api.path_move_position(plist[0].x,plist[0].y,plist[0].z)
            print('===钩锁===')
            tl_api.click_keyboard('f')
            time.sleep(1.5)
            return
        print('===交互Dark Moon Sand Crystal===')
        tl_api.move_position(-230840.75, 573477, -42910.97265625)
        time.sleep(0.1)
        tl_api.active_npc('Dark Moon Sand Crystal')
        time.sleep(5)


