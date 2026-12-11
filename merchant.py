"""Chapter 2 ends here. Call visit_shop(player) once after crossing the river."""

# 临时测试价格：正式定价只改每行的金币数。
# 格式：背包物品 ID、显示名称、金币数、效果说明。
GOODS = [
    ("food", "食物", 5, "使用后恢复 10 HP"),
    ("painkiller", "止痛药", 12, "使用后恢复 30 HP"),
    ("wine", "酒", 5, "使用后恢复 5 SAN"),
    ("cigarettes", "香烟", 12, "使用后恢复 15 SAN"),
    ("dagger", "匕首", 10, "装备后攻击力 +2"),
    ("longsword", "长剑", 24, "装备后攻击力 +5"),
    ("shield", "盾牌", 10, "装备后防御力 +2"),
    ("armor", "全身护甲", 24, "装备后防御力 +5"),
    ("cloak", "隐身斗篷", 20, "使用一次，免疫 Boss 的下一次攻击，随后失效"),
]


def visit_shop(player):
    """player.gold 为整数；inventory.add_item(id) 成功返回 None/True，拒收返回 False。"""
    print("你爬上对岸。桥上的最后一块木板落进河里，岸边却响起一声门铃。")
    print("一间歪斜的小店亮起了灯。你推门进去，柜台后的人正给一枚金币量体温。")
    print("商人抬起头：“还热着。上一位客人明天才会来。”")
    print("“想进古堡？那里的宝箱会数钱。少一枚，它就喊你的名字。看看货吧，每样只一件。”")
    sold = set()
    while True:
        print(f"\n你的金币：{player.gold}")
        for number, (item_id, name, price, effect) in enumerate(GOODS, 1):
            status = "售罄" if item_id in sold else "余 1"
            print(f"{number}. {name} | {price} 金币 | {effect} | {status}")
        choice = input("输入商品序号，或输入 0 离店：").strip()
        if choice == "0":
            print("门铃又响了一声。你沿石阶向古堡走去。")
            return
        if choice not in "1 2 3 4 5 6 7 8 9".split():
            print("请输入 0 至 9 的单个数字。")
            continue
        item_id, name, price, _ = GOODS[int(choice) - 1]
        if item_id in sold:
            print("商人指了指空架子：“你已经拿走它了。”")
        elif player.gold < price:
            print(f"金币不足，还差 {price - player.gold} 枚。")
        elif player.inventory.add_item(item_id) is False:
            print("背包未能收下商品，本次交易取消。")
        else:
            player.gold -= price
            sold.add(item_id)
            print(f"{name}已放入背包，剩余 {player.gold} 金币。")


if __name__ == "__main__":
    from types import SimpleNamespace

    items = []
    demo = SimpleNamespace(gold=20, inventory=SimpleNamespace(add_item=items.append))
    visit_shop(demo)
    print("测试背包：", items)
