import time
from quest import task
task_list = list(task.task_list)
# from tlapi import TLApi
# 获取路径移动人物位置 --- 胡健
def path_move_position_a_loop(self, x, y, z, callback, morph):
    self.status = 0
    # 特殊地图判断
    my_map = ["Kastleton", "Golden Rye Pastures"]

    # 移动失败执行动作
    def failed_action():
        if self.get_script_config("taskInfo") in ("Level", "") :
            quest_name, quest_number = self.find_task_by_name(task_list)
            if quest_name == "Moonshade Battlefield" and quest_number in (2, 3):
                self.kill_game()
                return
        if self.af_api.api_GetLocalPlayer().m_areaName_utf8 in my_map:
            self.click_keyboard("w")
            time.sleep(0.1)
            if self.is_waypoint_open(self.af_api.api_GetLocalPlayer().m_areaName_utf8):
                self.teleport(self.af_api.api_GetLocalPlayer().m_areaName_utf8)
                time.sleep(1)
                return
            self.game_escape()
            return
        if self.af_api.api_GetLocalPlayer().m_level > 4:
            print("获 取 路 径 点 失 败, 回城！")
            self.click_keyboard("w")
            time.sleep(0.5)
            self.teleport("B")
            time.sleep(1)
            return
        self.click_keyboard("w")
        time.sleep(0.5)

    # 移动前判断是否剧情
    def is_animation():
        if self.af_api.api_GetLocalPlayer().m_isAnimation:
            print('剧情中不移动...')
            self.click_keyboard('f')
            time.sleep(0.1)
            self.click_keyboard('esc')
            return True
        return False

    # 获取路径里列表
    def get_path_list():
        print(f'获取路径...')
        last = time.time()
        list = self.map.API_FindPath(self.af_api.api_GetLocalPlayer().m_x, self.af_api.api_GetLocalPlayer().m_y, self.af_api.api_GetLocalPlayer().m_z, x, y, z)
        print(time.time() - last)
        if len(list) == 0:
            print('获取路径失败.0.....')
            failed_action()
            self.move_random_point()
            return False

        return list
    
    # 移动失败统计
    def move_failed():
        self.click_keyboard('space')
        if self.in_dungeon():
            print('副本地图')
            return 0.1
        elif is_animation():
            return 0
        else:
            return 1


    if not self.af_api.api_GetLocalPlayer():
        return False

    if is_animation():
        return False
    
    path_list = get_path_list()
    if not path_list:
        return False
    if not self.is_animal_morphology():
        self.click_keyboard('w')
    print("移动去目标点...")
    # 路径表移动
    for k, value in enumerate(path_list):
        # print("- - " * 10, k)
        count = 0
        current_time = time.time()
        skip_time = time.time()
        current_x = self.af_api.api_GetLocalPlayer().m_x
        current_y = self.af_api.api_GetLocalPlayer().m_y
        current_z = self.af_api.api_GetLocalPlayer().m_z

        # 移动到点
        self.af_api.api_FacingCoordinates(value[0], value[1], self.af_api.api_GetLocalPlayer().m_z)
        while True:
            # 人物死亡
            if self.af_api.api_GetLocalPlayer().m_hp == 0:
                print('移 动 中 人 物 死 亡 . .')
                return False
            
            # 终点不跳过
            if k < len(path_list) - 1 and time.time() - skip_time > 20:
                if self.compare_point_obj(*value):
                    break

            # 判断是否到点
            distance = self.point_distance(*value)
            if distance < 200:
                break

            # 始终面向目标点
            self.af_api.api_FacingCoordinates(value[0], value[1], self.af_api.api_GetLocalPlayer().m_z)

            # 变身移动
            if len(path_list) > 20 and morph and not self.in_dungeon():
                if k > 5 and k < len(path_list) - 3:
                    if not self.is_animal_morphology() and self.af_api.api_GetLocalPlayer().m_stamina > 50:
                        self.click_keyboard('shift')
                if k >= len(path_list) - 3:
                    if self.is_animal_morphology():
                        self.click_keyboard('shift')
            # 不在移动中按键
            if not self.af_api.api_GetLocalPlayer().m_isMove:
                self.click_keyboard('/')

            # 移动中回调
            if callable(callback) == True:
                if callback() == True:
                    print('移动结束callback')
                    self.click_keyboard('w')
                    return True
                
            # 每隔2秒判断移动失败
            my_time = time.time()
            if my_time - current_time >= 2:
                if self.point_distance(current_x, current_y, current_z) < 300:
                    count += move_failed()
                    time.sleep(0.5)
                    print(f'移 动 失 败 . . {count}')
                    # if self.find_text('Next'):
                    #     self.click_keyboard('w')
                    if count > 3 :
                        failed_action()
                        return False
                else:
                    count = 0
                    current_time = time.time()
                    current_x = self.af_api.api_GetLocalPlayer().m_x
                    current_y = self.af_api.api_GetLocalPlayer().m_y
                    current_z = self.af_api.api_GetLocalPlayer().m_z

    
    # 移动完成
    if self.af_api.api_GetLocalPlayer().m_isMove:
        print('停 止 移 动')
        self.click_keyboard('w')
    return True