import time

# 清除提示窗口
def clear_tips_ui_loop(self):
    # 窗口提示表
    tip_text = [
        ["Enjoy the New Challenge!"], # 
        ["Weapon Introduction"],  # 剧情武器切换提示
        ["^<c=@Notification_Highlight>Waypoints"], #
        ["You have reached ^<c=@Notification_Highlight>Lv. 50. Congratulations!"], # 50级提示
        ["Current Tax Status", "Battle Pass"], # 误按出来的esc界面
        ["LINK ACCOUNTS"],
        ["Solisium Notice Board"],
        ["KONTEN VERKN"],

    ]
    
    def find_str(str_list):
        for text in str_list:
            if not self.find_text(text):
                return False
        return True

    if self.find_text("Don't show until the next update", 1):
        time.sleep(0.5)
    if self.find_text("Don't show again", 1):
        self.click_keyboard("esc")
        time.sleep(0.5)

    for str_list in tip_text:
        if find_str(str_list):
            self.click_keyboard("esc")
            time.sleep(0.2)
            return True
    
    # 取消教程提示
    if self.find_text("Don't show this guide"):
        if self.find_text("You can select the target dominion for the expedition"):
            self.click_keyboard("esc")
            return True
        self.change_game_mode("Classic Mode enabled.")
        time.sleep(0.2)
        self.find_text("Don't show this guide", 1)
        time.sleep(0.2)
        return True

    return False