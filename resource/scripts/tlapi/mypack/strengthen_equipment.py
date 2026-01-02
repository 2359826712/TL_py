import os
import time
# from tlapi import TLApi

def strengthen_equipment_loop(self, item_list):
   
    # 判断装备状态：
    def item_info(name, level):
        for k in self.af_api.api_get_inventory():
            if k.m_name == name and k.m_equipment and k.m_level < level:
                return True
        return False

    # 打开强化界面
    def open_ui():
        if self.find_png("update\\Equipment_Enchanting.bmp"):
            return True
        self.click_keyboard('.')
        time.sleep(2)
        return False
    


    # 激活升级界面
    def open_item_upgrade(name):
        if self.find_png(f"update\\{name}.bmp", 1):
            time.sleep(1)
        for k in range(5):
            if self.find_text(name):
                return True
            time.sleep(0.5)
        
        self.click_keyboard("esc")
        return False
    
    # 选择全部
    def select_all():
        if self.find_png(f"update\\Continue next level_select.bmp"):
            return True
        self.mouse_sim_click(716, 788)
        # self.find_png(f"update\\Continue next level.bmp", 1)
        return False

    # 获取强化等级
    def item_level(name):
        if self.af_api.api_get_inventory():
            for k in self.af_api.api_get_inventory():
                if k.m_name == name and k.m_equipment:
                    return k.m_level
        return 0

    # 升级
    def level_up(name, level):
        current_time = time.time()
        while True:
            if item_level(name) >= level:
                return True
            
            if self.find_png("update\\Insufficient.bmp"):
                print("强化石不足")
                return True
            
            if select_all():
                current_time = time.time()
                self.find_png("update\\Level Up.bmp", 1)
                time.sleep(0.2)
                self.click_keyboard("y")
                time.sleep(0.5)

            self.find_png("update\\Common.bmp", 1)

            if time.time() - current_time > 15:
                print("强 化 超 时")
                # 关闭界面
                self.click_keyboard("esc")
                return False
            time.sleep(0.5)

    # 强化装备
    def upgrade_item(name, level):
        last_time = time.time()
        while True:
            
            if time.time() - last_time > 120:
                break
            
            self.find_png("update\\Level_UP_A.bmp", 1)

            if not open_ui():
                continue

            if self.find_png("item\\tip_next_item.bmp"):
                self.click_keyboard("esc")
                time.sleep(0.5)
                continue
            
            if not open_item_upgrade(name):
                continue
            
            if level_up(name, level):
                print(f"{name} 强化完成")
                self.click_keyboard("esc")
                time.sleep(0.5)
                break
            time.sleep(1)  


    # 是否强化
    def need_strengthen():
        for name, level in item_list.items():
            if item_info(name, level):
                return True
        return False

    if not need_strengthen():
        return

    # 判断副武器
    self.check_secont_weapon_equipment()
        
    # 切换武器
    weapon_list = ["Guardian Warblade", "Broadsword of the Resistance"]
    for k in weapon_list:
        if k in item_list.keys():
            self.change_weaponindex(0)
            break
    # self.change_weaponindex(0)

    # 判断是否强化
    for name, level in item_list.items():
        if item_info(name, level):
            print(f"强化 : {name}")
            upgrade_item(name, level)
            time.sleep(0.5)
    print("装备强化完成")

    # 关闭界面
    self.close_animation_ui()

    self.change_weaponindex(0)

    self.status = 99