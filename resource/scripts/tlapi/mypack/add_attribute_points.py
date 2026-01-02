import time
import random
# from tlapi import TLApi
# 属性加点  index int  1 斗志  2 智慧  3 中气 --- 晏成涛
def add_attribute_points_loop(self, index):
    self.set_game_window()
    # 关闭界面
    def close_attribute():
        current_time = time.time()
        while True:
            if self.find_text("Reset Stats"):
                self.click_keyboard("p")
                my_time = time.time()
                if my_time - current_time >= 2:
                    self.click_keyboard("esc")
                    break
                continue
            return True




    # 加点
    def add(x, y, attribute):

        apply_point = [
            [134, 857],
            [134, 887],
            [36, 870],
            # [232, 870],
        ]
        random_coordinate = random.choice(apply_point)
        
        value = getattr(self.af_api.api_GetLocalPlayer(), attribute)
        if value < 30:
            if self.find_text("Accept"):
                self.click_keyboard("n")
                time.sleep(0.5)
                return False
            statPoints = self.af_api.api_GetLocalPlayer().m_statPoints
            num = 30 - value
            index = 0
            if statPoints >= num:
                index = num
            else:
                index = statPoints
            self.mouse_sim_click(x,y, click_n=index)
            time.sleep(0.5)
            if self.find_text("Apply"):
                self.mouse_sim_click(*random_coordinate,isrange=False)
            time.sleep(0.2)
            return False
        elif value > 30 :
            if self.find_text("Accept"):
                self.click_keyboard("n")
                time.sleep(0.5)
                return False
            self.find_text("Reset Stats", 1)
            if self.find_text("Accept"):
                self.click_keyboard("y")
                time.sleep(0.5)
                return False
            time.sleep(0.5)
            return False
        return True

    try:

        a = 0
        current_time = time.time()
        while True:
            print(self.af_api.api_GetLocalPlayer().m_statPoints)
            if self.af_api.api_GetLocalPlayer().m_statPoints > 0:
                if time.time() - current_time >= 60:
                    if self.find_text("Accept"):
                        self.click_keyboard("n")
                        time.sleep(0.5)
                    if close_attribute():
                        print("属性加点有异常")
                        break
                if not self.find_text("Reset Stats"):
                    a += 1
                    self.click_keyboard("p")
                    time.sleep(2.5)
                    if self.find_text("Contract Right Upper Limit"):
                        self.click_keyboard("esc")
                        time.sleep(1)
                    if self.find_text("Guild Battles"):
                        self.click_keyboard("esc")
                        time.sleep(1)
                    if self.find_text("Don't show again"):
                        self.click_keyboard("esc")
                        time.sleep(1)
                    if a >= 5:
                        if close_attribute():
                            print("属性加点页面无法打开")
                            break
                    continue
                if not add(214, 442, "m_strength"):
                    continue
                print("斗志加点完成")
                if not add(214, 515, "m_dexterity"):
                    continue
                print("中气加点完成")
                if not add(214, 587, "m_wisdom"):
                    continue
                print("智慧加点完成")
                if not add(214, 660, "m_perception"):
                    continue
                print("洞察加点完成")
            else:
                if close_attribute():
                    print("没有属性点可加,关闭界面")
                    break

    except Exception as e:
        print(f"属性加点异常{e}")