import time
# 指定完成子任务
def designated_task_loop(self):
    my_list = {
        "Queen's Blessing" : [1],
        "Monster Researcher's Requests" :[0],
        "The Voice Behind the Mask" : [0, 1]
    }

    # 白天任务表
    day_list = {
        "Danger Within Peace" : [1, 2],
        "For the Ally's Rests" : [1, 2, 3, 4, 5],
        "War of Trees and Stones" : [0],
        "To the Highest Point" : [1, 2],
    }

    # 晚上任务表
    night_list = {
        "Danger Within Peace" : [0],
        "For the Ally's Rests" : [0],
        "War of Trees and Stones" : [1],
    }
    if not self.af_api.api_GetLocalPlayer():
        print("获取人物信息失败...")
        return None, None
    
    # if self.af_api.api_GetLocalPlayer().m_level in range(36, 38):
    #     if not self.GetTaskByID("Sands that Make Money", 2):
    #         return None, None
        
    #     # 查询未完成的指定任务和子任务
    #     for my_task, value in my_list.items():
    #         for task_id in value:
    #             if not self.GetTaskByID(my_task, task_id):
    #                 return my_task, task_id + 1

    # if self.af_api.api_GetLocalPlayer().m_level in range(42, 45):
    #     if not self.GetTaskByID("Story of That Day",1):
    #         return None, None
        
    #     if self.af_api.api_GetLocalPlayer().m_isDaytime:
    #         # 查询白天任务表中未完成的指定任务和子任务
    #         for my_task, value in day_list.items():
    #             for task_id in value:
    #                 if not self.GetTaskByID(my_task, task_id):
    #                     return my_task, task_id + 1
    #     else:
    #         # 查询晚上任务表中未完成的指定任务和子任务
    #         for my_task, value in night_list.items():
    #             for task_id in value:
    #                 if not self.GetTaskByID(my_task, task_id):
    #                     return my_task, task_id + 1
    return None, None