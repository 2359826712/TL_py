import time
# 使用物品
def use_item_loop(self, item_name, use_num=1, use_type=0):
    '''
    item_name:要使用的物品名称;\n
    use_num: 使用数量; 默认1(使用1次)\n
    use_type:使用类型; 默认0(直接使用)  1(确认才能使用的物品);\n
    '''
    dest_id = self.af_api.api_GetLocalPlayer().m_id
    dest_x = self.af_api.api_GetLocalPlayer().m_x
    dest_y = self.af_api.api_GetLocalPlayer().m_y
    dest_z = self.af_api.api_GetLocalPlayer().m_z

    def get_count(num, count):
        if num < count:
            return num
        else:
            return count

    if not self.af_api.api_get_inventory():
        print("查询物品失败")
        return False
    
    for k in self.af_api.api_get_inventory():
        if k.m_name == item_name:
            print(f"使用物品 {item_name}")
            if use_type == 0:
                self.af_api.API_UseConsumable(k.m_id, k.m_id2, dest_id, dest_x, dest_y, dest_z)
                time.sleep(0.5)
                break
            elif use_type == 1:
                my_count = get_count(use_num, k.m_count)
                self.af_api.API_UseConsumableWithQuantity(k.m_id, my_count)
                time.sleep(0.5)