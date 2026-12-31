import random

class SnakeGame:
    def __init__(self, columns=30, rows=20):
        self.columns = columns
        self.rows = rows
        self.reset()

    def reset(self):
        self.snake = [
            (10,10),
            (9,10),
            (8,10),
        ]
        self.direction = (1, 0)
        self.next_direction = (1, 0)

        self.score = 0
        self.game_over = False
        self.won = False

        self.spawn_food() 

    def spawn_food(self):
        available = [
            (x, y)
            for x in range(self.columns)
            for y in range(self.rows)
            if (x, y) not in self.snake
        ]
        if not available:
            self.won = True
            self.game_over = True
            return

        self.food = random.choice(available)

    def change_direction(self, new_direction):
        opposite = (
            -self.direction[0],
            -self.direction[1]
        )

        if new_direction != opposite:
            self.next_direction = new_direction

    def move(self):
        if self.game_over:
            return

        self.direction = self.next_direction

        head_x, head_y = self.snake[0]
        dx, dy = self.direction

        new_head = (head_x + dx, head_y + dy)

        x, y = new_head
        if (
            x < 0 or x>= self.columns or
            y < 0 or y >= self.rows
        ):
            self.game_over = True
            return

        eating = new_head == self.food

        body = self.snake if eating else self.snake[:-1]

        if new_head in body:
            self.game_over = True
            return

        self.snake.insert(0, new_head)

        if eating:
            self.score += 1
            self.spawn_food()
        else:
            self.snake.pop()