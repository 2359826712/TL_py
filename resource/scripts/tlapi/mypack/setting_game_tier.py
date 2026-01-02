import time
# from tlapi import TLApi
# 修改攻击移动设置
def setting_game_tier_loop(self):
    in_png = [
        {"close":"setting\\close_T1.bmp", "Gameplay":[495,274], "UI":[478,562], "setUI":[999,339]},
        {"close":"setting\\close_T2.bmp", "Gameplay":[476,260], "UI":[460,568], "setUI":[1012,330]},
        {"close":"setting\\close_T3.bmp", "Gameplay":[455,245], "UI":[436,576], "setUI":[855,321]},
        {"close":"setting\\close_T4.bmp", "Gameplay":[435,230], "UI":[416,580], "setUI":[858,310]},
        {"close":"setting\\close_T5.bmp", "Gameplay":[386,203], "UI":[369,590], "setUI":[865,293]},
        {"close":"setting\\close_T6.bmp", "Gameplay":[353,178], "UI":[320,601], "setUI":[869,275]},
        {"close":"setting\\close_T7.bmp", "Gameplay":[326,160], "UI":[285,610], "setUI":[872,263]},
    ]

    def open_ui():
        for k in in_png:
            if self.find_png(k["close"]):
                return True
        self.click_keyboard("o")
        time.sleep(1)
        return False
    
    def close_ui():
        for k in in_png:
            if self.find_png(k["close"], 1):
                return True
        return False

    def set_tier(index):
        my_index = index - 1
        print(f"my: {my_index} -- {index}")
        self.mouse_sim_click(*in_png[my_index]["Gameplay"], isrange=False, click_n=2)
        time.sleep(0.1)
        self.mouse_sim_click(*in_png[my_index]["UI"], isrange=False, click_n=2)
        time.sleep(0.1)
        self.af_api.api_MoveTo(*in_png[my_index]["setUI"])
        time.sleep(0.1)
        for i in range(20):
            self.af_api.api_WheelUp()
        time.sleep(0.1)
        self.mouse_sim_click(*in_png[my_index]["setUI"], isrange=False)
        time.sleep(2)
    last = time.time()
    while True:
        if time.time() - last > 30:
            return
        if self.find_png("setting\\close_T3.bmp"):
            self.change_ui_tier()
            break
        index = self.get_tier_level()
        if index > 7 : index == 7
        if index == False or index == 3: break

        if not open_ui():
            continue

        set_tier(int(index))

        # close_ui()
        
        time.sleep(0.5)
        
    for k in range(3):
        close_ui()
        time.sleep(1)
        

