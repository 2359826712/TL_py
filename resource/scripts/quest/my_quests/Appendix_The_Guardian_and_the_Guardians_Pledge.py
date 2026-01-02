import time
from tlapi import TLApi


def execute_tasks(n, tl_api: TLApi):
    
    if not tl_api.item_is_got("Broadsword of the Resistance"):
        tl_api.receive_the_reward(5, 1)
        return
    
    # 切换武器类型
    tl_api.change_weaponindex(0)

    # 强化老武器：
    if tl_api.item_level("Guardian Warblade") < 6:
        print("老 武 器 强 化 等 级 小 于 6")
        tl_api.strengthen_equipment({"Guardian Warblade" : 6})
        # return
    
    # 穿戴装备
    if not tl_api.is_equipment("Broadsword of the Resistance"):
        tl_api.wear_equipment("Broadsword of the Resistance", 0)
        return

    # 传承装备
    tl_api.transfer_item("Broadsword of the Resistance", "Guardian Warblade")

    # if tl_api.af_api.api_GetLocalPlayer().m_level >= 28 and len(tl_api.af_api.api_GetTasks(1)) < 1:
    #     return

    def open_TP():
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 not in ("Vienta Village", "Monolith Wastelands"):
            tl_api.teleport("Vienta Village")
            return
        if not tl_api.path_move_position(-246802.84375, 671643.625, -37807.9609375): return
        p_list = [
            [-246802.84375, 671643.625, -37807.9609375],  # 0
            [-246802.84375, 671643.625, -37807.9609375],  # 1 钩爪
            [-246197, 672189, -35305],  # 2 飞
            [-250309, 662937, -38807],  # 3 交互
            [-250668, 661907, -38807],  # 4 TP
            # [-219814, 709235, -31792],  # 5
            # [-219542, 713138, -31780],  # 6
        ]
        p_list = tl_api.format_point(p_list)
        a = tl_api.get_nearest_point(p_list)
        for k in range(a, len(p_list)):
            if k != 2:
                if not tl_api.move_position(p_list[k].x, p_list[k].y, p_list[k].z): return
            if k == 1:
                tl_api.use_grap_ring("Upward Piton", 0)
            if k == 2:
                tl_api.click_keyboard("w", 2)
                time.sleep(0.5)
                tl_api.af_api.api_FacingCoordinates(p_list[k+1].x, p_list[k+1].y, p_list[k+1].z)
                f_list = [
                    [-250309, 662937, -38807]
                ]
                tl_api.fly_moving(f_list, space=True)
                time.sleep(0.5)
            if k == 3:
                tl_api.active_npc("Waypoint")
                time.sleep(2)
                tl_api.clear_animation("esc")

    def to_office():
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 not in ("Stonegard Castle", "Jacque Hander's Office"):
            tl_api.teleport("Stonegard Castle")
            return
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Jacque Hander's Office":
            position = {'x': -213606.0, 'y': 728396.0, 'z': -30619.0}
            if tl_api.get_point_distance(tl_api.af_api.api_GetLocalPlayer().m_x, tl_api.af_api.api_GetLocalPlayer().m_y,
                                         tl_api.af_api.api_GetLocalPlayer().m_z, position['x'], position['y'],
                                         position['z']) > 200:
                if tl_api.path_move_position(position['x'], position['y'], position['z']) == False: return
            tl_api.active_npc("Jacque Hander's Office")
            time.sleep(2)
            tl_api.clear_animation('f')

    if n == 1:
        if tl_api.af_api.api_GetLocalPlayer().m_isAnimation: tl_api.clear_animation("f")
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Vienta Village":
            tl_api.teleport("Vienta Village")
            return
        position = {'x': -261910.0, 'y': 610465.0, 'z': -43386.0}
        if tl_api.get_point_distance(tl_api.af_api.api_GetLocalPlayer().m_x, tl_api.af_api.api_GetLocalPlayer().m_y,
                                     tl_api.af_api.api_GetLocalPlayer().m_z, position['x'], position['y'],
                                     position['z']) > 200:
            if tl_api.path_move_position(position['x'], position['y'], position['z']) == False: return
            return
        tl_api.active_npc("Rutaine")
        tl_api.clear_animation("f")

    if n == 2:
        if tl_api.af_api.api_GetLocalPlayer().m_isAnimation: tl_api.clear_animation("f")
        position = {'x': -261986.0, 'y': 609944.0, 'z': -43390.0}
        if tl_api.get_point_distance(tl_api.af_api.api_GetLocalPlayer().m_x, tl_api.af_api.api_GetLocalPlayer().m_y,
                                     tl_api.af_api.api_GetLocalPlayer().m_z, position['x'], position['y'],
                                     position['z']) > 200:
            if tl_api.path_move_position(position['x'], position['y'], position['z']) == False: return
            return
        tl_api.active_npc("Sophia")
        time.sleep(0.1)
        tl_api.clear_animation("f")

    if n == 3:
        if tl_api.af_api.api_GetLocalPlayer().m_isAnimation: tl_api.clear_animation("f")
        if not tl_api.is_waypoint_open("Monolith Wastelands"):
            open_TP()
            return
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Jacque Hander's Office":
            to_office()
            time.sleep(1)
            return
        position = {'x': -213622.0, 'y': 730074.0, 'z': -30621.0}
        if tl_api.get_point_distance(tl_api.af_api.api_GetLocalPlayer().m_x, tl_api.af_api.api_GetLocalPlayer().m_y,
                                     tl_api.af_api.api_GetLocalPlayer().m_z, position['x'], position['y'],
                                     position['z']) > 200:
            if tl_api.path_move_position(position['x'], position['y'], position['z']) == False: return
        tl_api.active_npc("Jacque Hander")
        tl_api.clear_animation("f")

    if n == 4:
        if tl_api.af_api.api_GetLocalPlayer().m_isAnimation: tl_api.clear_animation("f")
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Jacque Hander's Office":
            to_office()
            time.sleep(1)
            return
        position = {'x': -213622, 'y': 730074, 'z': -30621}
        if tl_api.get_point_distance(tl_api.af_api.api_GetLocalPlayer().m_x, tl_api.af_api.api_GetLocalPlayer().m_y,
                                     tl_api.af_api.api_GetLocalPlayer().m_z, position['x'], position['y'],
                                     position['z']) > 200:
            if tl_api.path_move_position(position['x'], position['y'], position['z']) == False: return
        tl_api.active_npc("Jacque Hander")
        tl_api.clear_animation("f")

    if n == 5:
        tl_api.teleport("B")


