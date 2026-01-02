import time
# 分解背包装备
def dissolve_inventory_item_loop(self):
    # 打开ui
    def open_inventory():
        if not self.find_text("Inventory"):
            self.click_keyboard("i")
            time.sleep(1)
            return False
        return True
    
    # 激活分解界面
    def click_dissolve():
        if not self.find_text("Dissolve"):
            self.find_png("Dissolve.bmp", 1)
            time.sleep(1)
            return False
        return True

    # 选择分解
    def select_dissolve():
        self.find_text("Common", 1)
        time.sleep(0.5)
        self.find_text("Uncommon", 1)
        time.sleep(0.5)
        self.click_keyboard("y")
        time.sleep(1)
        self.click_keyboard("y")
        time.sleep(2)

    # 获取背包真实物品数量
    def get_inventory():
        a = 1
        for k in self.af_api.api_get_inventory():
            if k.m_name:
                a+=1
        return a

    name_count = ["100", "500", "1,000", "10,000"]
    for count in name_count:
        if self.item_is_got(f"Training Dew: {count} Points"):
            self.use_item(f"Training Dew: {count} Points", 100, 1)
    
    return True


    last = time.time()
    while True:
        if get_inventory() < 128:
            break
        if not open_inventory():
            continue
        if not click_dissolve():
            continue
        select_dissolve()
        time.sleep(0.5)
        if time.time() - last > 15:
            break
    
    # 关闭界面
    for k in range(5):
        if not self.find_text("Inventory"):
            return True
        self.click_keyboard("i")
        time.sleep(1)