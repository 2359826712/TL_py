import time
import os
 # 传承强化等级
def transfer_item_loop(self, new_item, old_item):
    self.set_game_window()
    # 打开界面
    def open_ui():
        if self.find_png("update\\Equipment_Enchanting.bmp"):
            return True
        self.click_keyboard('.')
        time.sleep(2)
        return False
    
    # 切换到传承界面
    def click_transfer_ui():
        self.mouse_sim_click(450, 139, click_n=2)
        return True

    # 点击装备图片
    def click_item_png(itmename):
        if self.find_png(f"update\\{itmename}.bmp", 1):
            print(f"找到 {itmename}")
            return True
        return False


    # 选择新装备
    def select_new_item():
        click_item_png(new_item)
        time.sleep(0.5)
        if self.find_text(new_item):
            return True
        self.click_keyboard("esc")
        return False
    
    # 选择老装备:
    def select_old_item():
        time.sleep(0.5)
        if click_item_png(f"{old_item}_UE"):
            return True 
        return False
    
    # 点击传承
    def click_to_transfer():
        self.mouse_sim_click(821, 862)
        time.sleep(0.5)
        self.click_keyboard("y")
        time.sleep(1)
        return True

    # 关闭UI
    def close_ui():
        for i in range(5):
            if not self.find_png("update\\Equipment_Enchanting.bmp"):
                break
            self.click_keyboard('.')
            time.sleep(1)

    
    # 获取新强化等级
    def item_level():
        if self.af_api.api_get_inventory():
            for k in self.af_api.api_get_inventory():
                if k.m_name == new_item and k.m_equipment:
                    return k.m_level
        return 99
    
    # 判断老装备信息
    def old_item_info():
        for k in self.af_api.api_get_inventory():
            if k.m_name == old_item and k.m_level > 0:
                return True
        return False

    # 新装备有强化等级，直接返回1
    if item_level() >= 1:
        print(f"装备 {new_item} 已强化, 不进行传承")
        return
    
    # 老装备消失，直接返回
    if not old_item_info():
        print(f"没 有 {old_item} 装 备")
        return

    last = time.time()
    while True:
        if not old_item_info():
            print(f"没 有 {old_item} 装 备")
            break
        
        if not open_ui():
            continue
        
        if self.find_png("item\\tip_next_item.bmp"):
            self.click_keyboard("esc")
            time.sleep(0.5)
            continue

        if not click_transfer_ui():
            continue

        if not select_new_item():
            continue

        if not select_old_item():
            continue

        if click_to_transfer():
            break
        
        time.sleep(0.5)
        if time.time() - last > 20:
            break
    
    close_ui()
    self.close_animation_ui()