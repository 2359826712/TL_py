import time
import random
# 切换游戏模式
# 经典模式：Classic Mode enabled.
# 动作模式：Action Mode enabled.
def change_game_mode_loop(self, mode):
    def skip_ui():
        if self.find_png("other\\Investigate.bmp"):
        # if self.find_text("^<imgf=IMG_Inspection_Guide_Rotate> Rotate (Hold and Drag)") and self.find_text("Investigate"):
            print("线索界面不切换")
            return True
        return False
    
    png_list = [
        ["other\\Classic_Mode.bmp"],
        ["other\\Action_Mode.bmp"]
    ]

    if not self.most_png_find(png_list):
        self.find_text("Don't show this guide", 1)

    if mode == "Classic Mode enabled.":
        if self.find_png("other\\Classic_Mode.bmp"):
            print("经典模式, 不切")
            return
    elif mode == "Action Mode enabled.":
        if self.find_png("other\\Action_Mode.bmp"):
            print("动作模式, 不切")
            return
        
    if self.af_api.api_GetLocalPlayer().m_isAnimation:
        print("剧情中, 不切")
        return
    
    for k in range(5):
        if skip_ui():
            break
        self.click_keyboard('v')
        time.sleep(0.1)
        if self.find_text(mode):
            self.af_api.api_MoveToEx(50, 10, 200, 20)
            return True
    self.af_api.api_MoveToEx(50, 10, 200, 20)
    return False