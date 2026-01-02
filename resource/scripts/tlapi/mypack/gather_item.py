import time
# 通用采集物品
def gather_item_loop(self, item_name, sleep, position):
    lost_z = 600
    # 采集目标寻路停止
    def end_to_move():
        list = self.get_sorted_list(item_name)
        if list and self.target_distance(list[0]) < 2:
            return True
        return False
    
    # 查找目标寻路停止
    def end_to_gather():
        list = self.get_sorted_list(item_name)
        if list and abs(self.af_api.api_GetLocalPlayer().m_z - list[0].m_z) < lost_z:
            return True
        return False
    
    # 采集等待完成判断
    def wait_gather(item_id):
        last = time.time()
        for k in range(100):
            list = self.get_sorted_list(item_name)
            if not list:
                break
            if list and self.target_distance(list[0]) > 3 and list[0].m_id != item_id:
                break
            if time.time() - last > sleep:
                break
            time.sleep(0.1)

    # 整理获取到的采集物数据
    def clear_gather_info(list):
        if not list:
            return False
        for k in list:
            if abs(self.af_api.api_GetLocalPlayer().m_z - k.m_z) < lost_z:
                return True
        return False

    gather_list = self.get_sorted_list(item_name)
    # if not gather_list and position:
    if not clear_gather_info(gather_list):
        for k, v in enumerate(position):
            if not self.path_move_position(*v, end_to_gather):
                break
        return
    
    # 切换为经典模式
    self.change_game_mode("Classic Mode enabled.")

    for gather in gather_list:
        if abs(self.af_api.api_GetLocalPlayer().m_z - gather.m_z) < lost_z:
            self.path_move_position(gather.m_x, gather.m_y, gather.m_z, end_to_move)
            self.af_api.api_FacingCoordinates(gather.m_x, gather.m_y, gather.m_z)
            time.sleep(0.5)
            self.af_api.api_SelectObject(gather.m_id)
            time.sleep(0.1)
            self.click_keyboard("f")
            time.sleep(1)
            self.wait_for_active()
            break
