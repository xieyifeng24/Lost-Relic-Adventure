"""Stone guardian encounter. The caller owns the player, inventory and shared item effects."""
import random

BOSS_HP = 200
MIN_ROUNDS = 5

# Replace None entries with (stable_id, question, accepted_answers, true_value, target).
# target must be "hp" or "san". Guide clues should use the same stable_id.
RIDDLE_SLOTS = [None] * 20
DEMO_RIDDLES = [
    ("echo", "我没有嘴，却把你最后说的话还给你。我是什么？", ("回声", "echo"), 12, "san"),
    ("map", "我把整座森林折进口袋，可我的树从不长叶。我是什么？", ("地图", "map"), 14, "hp"),
    ("shadow", "火把在你身后时，我先于你进门；火把一灭，我就消失。", ("影子", "shadow"), 10, "san"),
    ("name", "它属于你，同行的人却比你更常喊它。", ("名字", "姓名", "name"), 13, "san"),
    ("steps", "过桥时每走一步，你就在雪上多留下一个什么？", ("脚印", "足迹", "footprint"), 11, "hp"),
]


def battle(player, open_bag, riddles=None, *, rng=None):
    """open_bag(player, riddle_id) uses an item or shows a purchased clue.
    Read equipped stats from player.attack/defense. Using 'cloak' must consume it
    in inventory and set player.cloak_active = True. Return to resume the same turn.
    Returns 'victory', 'hp_defeat', or 'san_defeat' for the caller's game record.
    """
    pool = [r for r in (RIDDLE_SLOTS if riddles is None else riddles) if r is not None]
    if not pool:
        raise ValueError("Fill RIDDLE_SLOTS or pass a riddle bank before starting.")
    for key, question, answers, value, target in pool:
        if not key or not question or not answers or isinstance(answers, str) or value <= 0 or target not in ("hp", "san"):
            raise ValueError("Invalid riddle entry.")
    rng = rng or random.Random()
    deck = []
    remaining = BOSS_HP
    turn = 0
    print("石像从宝箱前起身。五道石环扣住它的心口，每问一题，便松开一道。")
    while remaining > 0 and player.hp > 0 and player.san > 0:
        turn += 1
        if not deck:
            deck = pool.copy()
            rng.shuffle(deck)
        key, question, answers, value, target = deck.pop()
        print(f"\n第 {turn} 轮 | 守卫 HP {remaining} | HP {player.hp} | San {player.san}")
        print(f"守卫先手：{question} 〔真实值 {value}，失误伤害目标 {target.upper()}〕")
        while True:
            reply = input("输入答案，/bag 打开背包，/skip 放弃：").strip().casefold()
            if reply == "/bag":
                open_bag(player, key)
                if player.hp <= 0 or player.san <= 0:
                    break
                continue
            if not reply:
                continue
            if reply != "/skip" and reply in {a.strip().casefold() for a in answers}:
                damage = value + player.attack
                floor = 1 if turn < MIN_ROUNDS else 0
                after = max(floor, remaining - damage)
                print(f"石面迸裂，守卫失去 {remaining - after} HP。")
                if floor and remaining - damage < 1:
                    print("未解开的石环护住了最后 1 HP。")
                remaining = after
            elif getattr(player, "cloak_active", False):
                player.cloak_active = False
                print("斗篷替你承下这一击，随即化作灰烬。")
            else:
                damage = max(0, value - player.defense)
                before = getattr(player, target)
                after = max(0, before - damage)
                setattr(player, target, after)
                print(f"守卫反击。{target.upper()} 减少 {before - after}。")
            break
    if player.hp <= 0:
        print("你知道答案了。可撑在石砖上的手臂先弯了下去。最后一枚金币滚过门槛，你再也够不到它。")
        return "hp_defeat"
    if player.san <= 0:
        print("你的脚步依然稳健。守卫问你叫什么，你却报出了一枚金币的价钱。你在宝箱旁坐下，开始等下一个人来回答。")
        return "san_defeat"
    print("石像守卫跪倒，指节一块块脱落。胸腔裂开，金币泻满台阶，一只刻着你名字的匣子露了出来。")
    print("你终于找到了失落的遗物。匣中还有一封信，开头正是那句引你离家的问候。")
    print("信在第一个谜面处断了。你伸手补上答案，才发现新旧两行字里的错别字，连少掉的那一点都一模一样。")
    print("来时你连地图都拿反过；现在闭着眼，也能画出渡口，讲清每一道谜底。你把地图翻过来，在背面画下了回去的路。")
    print("下山时，林中有一户人家尚未熄灯。你的口袋里，还剩一只空信封。")
    return "victory"


if __name__ == "__main__":
    from types import SimpleNamespace

    def demo_bag(player, key):
        clues = player.clues
        print("已购线索：", clues.get(key, "本题尚未购买线索"))
        print("背包：", player.items)
        item = input("输入 food 或 cloak 使用，直接回车返回：").strip()
        if item in player.items:
            player.items.remove(item)
            if item == "food":
                player.hp = min(60, player.hp + 10)
            elif item == "cloak":
                player.cloak_active = True

    hero = SimpleNamespace(hp=60, san=50, attack=25, defense=3,
                           items=["food", "cloak"], clues={"echo": "听一听山谷。"})
    battle(hero, demo_bag, DEMO_RIDDLES)
