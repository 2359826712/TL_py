import time
# from tlapi import TLApi
# 制作装备
def make_equipment_loop(self, npc_name, item_type, item_index, item_name):
    # self.set_game_window()
    # my_y = 28

    npc_point = {
        'Rachel': [-475127.0625, 569169, -49616.60546875],  # Armor
        'Ragere': [-473883.9375, 569658.9375, -49623.06640625],  # Weapon
        'Marianne': [-476324.9375, 568234.1875, -49605.78515625],  # Accessories
    }

    down_point = [1120,818]

    # 打开界面
    def open_ui():
        # if self.find_text(f"{item_type} Crafting") and self.find_text("Tax Rate"):
        if self.find_png(f"item\\{item_type}.bmp"):
            print(f"在{item_type}制作页面")
            return True
        self.active_npc(npc_name)
        return False

    # 寻找装备位置
    def find_item():
        if self.find_png(f"item\\{item_name}.bmp", 1):
            print(f"找到装备 {item_name}")
            return True
    
        self.mouse_sim_click(*down_point, isrange=False)

        if self.find_png(f"item\\{item_name}.bmp", 1):
            print(f"找到装备 {item_name} 111")
            return True
        print(f"没有找到装备 {item_name}")
        return False
   
    # 选择装备
    def select_item():
        if self.find_png(f"item\\{item_name}_Selected.bmp"):
            print(f"已选中装备 {item_name}")
            return True
        # 筛选绿色 选择装备类型
        green_list = [
            [f"item\\green.bmp", 1],
            [f"item\\green_select.bmp", 1],
        ]
        self.most_png_find(green_list)
        time.sleep(0.5)
        self.find_png(f"item\\{item_index}.bmp", 1)

        find_item()
        return False

    # 开启材料箱子
    def open_pack():
        if self.find_png("item\\Reward Chest Settings.bmp"):
            self.click_keyboard("y")
            return False
        if self.find_png("item\\Bag.bmp", 1):
            return False
        print("没有材料箱子提示")
        return True


    # 制作装备
    last_time = time.time()
    while True:
        if self.item_is_got(item_name):
            break

        if time.time() - last_time > 120:
            print("制作装备超时")
            break

        if self.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Kastleton":
            self.teleport("Kastleton")
            continue

        if self.find_png("other\\Esc_Skip.bmp"):
            self.click_keyboard("esc")
            time.sleep(1)
            continue
        if self.find_png("item\\Click to continue.bmp", 1):
            time.sleep(1)
            continue
        if self.find_png("item\\tip_next_item.bmp"):
            self.click_keyboard("esc")
            time.sleep(1)
            continue
        if self.find_png("other\\Inventory.bmp"):
            self.click_keyboard("esc")
            time.sleep(1)
            continue

        if self.point_distance(*npc_point[npc_name]) > 300:
            if not self.path_move_position(*npc_point[npc_name]):return
            last_time = time.time()
            continue

        if not open_ui():
            continue

        if not select_item():
            continue

        if not open_pack():
            continue

        if self.find_png("item\\Insufficient.bmp"):
            print("材料不足")
            break
        self.find_png("item\\Craft.bmp", 1)
        time.sleep(1)

    # 关闭界面
    self.close_animation_ui()
    


