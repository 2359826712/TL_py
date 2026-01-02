import time
# from tlapi import TLApi

# 区域传送 --- 胡健
def teleport_loop(tl_api, area_name):
    def waypoint():
        list = tl_api.get_sorted_list('Waypoint')
        if list and tl_api.point_distance(list[0].m_x, list[0].m_y, list[0].m_z, n=3) < 5000:
            return True
        return False
    
    def update_teleport(x):
        count = 0
        for i in range(30):
            # 没有传送技能
            if tl_api.af_api.api_GetLocalPlayer().m_castID == 0:
                print("传 送 动 作 停 止, 判 断 仇 恨 怪")
                # tl_api.click_keyboard('v')
                tl_api.hit_hatred_monster()
                count += 1
                if count >= 2:
                    break
            time.sleep(0.5)
        
        if tl_api.af_api.api_GetLocalPlayer().m_x != x and waypoint():
            time.sleep(0.5)
            print('传送完成')
            return True
        else:
            print('传送失败')
            return False
  
    # # 金币少于10w 且 等级大于30 放弃传送
    # if tl_api.af_api.api_GetCurrency(0)
    if tl_api.af_api.api_GetCurrency(0) <= 20000 and tl_api.af_api.api_GetLocalPlayer().m_level > 30 and area_name != "B":
        print(" \n 连续被杀，当前金币少于 20000 , 停止传送 ，暂时请手动领取金币，重启脚本 \n")
        tl_api.stop_script()
        return True
    
    # 判断地区是否在列表
    def check_region():
        for key, area_info in enumerate(tl_api.arealist):
            if area_name in area_info:
                return area_info
        return False
    
    # 打开地图传送
    def open_map_teleport():
        # 是否有确认传送提示
        if tl_api.find_png("teleport\\Free Move.bmp"):
            tl_api.click_keyboard('y')
            time.sleep(1)
            return True
        if tl_api.find_png("teleport\\Move.bmp"):
            tl_api.click_keyboard('y')
            time.sleep(1)
            return True
        # 是否有指定地图标签
        if not tl_api.find_png(f"teleport\\{area_name}_select.bmp", 1):
            # 是否打开地图
            if not tl_api.find_png("teleport\\Map.bmp"):
                tl_api.click_keyboard('m')
                time.sleep(0.5)
                return False
            if tl_api.find_png("teleport\\area_close.bmp", 1):
                time.sleep(0.5)
                return False
            # 点击搜索地图
            tl_api.mouse_sim_click(266,243)
            tl_api.paste_text(area_name)
            tl_api.click_keyboard('enter')
            return False
        # 查找传送石点击
        time.sleep(2)
        tl_api.find_png("teleport\\Favorite.bmp", 1)
        time.sleep(1)
        tl_api.mouse_sim_click(tl_api.arealist[area_name][1], tl_api.arealist[area_name][2], isrange=False)
        # if not tl_api.find_png(f"teleport\\{area_name}.bmp", 1):
        #     tl_api.find_png("teleport\\Favorite.bmp", 1)
        time.sleep(0.5)
        return False

    # 回程技能传送
    def teleport_B():
        for i in range(3):
            if tl_api.find_png("teleport\\Accept.bmp"):
                tl_api.click_keyboard('y')
                time.sleep(0.2)
                return
            tl_api.click_keyboard('b')
            time.sleep(0.5)
    
    # 关闭地图
    def close_map():
        for i in range(5):
            if not tl_api.find_png("teleport\\Map.bmp"):
                break
            tl_api.click_keyboard('esc')
            time.sleep(1)

    current_x = tl_api.af_api.api_GetLocalPlayer().m_x
    last_time = time.time()
    tl_api.close_animation_ui()
    while True:
        if time.time() - last_time > 25:
            close_map()
            print("传送超时")
            return False
        if tl_api.af_api.api_GetLocalPlayer().m_hp == 0:
            close_map()
            return False
        # 判断是否回城传送
        if area_name == "B":
            teleport_B()
            break
        if not check_region():
            print("传送地图定义错误")
            return False
        # 打开地图传送
        if open_map_teleport():
            break
    return update_teleport(current_x)


