import time
# 购买树叶
def buy_tree_leaves_loop(self, area, count):
    
    # 判断树叶数量
    def need_tree_Leaf():
        if not self.af_api.api_get_inventory():
            print("背包信息失败")
            return False
        for item in self.af_api.api_get_inventory():
            if item.m_name == "World Tree Leaf":
                if item.m_count < 100:
                    return True
                else:
                    return False
        return True

    # 购买树叶
    def buy_tree_Leaf():
        point = [-467312.59375, 567364.6875, -50016.60546875]
        if self.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Kastleton":
            self.teleport("Kastleton")
            return False
        
        if self.point_distance(point[0], point[1], point[2]) > 200:
            self.path_move_position(point[0], point[1], point[2])
            return False
        
        if not self.find_png("other\\shop.bmp"):
            self.active_npc("Scott")
            time.sleep(2)
            return False
        
        self.find_png("other\\Close_Shop.bmp", 1)

        if not self.find_png("other\\Leaf_A.bmp"):
            self.find_png("other\\Leaf.bmp", 1)
            return False
        
        self.mouse_sim_click(1428, 742, click_n=count)
        time.sleep(0.2)
        self.mouse_sim_click(1462, 875)
        print("购买完成")
        return True

    def close_ui():
        if self.find_text("Tax Rate"):
            self.click_keyboard('w')

    if not need_tree_Leaf():
        return

    end_time = time.time() + 120
    while True:
        if buy_tree_Leaf():
            close_ui()
            break
        time.sleep(1)
        if time.time() > end_time:
            break
    
    
    # 关闭界面
    self.close_animation_ui()



    if not area:
        return
    
    if self.af_api.api_GetLocalPlayer().m_areaName_utf8 != area:
        self.teleport(area)
        time.sleep(1)
        return False