import time
# from tlapi import TLApi
# :领 取 奖 励

def receive_the_reward_loop(self, chapter_id, item_index):
    chapter_A = (166, 247)
    chapter_B = (175, 806)
    lost_y = 58

    def close_page():
        for i in range(5):
            if not self.find_png("other\\Codex.bmp"):
                break
            self.click_keyboard('esc')
            time.sleep(1)

    def open_codex():
        if self.find_png("other\\Codex.bmp"):
            return True
        self.click_keyboard('j')
        time.sleep(1)
        return False

    # 点击章节列表
    def click_chapter():
        self.mouse_sim_click(191, 140, click_n=2) # Adventure
        time.sleep(0.5)
        down_point = [361,830]
        if chapter_id < 10:
            start_x, start_y = chapter_A
            self.mouse_sim_click(start_x, start_y + chapter_id * lost_y, click_n=2)
            time.sleep(0.5)
            return
        
        self.mouse_sim_click(down_point[0], down_point[1], click_n=2)
        start_x, start_y = chapter_B
        self.mouse_sim_click(start_x, start_y + (chapter_id-10) * lost_y, click_n=2)
        time.sleep(0.5)

    # 选择装备
    def select_reward():
        select_point = [
            [1285,605], [1355,605], [1430,605],
            [1285,675], [1355,675], [1430,675],
            [1285,750], [1355,750], [1430,750],
        ]
        self.mouse_sim_click(*select_point[item_index-1], click_n=2)
        time.sleep(0.5)

    # # 处理背包
    # self.dissolve_inventory_item()

    last = time.time()
    while True:
        if time.time() - last > 60:
            print("超时关闭")
            break
        
        if not open_codex():
            continue
        
        click_chapter() # 
        self.mouse_sim_click(720, 846, click_n=3) # Claim Final Rewards
        time.sleep(0.5)
        select_reward()
        self.mouse_sim_click(1345, 862, click_n=2) # Claim Reward
        time.sleep(0.5)
        break
    
    # 关闭界面
    close_page()
    self.close_animation_ui()
    
