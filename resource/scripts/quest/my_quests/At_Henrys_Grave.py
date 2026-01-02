import time
from tlapi import TLApi
def execute_tasks(n, tl_api: TLApi):
    print(f"主线任务：【At Henry's Grave】---{n}")

    def serach_ui(list):
        for key, text in enumerate(list):
            if tl_api.find_text(text):
                return key
        return None

    def get_npc_ID():
        npc_name = ["Boy with a Sword", "Resident", "Henry"]
        npc_list = tl_api.get_sorted_list(npc_name)
        npc_id = []
        npc_id.append(tl_api.af_api.api_GetLocalPlayer().m_id)
        for npc in npc_list:
            npc_id.append(npc.m_id)
        return npc_id
    
    def attack(num):
        target_name = ['Kamur','Berserk Wolf','Veruk','Mukaon']
        for i in range(num):
            att_list = tl_api.get_sorted_list(target_name)
            npc_id = get_npc_ID()
            if not att_list:
                print("未找到怪物")
                return
            for target in att_list:
                if target.m_hateTarget in npc_id:
                    tl_api.attack_target(target)
                    break

    # 小精灵消失判断
    def is_not_Helpie():
        if not tl_api.get_sorted_list("Helpie"):
            time.sleep(1)
            print('小精灵消失')
            time.sleep(1)
            tl_api.click_keyboard('y')
            time.sleep(1)
            return True

    if tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
        tl_api.clear_animation("f")
        return

    # 地区判断：
    if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 not in ("Kastleton","Blackhowl Plains"):
        tl_api.teleport("Kastleton")
        time.sleep(1)
        return
    
    # 副本判断
    # def check_dungeon():
    #     if tl_api.find_text('The Demise of the Gray-Fanged') and not tl_api.find_text("Chapter"):
    #         return True
    #     return Falsef
    
    if not tl_api.in_dungeon():
        print("不在副本，进副本")
        point = [-465979.28125, 539197.3125, -40613.71484375]
        if tl_api.point_distance(point[0],point[1],point[2]) > 200:
            if not tl_api.path_move_position(point[0],point[1],point[2], tl_api.in_dungeon):return
        tl_api.active_npc("Henry's Tombstone")
        tl_api.clear_chat(2)
        time.sleep(1)
        tl_api.clear_animation("esc")
        return

    if n==1:
        text_list = [
            "Defeat Kamur's Followers",
            "Speak with the Boy with a Sword",
            "Follow the Boy with a Sword",
            "Defeat the Wolf Pack",
            "Help the Boy with a Sword check on the",
            "Defeat Kamur"
        ]
        point_list=[
            [-465236,  541298,  -40479],
            [-459468 , 541541 , -41458],
            [-459388, 541731, -41471]
        ]
        plist=tl_api.format_point(point_list)
        index = serach_ui(text_list)
        if index == 0 or index == 5:
            if tl_api.point_distance(plist[0].x, plist[0].y, plist[0].z) > 200:
                tl_api.path_move_position(plist[0].x, plist[0].y, plist[0].z)
            print('===开始攻击Kamur===')
            attack(5)

        if index == 1:
            if tl_api.point_distance(plist[0].x, plist[0].y, plist[0].z) > 200:
                tl_api.path_move_position(plist[0].x, plist[0].y, plist[0].z)
            print('===与hery对话===')
            tl_api.active_npc('Boy with a Sword', z=200)
            time.sleep(1)
            tl_api.clear_animation('f')

        if index == 2:
            if tl_api.point_distance(plist[1].x, plist[1].y, plist[1].z) > 200:
                print('===跟随===')
                tl_api.path_move_position(plist[1].x, plist[1].y, plist[1].z)

        if index == 3:
            if tl_api.point_distance(plist[1].x, plist[1].y, plist[1].z) > 200:
                tl_api.path_move_position(plist[1].x, plist[1].y, plist[1].z)
            print("开始攻击")
            attack(3)

        if index == 4:
            if tl_api.point_distance(plist[2].x, plist[2].y, plist[2].z) > 200:
                tl_api.path_move_position(plist[2].x, plist[2].y, plist[2].z)

            # # 同名人物找到最近的
            # list=tl_api.get_sorted_list("Village Kid")
            # time.sleep(1)
            # tl_api.af_api.api_FacingCoordinates(list[0].m_x,list[0].m_y,list[0].m_z - 200)
            # time.sleep(0.8)
            tl_api.active_npc("Village Kid", z=200) #2
            time.sleep(1)
            tl_api.clear_animation('f')

    if n==2:
        text_list = [
            "Speak with the Boy with a Sword",
            "Travel with Henry",
            "Defeat the Wolf Pack",
            "Enter the House",
            "Speak with the Young Girl",
            "Defeat Veruk's Followers",
            "Defeat Veruk with Henry"
        ]
        point_list=[
            [-459468, 541541, -41458], # 和亨利对话
            [-451311, 537152, -44214],
            [-450708, 536074, -44077], # 攻击
            [-451716, 534170, -43938], # 墙
            [-450531, 533918, -43921], # 小女孩
            [-450582, 535038, -43978], # 狼王
        ]
        plist=tl_api.format_point(point_list)



        index = serach_ui(text_list)
        if index == 0:
            if tl_api.point_distance(plist[0].x, plist[0].y, plist[0].z) > 200:
                tl_api.path_move_position(plist[0].x, plist[0].y, plist[0].z)
            print('===和亨利对话===')
            tl_api.active_npc('Boy with a Sword', z=200) #3
            time.sleep(1)
            tl_api.clear_animation('f')
        if index == 1:
            if tl_api.point_distance(plist[1].x, plist[1].y, plist[1].z) > 200:
                print('===跟随===')
                tl_api.path_move_position(plist[1].x, plist[1].y, plist[1].z)
        if index == 2:
            if tl_api.point_distance(plist[2].x, plist[2].y, plist[2].z) > 200:
                tl_api.path_move_position(plist[2].x, plist[2].y, plist[2].z)
            print("===攻击===")
            attack(5)

        if index == 3:
            if tl_api.point_distance(plist[3].x, plist[3].y, plist[3].z) > 200:
                tl_api.path_move_position(plist[3].x, plist[3].y, plist[3].z)
            # 小精灵消失判断
            if is_not_Helpie():return

            wall = tl_api.get_sorted_list(["Wall"])
            if wall and wall[0].m_target_invalid:
                tl_api.af_api.api_FacingCoordinates(wall[0].m_x, wall[0].m_y, wall[0].m_z)
                time.sleep(0.1)
                tl_api.af_api.api_SelectObject(wall[0].m_id)
                time.sleep(0.1)
                tl_api.click_keyboard('e')
            else:
                print("等待 Wall 可攻击状态刷新")
                time.sleep(2)

        if index == 4:
            if tl_api.point_distance(plist[4].x, plist[4].y, plist[4].z) > 200:
                tl_api.path_move_position(plist[4].x, plist[4].y, plist[4].z)
            print('===小女孩===')
            tl_api.active_npc('Young Girl', z=200)
            time.sleep(1)
            tl_api.clear_animation('f')

        if index == 5 or index == 6:
            if tl_api.point_distance(plist[5].x, plist[5].y, plist[5].z) > 200:
                time.sleep(6)
                tl_api.path_move_position(plist[5].x, plist[5].y, plist[5].z)
                return
            print('===狼王===')
            attack(5)

    if n==3:
        text_list = [
            "Speak with Helpie", # 0
            "Travel with Henry", # 1
            "Speak with Henry", # 2
            "Defeat the Wolf Pack", # 3
            "Speak with Henry again", # 4
            "Protect the children until you reach the", # 5
            "Defeat Mukaon and escort the children to", # 6
            "Defeat Mukaon's Followers", # 7
            # "Talk to Soiri's father, Frederic", # 8
        ]
        point_list=[
            [-449349.0625, 533748.875, -43949.1484375], # 小精灵
            [-445799 , 543687 , -46735], # 对话
            [-447569 , 550428 , -47758], # 狼王
        ]
        plist=tl_api.format_point(point_list)
        index = serach_ui(text_list)
        if index == 0:
            # if tl_api.point_distance(plist[0].x, plist[0].y, plist[0].z,n=3) > 200:
            tl_api.path_move_position(plist[0].x, plist[0].y, plist[0].z)

            # 小精灵消失判断
            if is_not_Helpie():return

            Helpie = tl_api.get_sorted_list("Helpie")
            if Helpie and tl_api.target_distance(Helpie[0]) < 3:
                print('===小精灵对话===')
                tl_api.active_npc("Helpie", z=200)
                time.sleep(1)
                tl_api.clear_animation('f')
            else:
                print('===等待小精灵===')
                time.sleep(3)

        if index == 1:
            Henry = tl_api.get_sorted_list("Henry")
            if Henry and tl_api.target_distance(Henry[0]) > 20:
                if tl_api.point_distance(plist[1].x, plist[1].y, plist[1].z) > 200:
                    tl_api.path_move_position(plist[1].x, plist[1].y, plist[1].z)
            else:
                print("等待移动")
                time.sleep(2)

        if index == 2 or index == 4:
            if tl_api.point_distance(plist[1].x, plist[1].y, plist[1].z) > 200:
                tl_api.path_move_position(plist[1].x, plist[1].y, plist[1].z)
            tl_api.active_npc("Henry", z=200)
            time.sleep(1)
            tl_api.clear_animation('f')

        if index == 3:
            attack(5)

        if index == 5:
            if tl_api.point_distance(plist[2].x, plist[2].y, plist[2].z) > 200:
                tl_api.path_move_position(plist[2].x, plist[2].y, plist[2].z)

        if index == 6 or index == 7:
            if tl_api.point_distance(plist[2].x, plist[2].y, plist[2].z) > 1000:
                tl_api.path_move_position(plist[2].x, plist[2].y, plist[2].z)

            attack(5)

    if n==4:
        if tl_api.find_text("Protect the children until you reach the"):
            if tl_api.point_distance(-447569 , 550428 , -47758)>200:
                tl_api.path_move_position(-447569 , 550428 , -47758)
                return

        if tl_api.find_text("Talk to Soiri's father, Frederic"):
            print('===对话Soiri她爹===')
            tl_api.active_npc('Frederic', z=200)
            time.sleep(1)
            tl_api.clear_animation('f')
            return
        print("等待对话")
        time.sleep(2)

    if n==5:
        tl_api.click_keyboard('esc',0,1)
        time.sleep(1)
        tl_api.clear_animation('esc')


