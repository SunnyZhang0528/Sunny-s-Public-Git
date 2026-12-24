"""贪吃蛇：方向键 / WASD 控制方向，R 键重新开始。"""

import random
from dataclasses import dataclass

import pygame

# 窗口与网格
WINDOW_WIDTH = 600
WINDOW_HEIGHT = 600
CELL_SIZE = 20
GRID_COLS = WINDOW_WIDTH // CELL_SIZE
GRID_ROWS = WINDOW_HEIGHT // CELL_SIZE

FPS = 60
MOVE_INTERVAL_MS = 120  # 每隔多少毫秒前进一格

BACKGROUND = (20, 24, 32)
GRID_COLOR = (32, 38, 50)
SNAKE_COLOR = (80, 220, 140)
SNAKE_HEAD_COLOR = (130, 245, 175)
FOOD_COLOR = (240, 90, 90)
TEXT_COLOR = (235, 240, 245)
FONT_NAME = "microsoftyahei"  # Windows 自带中文字体

MOVE_EVENT = pygame.USEREVENT + 1  # 自定义定时事件，与画面刷新分开
_FONT_CACHE: dict[int, pygame.font.Font] = {}

# 方向用网格位移表示：(dx, dy)，向右为 (1, 0)，向下为 (0, 1)
KEY_DIRECTIONS = {
    pygame.K_UP: (0, -1),
    pygame.K_w: (0, -1),
    pygame.K_DOWN: (0, 1),
    pygame.K_s: (0, 1),
    pygame.K_LEFT: (-1, 0),
    pygame.K_a: (-1, 0),
    pygame.K_RIGHT: (1, 0),
    pygame.K_d: (1, 0),
}


@dataclass
class GameState:
    """蛇身坐标以 (col, row) 表示，列表首元素是蛇头。"""

    snake: list[tuple[int, int]]
    direction: tuple[int, int]
    next_direction: tuple[int, int]  # 暂存按键方向，避免一次移动内连按两次造成掉头
    food: tuple[int, int] | None
    score: int = 0
    game_over: bool = False
    won: bool = False


def _get_font(size):
    """获取并缓存中文字体；系统缺字体时回退到 pygame 默认字体。"""
    if size not in _FONT_CACHE:
        try:
            _FONT_CACHE[size] = pygame.font.SysFont(FONT_NAME, size)
        except pygame.error:
            _FONT_CACHE[size] = pygame.font.Font(None, size)
    return _FONT_CACHE[size]


def init_game():
    """初始化游戏状态：蛇身坐标、食物、当前方向、分数、是否结束。"""
    head = (GRID_COLS // 2, GRID_ROWS // 2)
    snake = [head, (head[0] - 1, head[1]), (head[0] - 2, head[1])]
    return GameState(
        snake=snake,
        direction=(1, 0),
        next_direction=(1, 0),
        food=spawn_food(snake),
    )


def spawn_food(snake):
    """在未被蛇占据的格子上随机生成食物，返回网格坐标 (col, row)；棋盘已满返回 None。"""
    occupied = set(snake)
    empty = [
        (col, row)
        for row in range(GRID_ROWS)
        for col in range(GRID_COLS)
        if (col, row) not in occupied
    ]
    return random.choice(empty) if empty else None


def handle_input(event, state):
    """处理方向键 / WASD，改变蛇的移动方向（禁止直接 180 度掉头）。"""
    if state.game_over:
        return
    new_direction = KEY_DIRECTIONS.get(event.key)
    if new_direction is None:
        return
    if new_direction == (-state.direction[0], -state.direction[1]):
        return
    state.next_direction = new_direction


def update(state):
    """一次逻辑推进：移动蛇、检测碰撞、处理吃食物与加分。"""
    if state.game_over:
        return
    move_snake(state)
    if check_collision(state):
        state.game_over = True
    elif state.food is None:  # 棋盘已被蛇填满
        state.game_over = True
        state.won = True


def move_snake(state):
    """按当前方向前进一格；若吃到食物则变长。"""
    state.direction = state.next_direction
    head_col, head_row = state.snake[0]
    dx, dy = state.direction
    new_head = (head_col + dx, head_row + dy)

    ate_food = new_head == state.food
    state.snake.insert(0, new_head)
    if ate_food:
        state.score += 10
        state.food = spawn_food(state.snake)  # 棋盘填满时返回 None
    else:
        state.snake.pop()  # 没吃到就删除尾巴，保持长度不变


def check_collision(state):
    """判断蛇头是否撞墙或撞到自身，返回 bool（在 move_snake 之后调用）。"""
    head_col, head_row = state.snake[0]
    if not (0 <= head_col < GRID_COLS and 0 <= head_row < GRID_ROWS):
        return True
    # 未吃到食物时尾巴已在 move_snake 中弹出，因此允许进入原来的尾巴格
    return (head_col, head_row) in state.snake[1:]


def draw_game(screen, state):
    """绘制网格、蛇、食物、分数；游戏结束时显示结束提示。"""
    for col in range(1, GRID_COLS):
        x = col * CELL_SIZE
        pygame.draw.line(screen, GRID_COLOR, (x, 0), (x, WINDOW_HEIGHT))
    for row in range(1, GRID_ROWS):
        y = row * CELL_SIZE
        pygame.draw.line(screen, GRID_COLOR, (0, y), (WINDOW_WIDTH, y))

    if state.food is not None:
        col, row = state.food
        rect = (col * CELL_SIZE + 2, row * CELL_SIZE + 2, CELL_SIZE - 4, CELL_SIZE - 4)
        pygame.draw.rect(screen, FOOD_COLOR, rect, border_radius=4)

    # 从尾到头绘制，蛇头用更亮的颜色区分
    for index in range(len(state.snake) - 1, -1, -1):
        col, row = state.snake[index]
        color = SNAKE_HEAD_COLOR if index == 0 else SNAKE_COLOR
        rect = (col * CELL_SIZE + 1, row * CELL_SIZE + 1, CELL_SIZE - 2, CELL_SIZE - 2)
        pygame.draw.rect(screen, color, rect, border_radius=4)

    score_text = _get_font(26).render(f"得分: {state.score}", True, TEXT_COLOR)
    screen.blit(score_text, (12, 10))

    if state.game_over:
        overlay = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 160))
        screen.blit(overlay, (0, 0))

        title = "恭喜通关！" if state.won else "游戏结束"
        title_text = _get_font(48).render(title, True, TEXT_COLOR)
        tip_text = _get_font(26).render(f"得分: {state.score}   按 R 重新开始", True, TEXT_COLOR)
        screen.blit(title_text, title_text.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 - 30)))
        screen.blit(tip_text, tip_text.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 + 30)))


def main():
    pygame.init()
    screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
    pygame.display.set_caption("贪吃蛇")
    clock = pygame.time.Clock()
    pygame.time.set_timer(MOVE_EVENT, MOVE_INTERVAL_MS)

    state = init_game()
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r and state.game_over:
                    state = init_game()
                else:
                    handle_input(event, state)
            elif event.type == MOVE_EVENT:
                update(state)

        screen.fill(BACKGROUND)
        draw_game(screen, state)
        pygame.display.flip()
        clock.tick(FPS)

    pygame.time.set_timer(MOVE_EVENT, 0)
    pygame.quit()


if __name__ == "__main__":
    main()
