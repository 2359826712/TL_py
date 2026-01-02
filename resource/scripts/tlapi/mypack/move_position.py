import time

# 直线移动人物位置 --- 胡健
def move_position_loop(self, x, y, z, callback, my_distance, m):
    self.status = 0
    # if not self.check_game_server():
    #     return
    # 特殊地图判断
    dungeom_map = ["Syleus's Abyss 2F"]
    my_map = ["Kastleton", "Golden Rye Pastures"]

    # 移动失败执行动作
    def failed_action():
        if self.af_api.api_GetLocalPlayer().m_areaName_utf8 in my_map:
            self.click_keyboard("w")
            time.sleep(0.1)
            self.teleport(self.af_api.api_GetLocalPlayer().m_areaName_utf8)
            time.sleep(1)
            return
        if self.af_api.api_GetLocalPlayer().m_level > 4 and self.af_api.api_GetLocalPlayer().m_areaName_utf8 not in dungeom_map:
            print("移 动 失 败, 回城！")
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

    # 移动失败统计
    def move_failed():
        self.click_keyboard('space')
        if self.in_dungeon() and self.af_api.api_GetLocalPlayer().m_level > 1:
            print('副本地图')
            return 0.1
        elif is_animation():
            return 0
        else:
            return 1

    # 无人物信息直接返回
    if not self.af_api.api_GetLocalPlayer():
        return False

    # 剧情中直接返回
    if is_animation():
        return False

    count = 0
    current_time = time.time()
    current_x = self.af_api.api_GetLocalPlayer().m_x
    current_y = self.af_api.api_GetLocalPlayer().m_y
    current_z = self.af_api.api_GetLocalPlayer().m_z

    while True: 
        # 人物死亡
        if self.af_api.api_GetLocalPlayer().m_hp == 0:
            print('移 动 中 人 物 死 亡 . .')
            return False
        
        # 判断是否到点
        distance = self.point_distance(x, y, z, n=m)
        if distance < my_distance:
            break

        # 始终面向目标点
        self.af_api.api_FacingCoordinates(x, y, self.af_api.api_GetLocalPlayer().m_z)

        # 不在移动中按键
        if not self.af_api.api_GetLocalPlayer().m_isMove:
            self.click_keyboard('/')

        # 移动中回调
        if callable(callback) == True:
            if callback() == True:
                if self.af_api.api_GetLocalPlayer().m_isMove:
                    self.click_keyboard('/')
                return False
        
        # 每隔2秒判断移动失败
        my_time = time.time()
        if my_time - current_time >= 2:
            if self.point_distance(current_x, current_y, current_z) < 200:
                count += move_failed()
                time.sleep(0.5)
                print(f'移 动 失 败 . . {count}')
                if count > 3:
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
        self.click_keyboard('w')
    return True