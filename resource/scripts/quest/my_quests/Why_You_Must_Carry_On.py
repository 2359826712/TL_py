import time
from tlapi import TLApi

def execute_tasks(n, tl_api:TLApi):
    print(f"主线任务：【Why You Must Carry On】---{n}")

    def open_tp(x,y,z):
        print('===传送石开启===')
        tl_api.path_move_position(x,y,z)
        tl_api.active_npc("Waypoint")
        time.sleep(6)
        tl_api.clear_animation('esc')

    def serach_ui(list):
        for key, text in enumerate(list):
            if tl_api.find_text(text):
                return key
        return None

    # 跳
    def jump():
        tl_api.click_keyboard('w',1,1)
        time.sleep(0.4)
        tl_api.click_keyboard('space',1,1)
        time.sleep(0.15)
        tl_api.click_keyboard('space',2,1)
        time.sleep(0.15)
        tl_api.click_keyboard('space',1,1)
        time.sleep(0.15)
        tl_api.click_keyboard('space',2,1)
        time.sleep(0.15)
        tl_api.click_keyboard('s',1,1)
        time.sleep(1)
        tl_api.click_keyboard('s',2,1)
        time.sleep(0.15)
        tl_api.click_keyboard('w',2,1)
        time.sleep(0.5)

    # 副本判断
    def is_fb():
        if tl_api.find_text('The Sandstorm Overlord') and tl_api.find_text("Queen Bellandir's Tracks"):return True
        else:return False

    # 进入副本
    def into_fb():
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 not in ("Sandworm Lair"):
            tl_api.teleport("Sandworm Lair")
            time.sleep(2)
            return

        point_list=[
            [-224252,584195,-44789],
            [-223874,583560,-46732]
        ]

        plist=tl_api.format_point(point_list)
        a=tl_api.get_nearest_point(plist)

        for i in range(a,len(plist)):
            print(f'前往第{i+1}个坐标')
            tl_api.path_move_position(plist[i].x,plist[i].y,plist[i].z)

            if i==0:
                print('===跳崖===')
                jump()
                time.sleep(1)

            if i==1:
                print('===交互Pile of Digested Bones===')
                tl_api.active_npc('Pile of Digested Bones')
                time.sleep(1)
                tl_api.clear_chat(5)
                time.sleep(6)


    if n==1:
        into_fb()

    if n==2:
        ui_text=[
            "Investigate the Pile of Bones with Body",
            "Flee from Queen Bellandir",
            "Flee to the Transportation Magic Circle"
        ]

        point_list=[
            [-225541,583567,-46814],
            [-226080,578720,-48328],
            [-230151,586758,-48761],
        ]
        plist=tl_api.format_point(point_list)

        # 副本判断
        while not is_fb():
            if tl_api.is_game_disconnected():
                return
            into_fb()


        if serach_ui(ui_text)==0:
            if tl_api.point_distance(plist[0].x,plist[0].y,plist[0].z)>200:
                while not tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
                    if tl_api.is_game_disconnected():
                        return
                    tl_api.af_api.api_FacingCoordinates(plist[0].x,plist[0].y,plist[0].z)
                    time.sleep(0.3)
                    tl_api.click_keyboard('/',0,1)
                print("进入动画")
                tl_api.clear_animation('esc')
                tl_api.path_move_position(plist[0].x,plist[0].y,plist[0].z)
            print('===跳崖===')
            jump()

            if tl_api.point_distance(plist[1].x,plist[1].y,plist[1].z)>200:
                tl_api.path_move_position(plist[1].x,plist[1].y,plist[1].z)
            print('===交互===')
            tl_api.active_npc('Pile of Bones with Body Fluid')
            time.sleep(1)
            tl_api.clear_animation('f')

        if serach_ui(ui_text)==1 or serach_ui(ui_text)==2:
            if tl_api.point_distance(plist[2].x,plist[2].y,plist[2].z)>200:
                tl_api.path_move_position(plist[2].x,plist[2].y,plist[2].z)
                return

            while not tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
                if tl_api.is_game_disconnected():
                    return
                if not is_fb():return

                tl_api.af_api.api_FacingCoordinates(-233286,585395,-48443)
                time.sleep(0.3)
                tl_api.click_keyboard('/',0,1)
                time.sleep(2.5)
            print('===进入动画===')
            tl_api.click_keyboard('/',0,1)
            tl_api.click_keyboard('esc',0,1)
            time.sleep(0.3)

    if n==3:
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 not in ("Sandworm Lair","Moonlight Desert"):
            tl_api.teleport("Sandworm Lair")
            time.sleep(2)
            return

        point=[-172172,555810,-41300]

        tl_api.path_move_position(point[0],point[1],point[2])

        print('===对话Josephine===')
        tl_api.active_npc('Josephine')
        time.sleep(1)
        tl_api.clear_animation('f')

    if n==4:
        tp_point=[-163789,585836,-39389]

        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 not in ("Sandworm Lair","Moonlight Desert"):
            tl_api.teleport("Sandworm Lair")
            time.sleep(2)
            return

        # 开传送
        if not tl_api.is_waypoint_open("Moonlight Desert"):
            open_tp(tp_point[0],tp_point[1],tp_point[2])
            return
        print('Moonlight Desert传送石已开')

        point_list=[
            [-196526,605991,-44980],
            [-209282,610291,-44986],
            [-204362,612035,-43248]
        ]
        plist=tl_api.format_point(point_list)
        a=tl_api.get_nearest_point(plist)

        for i in range(a,len(plist)):
            print(f'前往第{i+1}个坐标')
            tl_api.path_move_position(plist[i].x,plist[i].y,plist[i].z)

            if i==2:
                print('===对话Kordun===')
                tl_api.active_npc('Kordun')
                time.sleep(1)
                tl_api.clear_animation('f')

    if n==5:
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8!="Moonlight Desert":
            tl_api.teleport("Moonlight Desert")
            time.sleep(2)
            return

        point=[-202177,612151,-43237]


        if tl_api.point_distance(*point)>500:
            tl_api.path_move_position(*point)
            return


        print('===交互钩锁===')
        tl_api.click_keyboard('f')
        time.sleep(2)
        print('===滑翔===')
        fly_point=[[-204627,611347,-42769]]
        tl_api.fly_moving(fly_point)
        time.sleep(2)

        tl_api.active_npc('Marcia')
        time.sleep(1)
        tl_api.clear_animation('f')