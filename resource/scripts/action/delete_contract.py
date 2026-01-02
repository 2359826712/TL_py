import py_trees
# from tlapi.tlapi import TLApi
import my_list_info
import time

class Contract(py_trees.behaviour.Behaviour):

    def __init__(self,npc_name,tl_api,name = "判断是否删除未知委托"):
        super(Contract, self).__init__(name)
        self.tl_api = tl_api
        self.npc_name = npc_name
        self.blackboard = self.attach_blackboard_client()
       
    # 这个方法在行为树开始执行之前被调用，用于进行一些初始化工作。例如，打开网络连接或初始化硬件
    def setup(self, **kwargs: int) -> None:     
        pass
    
    # 当行为从非运行状态（Status.SUCCESS或Status.FAILURE）转换到运行状态（Status.RUNNING）时，这个方法会被调用。
    def initialise(self) -> None:
        pass

    # 这是行为的主要执行方法，它在每个行为树的“tick()”中被调用。这个方法应返回一个状态，表示该行为的执行结果（成功、失败或运行中）。
    def update(self) -> py_trees.common.Status:
        def find_text(contract_list, x, y, w, h, click=0):
            format_contract_list = []
            for contract1 in contract_list:
                format_contract_list.append(contract1.replace(" ", ""))
            image = self.tl_api.af_api.api_capture_screen_region(x, y, w, h)
            data = self.tl_api.af_api.api_ocr(image)
            # 提取返回信息
            result = [item for sublist in data for item in sublist for text_info in item if
                    isinstance(text_info, tuple)]
            ret_info = []
            for item in result:
                my_text = item[1][0].replace(" ", "")
                # target_text = target_text.replace(" ", "")
                x1 = x + item[0][0][0]
                y1 = y + item[0][0][1]
                x2 = x + item[0][2][0]
                y2 = y + item[0][2][1]
                text = [x1, y1, x2, y2, my_text]
                ret_info.append(text)

            for contract in ret_info:
                if contract[4] in format_contract_list:
                    click_x = (contract[0] + contract[2]) / 2
                    click_y = (contract[1] + contract[3]) / 2
                    self.tl_api.mouse_sim_click(click_x, click_y, isrange=False, click_type=click)
                    time.sleep(0.5)
                    self.tl_api.mouse_sim_click(1284, 870, isrange=False)
                    time.sleep(0.5)
                    return
        def quest_control():
            contract_name_list = my_list_info.contract_npc_info[self.npc_name]["contract"]
            contract_list = getattr(my_list_info,contract_name_list)
            for task in self.tl_api.af_api.api_GetTasks(1):
                if task.m_Name not in contract_list:
                    return task.m_Name
            return False

        if not self.tl_api.af_api.api_GetTasks(1):
            print("没有委托任务")
            return py_trees.common.Status.FAILURE
        name = quest_control()
        if name():
            self.tl_api.find_text("Accepted Contracts", 1)
            time.sleep(0.5)
            find_text([name], 535, 182, 498, 615, click=1)
            time.sleep(0.5)
            self.tl_api.click_keyboard("y")
            time.sleep(0.5)
            return py_trees.common.Status.RUNNING
        else:
            return py_trees.common.Status.SUCCESS

        
        # if path_move.status == py_trees.common.Status.SUCCESS:
        #     return py_trees.common.Status.SUCCESS
        # elif path_move.status == py_trees.common.Status.RUNNING:
        #     return py_trees.common.Status.RUNNING
        # else:
        #     return py_trees.common.Status.FAILURE

    # 当行为从运行状态（Status.RUNNING）转换到非运行状态（Status.SUCCESS或Status.FAILURE）时，这个方法会被调用。通常用于进行一些清理工作。
    def terminate(self, new_status: py_trees.common.Status) -> None:
        pass

    # 法在行为树停止执行后被调用，用于释放资源。
    def shutdown(self) -> None:
        pass