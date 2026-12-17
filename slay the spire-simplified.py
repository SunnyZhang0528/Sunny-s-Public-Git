"""简化版杀戮尖塔：人物状态、敌人、卡牌结构、全局牌库、抽牌系统与回合循环。"""

import builtins
import random
import time
from dataclasses import dataclass
from enum import Enum

_original_print = builtins.print


def print(*args, **kwargs):
    """输出一行后停顿 0.5 秒，让文字逐行显示。"""
    _original_print(*args, **kwargs)
    time.sleep(0.5)


class CardType(Enum):
    ATTACK = "攻击"
    SKILL = "技能"


@dataclass
class Player:
    max_hp: int
    current_hp: int
    max_energy: int
    current_energy: int = 0
    block: int = 0  # 当前格挡，战斗中动态变化


@dataclass
class Enemy:
    current_hp: int
    strength: int = 0


@dataclass
class Card:
    name: str
    card_type: CardType
    cost: int = 0
    value: int = 0  # 攻击牌的伤害数值
    block: int = 0  # 获得的格挡
    draw_count: int = 0
    reflect: int = 0
    hp_loss: int = 0
    description: str = ""


# 全局牌库：所有可能出现的牌，按名称索引。
# 数值参考《杀戮尖塔2》卡牌资料（slaythespire2.net / sts2.info）。
CARD_LIBRARY: dict[str, Card] = {
    "防御": Card("防御", CardType.SKILL, cost=1, block=5, description="获得5点格挡。"),
    "打击": Card("打击", CardType.ATTACK, cost=1, value=6, description="造成6点伤害。"),
    "剑柄打击": Card(
        "剑柄打击", CardType.ATTACK, cost=1, value=9, draw_count=1,
        description="造成9点伤害。抽1张牌。",
    ),
    "耸肩无视": Card(
        "耸肩无视", CardType.SKILL, cost=1, block=8, draw_count=1,
        description="获得8点格挡。抽1张牌。",
    ),
    "重锤": Card("重锤", CardType.ATTACK, cost=3, value=32, description="造成32点伤害。"),
    "血墙术": Card(
        "血墙术", CardType.SKILL, cost=2, block=16, hp_loss=2,
        description="失去2点生命。获得16点格挡。",
    ),
    "愤怒": Card(
        "愤怒", CardType.ATTACK, cost=0, value=6,
        description="造成6点伤害。",
    ),
}

# 游戏资料中的原名是“血墙”，这里兼容“血墙术”的叫法
CARD_ALIASES = {"血墙": "血墙术"}


def get_card(name: str) -> Card:
    """按名称从牌库取牌（返回同一张 Card 模板）。"""
    return CARD_LIBRARY[CARD_ALIASES.get(name, name)]


def build_initial_deck() -> list[Card]:
    """3张打击、3张防御，以及4张从其余牌中随机选取的牌（可重复）。"""
    deck = [get_card("打击")] * 3 + [get_card("防御")] * 3
    other_names = [name for name in CARD_LIBRARY if name not in ("打击", "防御")]
    deck.extend(get_card(random.choice(other_names)) for _ in range(4))
    return deck


# 示例：人物与敌人初始状态
player = Player(max_hp=80, current_hp=80, max_energy=3)
enemy = Enemy(current_hp=80)

# 玩家当前卡组，开始游戏时生成
deck: list[Card] = []

# 战斗中的三个牌堆
draw_pile: list[Card] = []
hand: list[Card] = []
discard_pile: list[Card] = []


def draw_one() -> Card | None:
    """从抽牌堆随机抽一张；抽牌堆空时，把弃牌堆全部移回抽牌堆。"""
    if not draw_pile:
        if not discard_pile:
            return None
        draw_pile.extend(discard_pile)
        discard_pile.clear()
    return draw_pile.pop(random.randrange(len(draw_pile)))


def draw_cards(count: int) -> list[Card]:
    """抽 count 张牌加入手牌，返回本次抽到的牌。"""
    drawn: list[Card] = []
    for _ in range(count):
        card = draw_one()
        if card is None:
            break
        hand.append(card)
        drawn.append(card)
    return drawn


# 当前回合数，从 1 开始计数
turn_count = 0

# 敌人意图按 连击 -> 蓄力 -> 重击 循环
INTENTS = ("连击", "蓄力", "重击")
enemy_intent = ""


def describe_intent() -> str:
    """描述当前意图，并把力量计入攻击伤害。"""
    if enemy_intent == "连击":
        damage = 1 + enemy.strength
        return f"连击（1+{enemy.strength}={damage} 点伤害 ×3）"
    if enemy_intent == "蓄力":
        return "蓄力（力量 +2）"
    if enemy_intent == "重击":
        damage = 8 + enemy.strength
        return f"重击（8+{enemy.strength}={damage} 点伤害）"
    return enemy_intent


def start_turn() -> list[Card]:
    """回合开始：回合数+1，确定敌人意图，清空格挡，恢复能量，抽5张牌。"""
    global turn_count, enemy_intent
    turn_count += 1
    enemy_intent = INTENTS[(turn_count - 1) % len(INTENTS)]
    player.block = 0
    player.current_energy = player.max_energy
    return draw_cards(5)


def take_damage(amount: int) -> None:
    """敌人攻击玩家：先用格挡抵消，剩余伤害扣血。"""
    blocked = min(player.block, amount)
    player.block -= blocked
    damage = amount - blocked
    player.current_hp = max(0, player.current_hp - damage)
    print(
        f"敌人攻击造成 {amount} 点伤害，格挡抵消 {blocked} 点，"
        f"玩家失去 {damage} 点生命。"
    )
    check_game_over()


def enemy_attack(base: int, hits: int = 1) -> None:
    """每次攻击附加敌人当前力量。"""
    for _ in range(hits):
        take_damage(base + enemy.strength)


def enemy_act() -> None:
    """按本回合意图行动，并说明攻击计算方式。"""
    if enemy_intent == "连击":
        damage = 1 + enemy.strength
        print(f"敌人发动连击：每次 1+{enemy.strength}={damage} 点伤害，共 3 次。")
        enemy_attack(1, hits=3)
    elif enemy_intent == "蓄力":
        print("敌人发动蓄力：力量 +2。")
        enemy.strength += 2
        print(f"敌人力量提升到 {enemy.strength}。")
    elif enemy_intent == "重击":
        damage = 8 + enemy.strength
        print(f"敌人发动重击：8+{enemy.strength}={damage} 点伤害。")
        enemy_attack(8)


def end_turn() -> None:
    """回合结束：手牌进入弃牌堆，然后敌人按意图行动。"""
    discard_pile.extend(hand)
    hand.clear()
    enemy_act()


def play_card(index: int) -> bool:
    """按 1 起始编号打出一张手牌，返回是否成功。"""
    if index < 1 or index > len(hand):
        print("无效的手牌编号。")
        return False

    card = hand[index - 1]
    if card.cost > player.current_energy:
        print(f"能量不足：{card.name} 需要 {card.cost} 点能量，当前只有 {player.current_energy} 点。")
        return False

    player.current_energy -= card.cost
    hand.pop(index - 1)

    if card.card_type is CardType.ATTACK:
        enemy.current_hp = max(0, enemy.current_hp - card.value)
        print(f"你打出 {card.name}，对敌人造成 {card.value} 点伤害。")
    else:
        print(f"你打出 {card.name}。")
    if card.block:
        player.block += card.block
        print(f"你获得 {card.block} 点格挡。")
    if card.hp_loss:
        player.current_hp = max(0, player.current_hp - card.hp_loss)
        print(f"你失去 {card.hp_loss} 点生命。")
    if card.draw_count:
        drawn = draw_cards(card.draw_count)
        print(f"你抽了 {len(drawn)} 张牌。")

    discard_pile.append(card)
    check_game_over()
    return True


def print_player_status() -> None:
    """用中文显示玩家状态，不显示最大生命值。"""
    print(f"玩家：当前血量 {player.current_hp}，当前能量 {player.current_energy}，格挡 {player.block}")


def print_status() -> None:
    """结算后显示玩家、敌人和三个牌堆的状态。"""
    print_player_status()
    print(f"敌人：当前血量 {enemy.current_hp}，力量 {enemy.strength}")
    print(f"抽牌堆 {len(draw_pile)} 张，手牌 {len(hand)} 张，弃牌堆 {len(discard_pile)} 张。")
    print("当前手牌：")
    for i, card in enumerate(hand, 1):
        print(f"{i}. {card.name}（{card.card_type.value}，{card.cost}费）：{card.description}")


def check_game_over() -> None:
    """玩家死亡判负，敌人死亡判胜，并结束游戏。"""
    if player.current_hp <= 0:
        print_status()
        print("游戏失败：玩家生命值归零。")
        raise SystemExit
    if enemy.current_hp <= 0:
        print_status()
        print("游戏成功：敌人被击败。")
        raise SystemExit


if __name__ == "__main__":
    print_player_status()
    while True:
        command = input("输入 start 开始游戏：").strip().lower()
        if command == "start":
            break
        print("未识别的输入，请输入 start。")

    deck = build_initial_deck()
    print(f"当前卡组共 {len(deck)} 张：")
    for i, card in enumerate(deck, 1):
        print(f"{i}. {card.name}（{card.card_type.value}，{card.cost}费）")

    draw_pile.clear()
    hand.clear()
    discard_pile.clear()
    draw_pile.extend(deck)

    while True:
        start_turn()
        print(f"\n第 {turn_count} 回合开始")
        print_player_status()
        print(f"敌人：当前血量 {enemy.current_hp}，力量 {enemy.strength}，意图：{describe_intent()}")
        print(f"抽牌堆 {len(draw_pile)} 张，手牌 {len(hand)} 张，弃牌堆 {len(discard_pile)} 张。")
        print("手牌：")
        for i, card in enumerate(hand, 1):
            print(f"{i}. {card.name}（{card.card_type.value}，{card.cost}费）：{card.description}")

        while True:
            command = input("输入数字（或 command=数字）出牌，end 结束回合，quit 退出游戏：").strip().lower()
            if command == "end":
                end_turn()
                break
            if command == "quit":
                print("游戏结束。")
                raise SystemExit

            if command.isdigit():
                index = int(command)
            elif command.startswith("command=") and command[8:].isdigit():
                index = int(command[8:])
            else:
                print("未识别的输入，请输入数字、end 或 quit。")
                continue

            if play_card(index):
                print("出牌结算：")
                print_status()
