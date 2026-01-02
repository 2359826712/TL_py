import time

#  领取委托 ---刘双喜
#  contract_png_list  想要接的委托列表
# 
def get_contract_loop(self,contract_list, index,contract_request):

    # 放弃未指定委托任务
    def abandon_contract():
        self.find_text("Accepted Contracts", 1)
        time.sleep(0.5)
        for contract in self.self.af_api.api_GetTasks(1):
            if contract.m_Name not in contract_list:
                find_text([contract.m_Name], 535, 182, 498, 615, click=1)
                time.sleep(0.5)
                self.click_keyboard("y")
                time.sleep(0.5)

    # 查找委托并点击接取
    def find_text(contract_list, x, y, w, h, click=0):
        image = self.af_api.api_capture_screen_region(x, y, w, h)
        data = self.af_api.api_ocr(image)
        # 提取返回信息
        result = [item for sublist in data for item in sublist for text_info in item if
                isinstance(text_info, tuple)]
        ret_info = []
        for item in result:
            # my_text = item[1][0].replace(" ", "")
            # target_text = target_text.replace(" ", "")
            x1 = x + item[0][0][0]
            y1 = y + item[0][0][1]
            x2 = x + item[0][2][0]
            y2 = y + item[0][2][1]
            text = [x1, y1, x2, y2, item[1][0]]
            ret_info.append(text)

        for contract in ret_info:
            if self.af_api.api_GetLocalPlayer().m_ContractPoint == 0:
                print("委托卷不够")
                self.click_keyboard("w")
                return
            if len(self.af_api.api_GetTasks(1)) >= 5:
                return
            if contract[4] in contract_list:
                click_x = (contract[0] + contract[2]) / 2
                click_y = (contract[1] + contract[3]) / 2
                self.mouse_sim_click(click_x, click_y, isrange=False, click_type=click)
                time.sleep(0.5)
                self.mouse_sim_click(1284, 870, isrange=False)
                time.sleep(0.5)



    if not self.find_text("Contract List"):
        print("沒有在Contract List页面")
        return
    
    if contract_request=="task":
        current_time = time.time()  # 获取当前时间
        while True:
            if time.time()-current_time >= 2*60:  # 检查是否达到结束时间
                print("刷新后仍未找到")
                print("退出委托")
                self.clear_animation("esc",esc=False)
                break  # 跳出循环
            for i in range(index):
                if self.af_api.api_GetLocalPlayer().m_ContractPoint == 0:
                    print("委托卷不够")
                    self.clear_animation("esc")
                    return
                if len(self.af_api.api_GetTasks(1)) >= index:
                    print("接取任务wc")
                    self.clear_animation("esc")
                    return
                find_text(contract_list, 535, 182, 498, 615, click=1)
            
            if len(self.af_api.api_GetTasks(1)) < index:
                if self.find_text("You can refresh the list after you sign 1 or more contracts above."):
                    print("未找到，默认第一个并刷新")
                    self.mouse_sim_click(450, 200)
                    time.sleep(1)
                    self.mouse_sim_click(1284, 870, isrange=False)
                    time.sleep(1)
                    abandon_contract()

                print("刷新")
                self.find_text("Contract List", 1)
                time.sleep(1)
                self.mouse_sim_click(785, 870, isrange=False)
            if len(self.af_api.api_GetTasks(1)) == index:
                print("退出委托")
                self.click_keyboard("w")


    elif contract_request=="toLevel":

        find_text(contract_list, 535, 182, 498, 615, click=1)

        if len(self.af_api.api_GetTasks(1)) == 0:
            print("全部未找到，默认第一个并刷新")
            self.mouse_sim_click(450, 200)
            time.sleep(1)
            self.mouse_sim_click(1284, 870, isrange=False)
            time.sleep(1)
            abandon_contract()
            self.find_text("Contract List", 1)
            time.sleep(1)
            self.mouse_sim_click(785, 870, isrange=False)

        self.click_keyboard("w")

