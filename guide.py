"""第一章结束后调用 visit_guide(player)。线索与商店物品共用 inventory.add_item(id)。"""
import random

CLUE_PRICE = 5  # 暂定统一单价，在此修改
MAX_CLUES = 10
CLUES = {}  # 正式题库到齐后填写：题目 ID -> 提示文字


def visit_guide(player, clues=None, *, rng=None):
    catalog = CLUES if clues is None else clues
    rng = random if rng is None else rng
    print("你穿过森林，听见前方的河声。路边有个人蹲在里程碑旁，把几封信一封封塞进自己的影子里。")
    print("你走近问路。他收起最后一封信，给你让出半块干燥的石头。")
    print("向导：“去古堡？我年轻时也去过。回来时带了满袋金币，却想不起守门人问我的第一句话。”")
    print("他摊开一叠封蜡的纸条：“这些年，我陆续想起了一些。你抽一封，我收一封的钱。”")
    print(f"每封 {CLUE_PRICE} 金币，最多买 {MAX_CLUES} 封。纸条各不相同，守卫会问哪道题，谁也说不准。")
    remaining = list(catalog)
    rng.shuffle(remaining)
    bought = 0
    while bought < MAX_CLUES and remaining:
        print(f"金币 {player.gold} | 已购 {bought}/{MAX_CLUES}")
        choice = input("1 随机买一封，0 离开：").strip()
        if choice == "0":
            break
        if choice != "1":
            print("请输入 1 或 0。")
            continue
        if player.gold < CLUE_PRICE:
            print(f"金币不足，还差 {CLUE_PRICE - player.gold} 枚。")
            break
        key = remaining[-1]
        if player.inventory.add_item("clue:" + key) is False:
            print("背包未能收下纸条，金币仍在你手里。")
            break
        remaining.pop()
        bought += 1
        player.gold -= CLUE_PRICE
        print(f"线索已放入背包：{catalog[key]}（剩余 {player.gold} 金币）")
    if bought == MAX_CLUES:
        print("向导收起余下的纸条：“十封了。剩下的，你得自己听。”")
    elif not remaining:
        print("向导翻过空空的手掌：“我手上暂时没有别的线索了。”")
    print("你转身走向河边。再回头时，里程碑旁只留着半块干燥的石头。")
    return bought


if __name__ == "__main__":
    from types import SimpleNamespace

    # 以下仅供试玩，沿用 Boss 试玩题的 ID。
    demo = {"echo": "山谷会把声音送回来。", "map": "想想能折进口袋的东西。",
            "shadow": "留意火把和你的相对位置。", "name": "陌生人第一次见面时常问这个。",
            "steps": "回头看看雪地上留下了什么。"}
    items = []
    hero = SimpleNamespace(gold=20, inventory=SimpleNamespace(add_item=items.append))
    visit_guide(hero, demo)
    print("背包内容：", items)
