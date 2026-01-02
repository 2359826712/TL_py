import os
import time

from tlapi import TLApi

QUESTPATH = f'{os.getcwd()}\\resource'


def contract_quest(tl_api: TLApi):

    contract_list = [
        "Forest Watchers",
        # "How to Raid Monsters",
        "Purelight Hill Vegetation Study",
    ]
    contract_list_2 = [
        "Shattered Temple Device",
        "A Weapon Crafter's Favor", 
    ]

    get_contract = tl_api.af_api.api_GetTasks(1)
 
    if get_contract:

        for contract in get_contract:
            if contract.m_Name in contract_list:
                print("开始山丘委托任务")
                if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 not in ("Purelight Tower 1F", "Purelight Tower 2F","Purelight Tower","Purelight Hill"):
                    tl_api.teleport("Purelight Tower")
                    return
                if contract.m_Name == "Forest Watchers":
                    print("执行 Forest Watchers")
                    point = [
                        [-386240.21875, 490563.34375, -42331.5859375]
                    ]
                    tl_api.gather_item("Mana Recording Device",10,point)
                    return
                
                if contract.m_Name == "How to Raid Monsters":
                    print("执行 How to Raid Monsters")
                    def callable():
                        mos = tl_api.get_sorted_list(["Old Purification Stone","Purified Branch"])
                        if mos and tl_api.target_distance(mos[0]) < 2.5:
                            return True
                        return False
                    mos = tl_api.get_sorted_list(["Old Purification Stone","Purified Branch"])
                    mos2 = tl_api.get_sorted_list(["Purified Branch"])
                    if mos2:
                        if tl_api.point_distance(mos2[0].m_x,mos2[0].m_y,mos2[0].m_z,n=3)>300:
                            tl_api.path_move_position(mos2[0].m_x,mos2[0].m_y,mos2[0].m_z,callable)
                            print("到达Purified Branch返回")
                            return
                        tl_api.active_npc("Purified Branch")
                        tl_api.wait_for_active()
                        return

                    mos1 = tl_api.get_sorted_list(["Old Purification Stone"])
                    if mos:
                        if mos1:
                            for k in tl_api.get_sorted_list(20):
                                if k.m_hateTarget == mos1[0].m_id or k.m_hateTarget == tl_api.af_api.api_GetLocalPlayer().m_id and k.m_hp !=0:
                                    tl_api.attack_target(k)
                                    print("攻击返回")
                                    return
                            if tl_api.point_distance(mos1[0].m_x,mos1[0].m_y,mos1[0].m_z)>200:
                                tl_api.path_move_position(mos1[0].m_x,mos1[0].m_y,mos1[0].m_z,callable)
                                print("到达Old Purification Stone返回")
                                return
                            tl_api.active_npc("Old Purification Stone")
                            tl_api.wait_for_active()
                    else:
                        tl_api.path_move_position(-384685.875, 472152.53125, -45849.2578125,callable)
                    return
                
                if contract.m_Name == "Purelight Hill Vegetation Study":
                    print("执行 Purelight Hill Vegetation Study")
                    point = [
                        [-351714.84375, 440121.96875, -45084.39453125],
                        [-341467.875, 432375.40625, -46362.2734375],
                        [-342916.59375, 424034.125, -45781.9375],
                        [-371247.625, 437312.9375, -43988.2734375],
                        [-373165.75, 457796.59375, -44975.33984375],
                        [-377842.40625, 476108.78125, -45902.7578125],
                        [-377837.4375, 489912.90625, -46279.03125],
                        [-361771.0625, 494195.59375, -45634.2734375],
                        [-358711.125, 473290.90625, -43887.55859375],
                        [-352128.34375, 470770.9375, -43488.83203125]
                    ]
                    gather_list = ["Startree","Medicinal Mushroom","Gigantic Moonstone","Moonstone","Wild Herb","Bloomed Wild Herb"]
                    tl_api.gather_item(gather_list,10,point)
                    return
        print(12)
        for contract in get_contract:
            if contract.m_Name in contract_list_2 and not tl_api.check_current_schedule("Shattered Temple"):
                print("开始神庙委托任务")
                if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Shattered Temple":
                    tl_api.teleport("Shattered Temple")
                    return
                if "A Weapon Crafter's Favor" in contract.m_Name:
                    print("执行 A Weapon Crafter's Favor")
                    point = [
                        [-320063.84375, 471415.78125, -51442.13671875],
                        [-329004.09375, 495028.0625, -50746.17578125],
                        [-322126.59375, 498891.9375, -50486.140625],
                        [-309437.25, 478321.15625, -50896.72265625]
                    ]
                    if abs(tl_api.af_api.api_GetLocalPlayer().m_z) > 46577.66796875 or tl_api.point_distance(-303438.3125, 459439.40625, -45508.90625, n=1) < 200:
                        point = [
                            [-304062.21875, 461828.1875, -48072.6015625]
                        ]
                        tl_api.fly_moving(point)
                        return
                    gather_List_1 = ["Startree","Medicinal Mushroom","Gigantic Moonstone","Moonstone","Wild Herb","Bloomed Wild Herb"]
                    tl_api.gather_item(gather_List_1,10,point)
                    tl_api.hit_hatred_monster()
                    return
                if "Shattered Temple Device" in contract.m_Name:
                    print("执行 Shattered Temple Device")
                    mana = tl_api.get_sorted_list("Mana Recording Device")
                    if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Shattered Temple":
                        tl_api.teleport("Shattered Temple")
                        return
                    
                    if tl_api.point_distance(-304772.3125, 461043.5625, -45799.6171875,n=3)<200 or tl_api.point_distance(-304863.1875, 461123.8125, -45880.26171875,n=3)< 200:
                        print("无法跳上去，飞下去重新开始")
                        point = [
                            [-304062.21875, 461828.1875, -48072.6015625]
                        ]
                        tl_api.fly_moving(point)
                        return
                    if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 != "Shattered Temple":
                        print("不在Shattered Temple 跑到初始点")
                        tl_api.path_move_position(-307222.4375, 465139.59375, -49179.640625)
                        return
                    if tl_api.point_distance(-307222.4375, 465139.59375, -49179.640625,n=3)>200 and (not mana or tl_api.target_distance(mana[0]) > 50) and abs(tl_api.af_api.api_GetLocalPlayer().m_z)>48172.8515625:
                        print("前往初始点")
                        tl_api.path_move_position(-307222.4375, 465139.59375, -49179.640625)
                        return
                    if abs(tl_api.af_api.api_GetLocalPlayer().m_z)>48172.8515625:
                        print("在初始点，钩第一个钩锁")
                        tl_api.use_grap_ring("Piton",0)
                        time.sleep(1)
                        return
                    if tl_api.point_distance(-306249.875, 462427.53125, -48072.8515625,n=3)>200 and 47572<abs(tl_api.af_api.api_GetLocalPlayer().m_z):   #  and (not mana or mana[0].m_distance > 45)
                        print("在Shattered Temple  距高度问题返回")
                        tl_api.path_move_position(-306249.875, 462427.53125, -48072.8515625)
                        return
                    if tl_api.point_distance(-305508.0625, 461604.21875, -45977.66796875,n=3)>200 and abs(tl_api.af_api.api_GetLocalPlayer().m_z)>46577.66796875:
                        print("墙下，钩第二个钩锁")
                        tl_api.use_grap_ring("Piton",0)
                        time.sleep(1)
                        return
                    if tl_api.point_distance(-305508.0625, 461604.21875, -45977.66796875,n=3)<500 and abs(tl_api.af_api.api_GetLocalPlayer().m_z)<46077.66796875:
                        print("钩第三个钩锁")
                        tl_api.use_grap_ring("Piton",1)
                        time.sleep(1)
                        return
                    if tl_api.point_distance(-305266.71875, 461110.3125, -45506.9375,n=3)<300:
                        if tl_api.point_distance(-305266.71875, 461110.3125, -45506.9375,n=3)> 200:
                            print("跑到起跳点")
                            tl_api.path_move_position(-305266.71875, 461110.3125, -45506.9375)
                            return
                        print("面向")
                        tl_api.af_api.api_FacingCoordinates(-304716.3125, 460906.09375, -45580.1484375)
                        time.sleep(0.5)
                        tl_api.click_keyboard("w",1)
                        time.sleep(0.4)
                        tl_api.click_keyboard("space")
                        time.sleep(0.2)
                        tl_api.click_keyboard("space")
                        time.sleep(0.2)
                        tl_api.click_keyboard("w",2)
                        time.sleep(0.5)
                        return
                    if tl_api.point_distance(-303438.3125, 459439.40625, -45508.90625,n=3)>200:
                        point = [
                            [-303333.5625, 459676.5625, -45678.7265625],
                            [-303152.0625, 459430.78125, -45616.7109375],
                            [-303438.3125, 459439.40625, -45508.90625]
                        ]
                        plist = tl_api.format_point(point)
                        index = tl_api.get_nearest_point(plist,m=3)
                        for i in range(index,len(point)):
                            if abs(tl_api.af_api.api_GetLocalPlayer().m_z)>abs(-45999.6171875):
                                return
                            tl_api.move_position(*point[i])
                    tl_api.active_npc("Mana Recording Device")
                    tl_api.wait_for_active()
                    return
