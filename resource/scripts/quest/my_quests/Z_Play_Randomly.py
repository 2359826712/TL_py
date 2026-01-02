from tlapi import TLApi
import time
import random


def execute_tasks(quest_number, tl_api: TLApi):


    def move_random_point():
        x = tl_api.af_api.api_GetLocalPlayer().m_x
        y = tl_api.af_api.api_GetLocalPlayer().m_y
        z = tl_api.af_api.api_GetLocalPlayer().m_z
        random_point = tl_api.map.API_FindRandomPoint(x, y, z, 300, 4000)
        if not random_point:
            print("获 取 随 机 点 失 败 . . .")
            tl_api.face_move_random()
            return False
        return random_point
        # print(f"随机目标点：{random_point}")
        # tl_api.move_position(*random_point)

    def wait(index):
        for i in range(index):
            if random.randint(0,9)>=5:
                tl_api.hit_hatred_monster()
            time.sleep(1)
            

    level_city_list={
        "49":["Kastleton","Starlight Observatory Ruins","Vienta Village","Watcher's Post","Sanctuary Oasis","Canina Village","Purelight Tower","Golden Rye Pastures","Urstella Fields","Nesting Grounds","Blackhowl Plains"],
        "48":["Kastleton","Starlight Observatory Ruins","Vienta Village","Watcher's Post","Sanctuary Oasis","Canina Village","Golden Rye Pastures","Urstella Fields","Nesting Grounds","Blackhowl Plains"],
        "45":["Kastleton","Starlight Observatory Ruins","Vienta Village","Watcher's Post","Sanctuary Oasis","Golden Rye Pastures","Urstella Fields","Nesting Grounds","Blackhowl Plains"],
        "42":["Kastleton","Starlight Observatory Ruins","Vienta Village","Watcher's Post","Golden Rye Pastures","Urstella Fields","Nesting Grounds","Blackhowl Plains"],
        "21":["Kastleton","Starlight Observatory Ruins","Vienta Village","Golden Rye Pastures","Urstella Fields","Nesting Grounds"],
        "15":["Kastleton","Starlight Observatory Ruins","Golden Rye Pastures","Urstella Fields"],
        "10":["Kastleton","Golden Rye Pastures"],
        "2":["Kastleton",],
    }

    city_point_list={
        "Kastleton":[-469857.28125, 563054.375, -49735.25],
        "Starlight Observatory Ruins":[-341529.25, 557995.3125, -40312.12109375],
        "Vienta Village":[-272824.65625, 618907.0, -42291.6484375],
        "Watcher's Post":[-441797.21875, 426427.96875, -44347.203125],
        "Sanctuary Oasis":[-128023.484375, 571929.8125, -41666.6015625],
        "Canina Village":[-113491.1484375, 482210.28125, -33166.6796875],
        "Purelight Tower":[-355973.0, 457898.625, -41439.890625],
        "Golden Rye Pastures":[-422053.3125, 568749.8125, -47534.98828125],
        "Urstella Fields":[-374101.6875, 550744.5, -45610.48828125],
        "Nesting Grounds":[-324426.0625, 592752.1875, -46668.17578125],
        "Blackhowl Plains":[-441745.3125, 513378.96875, -48615.5625],
    }

    text_list=[
        "How does this Temple of Slaughter get through?",
        "How toimprove yourpersonal fighting ability?",
        "Ask thegreatgod to fly!!!",
        "how to play the game",
        "did the guild take me",
        "form a team",
        "im goiing to output",
        "lack of cost",
        "quick brush someboby",
        "find a partner work together as a team commissioncopy brushequipment",
        "teamup",
        "come to the village to fight",
        "what mechanism should be paid attention to in beating ants",
        "T2 when are you coming out?",
        "what equipment do you need to play tanks",
        "what is the best equipment for a bow arrow staff",
        "what is the weapon proficiency of the dagger",
        "is the sword equipped with a shield or output",
        "i'm tired of playing",
        "lots of big men",
        "the boss gave it to the freaks",
        "what weapon has good skin",
        "where do you get your skin",
        "what for me to upgrade to 50 ,then hit boss, wait for me",
        "wait for me to go to ke jin",
    ]

    key_list=[
        "p",
        "j",
        ".",
        "k",
        "i",
        "n",
        "f10",
        "f8",
        "o",
        "m",
        "r",
    ]

    city = None
    city_point = None
    random_point = None


    last_time = time.time()

    while True:
        if time.time() - last_time > 600:
            break

        if tl_api.af_api.api_GetLocalPlayer().m_level < 2:
            return False
        
        if tl_api.is_game_disconnected():
            print("游戏断开连接")
            return False
        
        if tl_api.af_api.api_GetLocalPlayer().m_hp == 0:
            print("角色死亡")
            tl_api.is_player_death()
            time.sleep(1)
            continue

        # 获取随机城市
        if not city:
            for k,v in level_city_list.items():
                if tl_api.af_api.api_GetLocalPlayer().m_level >= int(k):
                    print(f"城市{v}")
                    print(len(v))
                    random1 = random.randint(0,len(v)-1)
                
                    print(random1)
                    city=v[random1]
                    break
            continue

        # 传送
        if city not in tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8:
            print(f"传送至{city}")
            tl_api.teleport(city)
            time.sleep(1)
            if random.randint(0,1)==1 and tl_api.af_api.api_GetLocalPlayer().m_level>=20:
                print("随机发送短信")
                if city in ("Kastleton","Starlight Observatory Ruins","Vienta Village","Watcher's Post","Sanctuary Oasis","Canina Village","Purelight Tower"):
                    tl_api.click_keyboard("enter")
                    time.sleep(0.5)
                    msg_text = f"/a {text_list[random.randint(0,len(text_list)-1)]}"
                    tl_api.paste_text(msg_text)
                    time.sleep(0.5)
                    tl_api.click_keyboard("enter")
            # if random.randint(0,1)==1:
            #     for i in range(random.randint(0,2)):
            #         key1 = key_list[random.randint(0,len(key_list)-1)] 
            #         tl_api.click_keyboard(key1)
            #         time.sleep(random.randint(1,3))
            #         tl_api.click_keyboard(key1)
            #         time.sleep(random.randint(1,3))   
            continue


        # 获取城市随机路径
        if not city_point:
            for k,v in city_point_list.items():
                if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 == k:
                    city_point=v
                    break
            continue

        # 获取随机点
        if not random_point:
            random_point = tl_api.map.API_FindRandomPoint(*city_point, 500, 9000)
            print(f"随机目标点：{random_point}")
            if not random_point:
                city = None
                city_point = None
            continue
        
        if tl_api.point_distance(*random_point) > 200:
            def not_city():
                if city not in tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8:
                    return True
                return False
            print("移动至中心随机点")
            if not tl_api.path_move_position(*random_point, not_city):
                random_point = None
            if random.randint(0,1)==1:
                print("等待")
                wait(random.randint(0,60))
            if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 not in ("Golden Rye Pastures","Urstella Fields","Nesting Grounds","Blackhowl Plains"):
                # if random.randint(0,1)==1:
                #     target_list = tl_api.get_sorted_list(50)
                #     for i in range(random.randint(0,2)):
                #         if target_list:
                #             tl_api.attack_target(target_list[random.randint(0,len(target_list)-1)])
            # else:
                if random.randint(0,1)==1:
                    for i in range(random.randint(0,2)):
                        key1 = key_list[random.randint(0,len(key_list)-1)] 
                        tl_api.click_keyboard(key1)
                        time.sleep(random.randint(1,3))
                        tl_api.click_keyboard(key1)
                        time.sleep(random.randint(1,3))
                # else:
                #     for i in range(random.randint(0,2)):
                #         print("随机发送短信")
            continue

        if random.randint(0,9)>=5:
            for k in range(random.randint(0,10)):
                random_point1 = move_random_point()
                if random_point1:
                    if tl_api.point_distance(*random_point1) > 200:
                        print("移动至自身随机点")
                        tl_api.path_move_position(*random_point1)
                        if random.randint(0,1)==1:
                            print("等待")
                            wait(random.randint(0,30))
                    if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 in ("Golden Rye Pastures","Urstella Fields","Nesting Grounds","Blackhowl Plains"):
                        if random.randint(0,1)==1:
                            target_list = tl_api.get_sorted_list(50)
                            for i in range(random.randint(0,2)):
                                if target_list:
                                    tl_api.attack_target(target_list[0])
                    else:
                        if random.randint(0,1)==1:
                            for i in range(random.randint(0,2)):
                                key1 = key_list[random.randint(0,len(key_list)-1)] 
                                tl_api.click_keyboard(key1)
                                time.sleep(random.randint(1,3))
                                tl_api.click_keyboard(key1)
                                time.sleep(random.randint(1,3))
                        
        break








        
    