import time

from tlapi import TLApi


def execute_tasks(n, tl_api: TLApi):
    if tl_api.in_dungeon():
        tl_api.teleport("B")
        return
    # 对话剧情处理
    if tl_api.af_api.api_GetLocalPlayer().m_isAnimation:
        tl_api.clear_animation("f")
        return

    # 装备列表
    item_list = [
        ("Ragere", "Weapon", "Sword", "Broadsword of the Resistance"),  # 大剑
        ("Rachel", "Armor", "Hat", "Visor of the Resistance"),  # 头盔
        ("Rachel", "Armor", "Gloves", "Gauntlets of the Resistance"),  # 手套
        ("Rachel", "Armor", "Pants", "Greaves of the Resistance"),  # 裤子
    ]

    # 判断装备是否穿戴
    def item_equipment():
        for k in item_list:
            if not tl_api.is_equipment(k[3]):
                return False
        return True

    # 强化装备
    def upgrade_equipment():
        # 强化装备
        upgrade_list = {
            "Broadsword of the Resistance": 6,
            "Visor of the Resistance": 7,
            "Gauntlets of the Resistance": 6,
            "Greaves of the Resistance": 6,
            "Rutaine's Ring of Wonder": 7,
        }
        tl_api.strengthen_equipment(upgrade_list)

        if (
            tl_api.find_text("Equipment Enchanting")
            and tl_api.find_text("Level Up")
            and tl_api.find_text("Transfer")
        ):
            tl_api.click_keyboard("esc")
            time.sleep(1)

    # 强化技能
    def upgrade_skill():
        skill_list = {
            "Strafing": 7,
            "Nature's Blessing": 9,
            "Robust Constitution": 11,
            "Vital Force": 8,
            "Cold Warrior": 6,
            "Victor's Morale": 6,
            "Zephyr's Nock": 6,
            "Earth's Blessing": 8,
            "Devastating Smash": 6,
        }
        # tl_api.skill_update(skill_list)

    # 传送点开启
    def open_TP():
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 not in (
            "The Raging Wilds",
            "Canina Village",
            "Grayclaw Forest",
            "Akidu Valley",
        ):
            tl_api.teleport("The Raging Wilds")
            return
        tl_api.path_move_position(-113739.59375, 477462.34375, -33030.4765625)
        tl_api.active_npc("Waypoint")
        time.sleep(2)
        tl_api.clear_animation("esc")
        time.sleep(2)

    def open_TP1():
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 not in (
            "Akidu Valley",
            "Canina Village",
        ):
            tl_api.teleport("Canina Village")
            return
        if (
            tl_api.path_move_position(-87428.3515625, 488103.0625, -34094.05859375)
            == False
        ):
            return
        tl_api.active_npc("Waypoint")
        time.sleep(2)
        tl_api.clear_animation("esc")
        time.sleep(2)

    def move(x, y, z):
        if (
            tl_api.get_point_distance(
                tl_api.af_api.api_GetLocalPlayer().m_x,
                tl_api.af_api.api_GetLocalPlayer().m_y,
                tl_api.af_api.api_GetLocalPlayer().m_z,
                x,
                y,
                z,
            )
            > 100
        ):
            if not tl_api.path_move_position(x, y, z):
                return False
            time.sleep(0.1)
        return True

    if n == 1:
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 == "Hidden Hall":
            tl_api.teleport("The Raging Wilds")
            return
        if not tl_api.is_waypoint_open("Canina Village"):
            open_TP()
            return
        
        # 领取奖励
        if not tl_api.item_is_got("Gauntlets of the Resistance"):
            tl_api.receive_the_reward(7, 2)
            return
        if not tl_api.item_is_got("Greaves of the Resistance"):
            tl_api.receive_the_reward(8, 2)
            return
        
        if tl_api.item_level("Ironclad Plate Gauntlets") < 6:
            print("老 手 套 强 化 等 级 小 于 6")
            tl_api.strengthen_equipment({"Ironclad Plate Gauntlets" : 6})
        if tl_api.item_level("Ironclad Plate Greaves") < 6:
            print("老 裤 子 强 化 等 级 小 于 6")
            tl_api.strengthen_equipment({"Ironclad Plate Greaves" : 6})
            
        # 穿戴装备
        if not item_equipment():
            for k in item_list:
                if not tl_api.is_equipment(k[3]):
                    tl_api.wear_equipment(k[3], tl_api.af_api.api_GetLocalPlayer().m_weaponIndex)
                    time.sleep(1)
            return
        tl_api.transfer_item("Gauntlets of the Resistance", "Ironclad Plate Gauntlets")
        tl_api.transfer_item("Greaves of the Resistance", "Ironclad Plate Greaves")

        # 强化装备
        upgrade_equipment()

        # 强化技能
        upgrade_skill()

        if not tl_api.is_waypoint_open("Akidu Valley"):
            open_TP1()
            return
        if tl_api.af_api.api_GetLocalPlayer().m_areaName_utf8 not in "Akidu Valley":
            tl_api.teleport("Akidu Valley")
        if not move(-87228.484375, 487843.34375, -34108.73046875):
            return
        tl_api.active_npc("Benny")
        time.sleep(1)
        tl_api.find_text("Great to see you again!", 1)
        return
