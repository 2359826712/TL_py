import time
import random
# 交互目标 --- 胡健
def active_npc_loop(self, npc_name, active, z):
    '''
    npc_name: NPC名称;\n
    z: z坐标偏移数量(默认0,不偏移);\n
    active: 默认False(按键交互), True 接口交互;\n
    '''
    # 切换为经典模式
    self.change_game_mode("Classic Mode enabled.")

    # 钩锁类型
    lost_npc = ["Upward Piton", "Grappling Ring", "Piton"]

    # 随机按键调整视野
    face_key = ["left", "down", "right"]
    move_key = ["w", "a", "d"]

    list = self.get_sorted_list([npc_name])
    if not list:
        print(f'未找到{npc_name}名称的目标')
        return False

    # 面向目标
    self.af_api.api_FacingCoordinates(list[0].m_x, list[0].m_y, list[0].m_z - z)
    time.sleep(0.1)
    
    if npc_name not in lost_npc:
        self.af_api.api_SelectObject(list[0].m_id)
        time.sleep(0.1)
        # 微调位置
        my_key = random.choice(move_key)
        self.click_keyboard(my_key, 1)
        time.sleep(0.1)
        self.click_keyboard(my_key, 2)
        time.sleep(0.1)

        #微调视野
        my_key = random.choice(face_key)
        self.click_keyboard(my_key, 1)
        time.sleep(0.1)
        self.click_keyboard(my_key, 2)

    # 选中目标交互

    time.sleep(0.1)
    self.click_keyboard('f')
    time.sleep(1)
    return
