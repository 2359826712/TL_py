import time
from tlapi import TLApi

def execute_tasks(n, tl_api:TLApi):
    print(f"主线任务：【Support the Sandworm Raid Group】---{n}")

    # 攻击
    def attack(name,num):
        obj=tl_api.get_sorted_list(name)[0]
        for i in range(num):
            tl_api.attack_target(obj)

    if n==1:
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8!="Sandworm Lair":
            tl_api.teleport("Sandworm Lair")
            time.sleep(1)
            return

        point=[-213005,587237,-45422]

        if tl_api.point_distance(*point)>500:
            tl_api.path_move_position(*point)
            return


        tl_api.move_position(-212311.03125,587153,-45420.53515625)
        print(f'===到达帐篷内===')
        time.sleep(1)

        print('===对话Operation Plan===')
        tl_api.active_npc("Operation Plan")
        time.sleep(1)
        tl_api.clear_animation('f')

    if n==2:
        if tl_api.point_distance(-212369,587140,-45421,n=3) < 500 or tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 not in ("Sandworm Lair","Sandworm Hatchery"):
            print('===TP===')
            tl_api.teleport("Sandworm Lair")
            return

        point_list=[
            [-213005,587237,-45422],
            [-215721,573259,-46966], # 蚁穴门口
            [-218464,574044,-47671]
        ]
        plist=tl_api.format_point(point_list)
        a=tl_api.get_nearest_point(plist)

        for i in range(a,len(plist)):
            print(f'前往第{i+1}个坐标')
            tl_api.path_move_position(plist[i].x,plist[i].y,plist[i].z)
            if i==2:
                ah=tl_api.get_sorted_list('Ant Hole')
                if not ah or tl_api.target_distance(ah[0])>10:
                    if tl_api.get_sorted_list("Starving Blood Ant") and tl_api.target_distance(tl_api.get_sorted_list("Starving Blood Ant")[0])<5:
                        attack('Starving Blood Ant',2)
                        time.sleep(2)
                        return
                    if tl_api.get_sorted_list("Starving Ant") and tl_api.target_distance(tl_api.get_sorted_list("Starving Ant")[0])<5:
                        attack('Starving Ant',2)
                        time.sleep(2)
                        return
                    print('===等Ant Hole刷新===')
                    time.sleep(3)
                else:
                    print('===交互Ant Hole===')
                    tl_api.active_npc('Ant Hole')
                    time.sleep(8)

                    print('===攻击===')
                    if tl_api.get_sorted_list("Starving Blood Ant"):
                        attack('Starving Blood Ant',2)
                        time.sleep(2)
                        return
                    if tl_api.get_sorted_list("Starving Ant") and tl_api.target_distance(tl_api.get_sorted_list("Starving Ant")[0])<5:
                        attack('Starving Ant',2)
                        time.sleep(2)
                        return
    if n==3:
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 not in ("Sandworm Lair","Sandworm Hatchery"):
            print('===TP===')
            tl_api.teleport("Sandworm Lair")
            return

        point=[-213646,587612,-45367]
        tl_api.path_move_position(*point)

        print('===对话Jar of Ant Ichor===')
        tl_api.active_npc('Jar of Ant Ichor')
        time.sleep(1)
        tl_api.clear_chat(5)

    if n==4:
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8!="Sandworm Lair":
            tl_api.teleport("Sandworm Lair")
            time.sleep(2)
            return

        ui_text=[
            "Starving Blood Ant"
        ]
        point=[-213005,587237,-45422]


        if tl_api.point_distance(-212311.03125,587153,-45420.53515625)>500:
            if tl_api.point_distance(*point)>500:
                tl_api.path_move_position(*point)
                return

            tl_api.move_position(-212311.03125,587153,-45420.53515625)
            return

        print(f'===到达帐篷内===')
        time.sleep(1)
        print('===对话Operation Plan===')

        if not tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
            tl_api.active_npc("Operation Plan")
            time.sleep(1)
            return

        while not tl_api.find_text("Starving Blood Ant",1):
            if tl_api.is_game_disconnected():
                return

            tl_api.clear_chat(1)
            time.sleep(0.8)

        time.sleep(1)
        tl_api.clear_animation('f')





        
    
