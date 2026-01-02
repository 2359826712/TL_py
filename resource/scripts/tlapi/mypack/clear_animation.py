import time
# 剧情中按键处理 按键方案  都按  f  esc ---周涵 
def clear_animation_loop(self, value, esc):
    a, b = 0, 0
    while True:
        if self.in_game():
            return
        if self.af_api.api_GetLocalPlayer().m_isAnimation:
            a = 0
            if not value:
                self.click_keyboard("f")
            else:
                self.click_keyboard(value)

            if esc and self.find_png("other\\Esc_Skip_A.bmp"):
                self.click_keyboard("esc")
        else:
            a += 1
            if a >= 3:
                break
        time.sleep(0.3)
        b = b + 1
        if b > 100:
            break
    time.sleep(1)