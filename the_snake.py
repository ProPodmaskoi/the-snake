import random

import pygame

pygame.init()

SCREEN_WIDTH = 640
SCREEN_HEIGHT = 480
GRID_SIZE = 20

BOARD_BACKGROUND_COLOR = (0, 0, 0)
WHITE = (255, 255, 255)

GRID_WIDTH = SCREEN_WIDTH // GRID_SIZE
GRID_HEIGHT = SCREEN_HEIGHT // GRID_SIZE

UP = (0, -1)
DOWN = (0, 1)
LEFT = (-1, 0)
RIGHT = (1, 0)

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption('Изгиб Питона')
clock = pygame.time.Clock()

ALL_CELLS = set(
    (x * GRID_SIZE, y * GRID_SIZE)
    for x in range(GRID_WIDTH)
    for y in range(GRID_HEIGHT)
)

DIRECTIONS = {
    (pygame.K_UP, RIGHT): UP,
    (pygame.K_UP, LEFT): UP,
    (pygame.K_DOWN, RIGHT): DOWN,
    (pygame.K_DOWN, LEFT): DOWN,
    (pygame.K_LEFT, DOWN): LEFT,
    (pygame.K_LEFT, UP): LEFT,
    (pygame.K_RIGHT, DOWN): RIGHT,
    (pygame.K_RIGHT, UP): RIGHT,
}


class GameObject:
    """Базовый класс для игровых объектов."""

    def __init__(self):
        """Инициализирует базовые атрибуты объекта."""
        self.position = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)
        self.body_color = None

    def draw_cell(self, position, color):
        """Отрисовывает одну ячейку по заданной позиции и цвету."""
        rect = pygame.Rect(position[0], position[1], GRID_SIZE, GRID_SIZE)
        pygame.draw.rect(screen, color, rect)

    def draw(self):
        """Абстрактный метод для отрисовки объекта."""
        pass


class Apple(GameObject):
    """Класс, описывающий яблоко."""

    def __init__(self, occupied_cells=None):
        """Инициализирует яблоко и задаёт его случайную позицию."""
        super().__init__()
        self.body_color = (255, 0, 0)
        if occupied_cells is None:
            occupied_cells = []
        self.randomize_position(occupied_cells)

    def randomize_position(self, occupied_cells=None):
        """Устанавливает случайную позицию яблока, исключая занятые."""
        if occupied_cells is None:
            occupied_cells = []
        free_cells = ALL_CELLS - set(occupied_cells)
        if free_cells:
            self.position = random.choice(tuple(free_cells))

    def draw(self):
        """Отрисовывает яблоко на экране."""
        self.draw_cell(self.position, self.body_color)


class Snake(GameObject):
    """Класс, описывающий змейку."""

    def __init__(self):
        """Инициализирует начальное состояние змейки."""
        super().__init__()
        self.length = 1
        self.positions = [self.position]
        self.direction = RIGHT
        self.next_direction = None
        self.body_color = (0, 255, 0)
        self.last_tail = None

    def update_direction(self):
        """Обновляет направление движения змейки."""
        if self.next_direction:
            self.direction = self.next_direction
            self.next_direction = None

    def move(self):
        """Обновляет позицию змейки."""
        head_x, head_y = self.get_head_position()
        dx, dy = self.direction
        new_x = (head_x + dx * GRID_SIZE) % SCREEN_WIDTH
        new_y = (head_y + dy * GRID_SIZE) % SCREEN_HEIGHT
        new_head = (new_x, new_y)

        self.positions.insert(0, new_head)
        if len(self.positions) > self.length:
            self.last_tail = self.positions.pop()
        else:
            self.last_tail = None

    def draw(self):
        """Отрисовывает змейку на экране."""
        for position in self.positions:
            self.draw_cell(position, self.body_color)

    def get_head_position(self):
        """Возвращает позицию головы змейки."""
        return self.positions[0]

    def reset(self):
        """Сбрасывает змейку в начальное состояние."""
        self.length = 1
        self.positions = [(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)]
        self.direction = RIGHT
        self.next_direction = None
        self.last_tail = None


def handle_keys(snake):
    """Обрабатывает нажатия клавиш для изменения направления змейки."""
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                pygame.quit()
                exit()
            new_dir = DIRECTIONS.get((event.key, snake.direction))
            if new_dir:
                snake.next_direction = new_dir


def main():
    """Основной игровой цикл."""
    snake = Snake()
    apple = Apple(snake.positions)
    record = 1

    while True:
        handle_keys(snake)
        snake.update_direction()

        if snake.last_tail:
            snake.draw_cell(snake.last_tail, BOARD_BACKGROUND_COLOR)

        snake.move()

        if snake.get_head_position() == apple.position:
            snake.length += 1
            if snake.length > record:
                record = snake.length
                pygame.display.set_caption(
                    f'Изгиб Питона | Рекорд: {record}'
                )
            apple.randomize_position(snake.positions)

        if snake.get_head_position() in snake.positions[1:]:
            snake.length = 1
            snake.positions = [snake.get_head_position()]
            snake.last_tail = None

        apple.draw()
        snake.draw()

        pygame.display.update()
        clock.tick(20)


if __name__ == '__main__':
    main()
