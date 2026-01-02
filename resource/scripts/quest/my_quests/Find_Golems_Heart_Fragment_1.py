from tlapi import TLApi
import time

def execute_tasks(quest_number, tl_api: TLApi):

    # 切换武器形态
    tl_api.change_weaponindex(1)

    # 激活传送点
    def active_waypoint():
        # 如果传送点没开，就先开传送点
        point = [-206538.5625, 660302.125, -33191.296875]
        if tl_api.point_distance(*point) > 200:
            tl_api.path_move_position(*point)
        
        tl_api.active_npc("Waypoint")
        time.sleep(1)
        tl_api.clear_animation("esc")
        time.sleep(1)

    # 传送点是否开启
    if tl_api.is_waypoint_open("Abandoned Stonemason Town") == False:
        # 如果在哪些地图，可以不用传送，直接跑
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 in ("Titanreach Ruins", "Stonegard Castle"):
            active_waypoint()
            return
        tl_api.teleport("Stonegard Castle") # 传送最近的传送点
        time.sleep(1)
        return
    
    # 传送地区
    if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Abandoned Stonemason Town":
        tl_api.teleport("Abandoned Stonemason Town")
        time.sleep(1)
        return
    
    def active():
        mon = tl_api.get_active_list()
        if mon and tl_api.point_distance(-200149.734375, 648536.125, -35337.6796875) > 3000:
            tl_api.attack_target(mon[0])
            return True
        
    # 移动到打怪点
    att_point = [-200149.734375, 648536.125, -35337.6796875]
    if tl_api.point_distance(*att_point) > 2000:
        tl_api.path_move_position(*att_point, active)
        tl_api.hit_hatred_monster()
        return

    # 激活目标
    def active_monster(target):
        def end_move():
            mon = tl_api.get_sorted_list(target.m_utf8name)
            if mon and mon[0].m_id == target.m_id and tl_api.target_distance(mon[0]) < 2.5:
                return True
        
        tl_api.change_weaponindex(1)

        tl_api.path_move_position(target.m_x, target.m_y, target.m_z, end_move)
        tl_api.af_api.api_SelectObject(target.m_id)
        tl_api.click_keyboard("e")
        time.sleep(2)

    # 攻击任务怪
    def task_attack(target_name):
        monster = tl_api.get_sorted_list([target_name])
        if monster:
            print(f"攻 击 目 标 : {tl_api.target_distance(monster[0])}")
            active_monster(monster[0])
            distance = tl_api.point_distance(*att_point)
            if distance > 150:
                print("移 动 去 污 染 点")
                tl_api.path_move_position(*att_point)
            elif tl_api.target_distance(monster[0]) < 2.5:
                tl_api.change_weaponindex(0)
                tl_api.attack_target(monster[0])
                tl_api.hit_hatred_monster()


    # 任务执行
    if quest_number == 1:
        task_attack("Sand Scorpion")

    if quest_number == 2:
        task_attack("Basilisk")

    if quest_number == 3:
        task_attack("Mandrake")
    