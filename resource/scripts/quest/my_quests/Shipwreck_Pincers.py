import time
from tlapi import TLApi
def execute_tasks(n, tl_api: TLApi):
    print(f'主线任务：【Shipwreck Pincers】---{n}')

    # 副本判断
    def fu_ben():
        if tl_api.find_text("The Demise of the Gray-Fan") and tl_api.find_text("Examine the Wrecked Ship"):
            print('在副本')
            return True
        else:
            print('不在副本')
            # 传送
            if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8!="Windhill Shores":
                tl_api.teleport('Windhill Shores')
            return False
    # 攻击
    def attack():
        tar=['Crackel']
        for i in tar:
            obj=tl_api.get_sorted_list(i)
            if obj:
                tl_api.attack_target(obj[0])

    # 进入船仓
    def join_ship():      
        # 传送
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8!="Windhill Shores":
            tl_api.teleport('Windhill Shores')
            time.sleep(1)

        point_list = [
            [-390882, 634649, -51166],
            [-385555.09375,638310.5625,-51074.79296875],  # 钩锁交互
            [-384176, 639334, -50361],  # 与门交互
        ]

        plist=tl_api.format_point(point_list)
        a=tl_api.get_nearest_point(plist)

        for i in range(a,len(point_list)):
            print(f'===前往第{i+1}个坐标===')
            tl_api.path_move_position(plist[i].x,plist[i].y,plist[i].z)
            if i==1:
                tl_api.use_grap_ring('Grappling Ring',0)
                time.sleep(3)
                tl_api.move_position(plist[2].x,plist[2].y,plist[2].z)

        print('===与门交互===')
        tl_api.active_npc("Wreck")
        # tl_api.af_api.api_FacingCoordinates(-383770,639280,-50361)
        # time.sleep(0.3)
        # tl_api.click_keyboard('f',0,1)
        time.sleep(2)
        tl_api.clear_animation("esc")

    if n == 1:
        join_ship()

    if n==2:
        if not fu_ben():
            join_ship()
            return

        point_list = [
            [-382986, 639156, -51066],
            [-385367, 639506, -50985],
        ]

        plist=tl_api.format_point(point_list)
        a=tl_api.get_nearest_point(plist)

        for i in range(a,len(plist)):
            print(f'===前往第{i+1}个坐标===')
            tl_api.path_move_position(plist[i].x,plist[i].y,plist[i].z)
            time.sleep(1)
        attack()

    if n==3:
        if not fu_ben():
            join_ship()
            point_list = [
                [-382986, 639156, -51066],
                [-385367, 639506, -50985],
            ]

            plist=tl_api.format_point(point_list)
            a=tl_api.get_nearest_point(plist)

            for i in range(a,len(plist)):
                print(f'===前往第{i+1}个坐标===')
                tl_api.path_move_position(plist[i].x,plist[i].y,plist[i].z)
                time.sleep(0.8)
            return

        tl_api.path_move_position(-385367, 639506, -50985)

        print('===箱子===')
        tl_api.active_npc('Washed-Up Chest')
        time.sleep(4)

    if n==4:
        if not fu_ben():
            join_ship()
            point_list = [
                [-382986, 639156, -51066],
                [-385367, 639506, -50985],
            ]

            plist=tl_api.format_point(point_list)
            a=tl_api.get_nearest_point(plist)

            for i in range(a,len(plist)):
                print(f'===前往第{i+1}个坐标===')
                tl_api.path_move_position(plist[i].x,plist[i].y,plist[i].z)
                time.sleep(0.8)
            return

        tl_api.path_move_position(-385367, 639506, -50985)

        print('===交互娃娃===')
        tl_api.active_npc('A Limp Little Doll')
        time.sleep(4)

    if n==5:
        print('===退出===')
        tl_api.click_keyboard('b')
        time.sleep(0.8)
        tl_api.click_keyboard('y',0,1)

