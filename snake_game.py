import random
import time

class SnakeGame:
    def __init__(self, grid_size=20):
        self.grid_size = grid_size
        self.reset()
        self.high_score = 0

    def reset(self):
        self.snake = [(self.grid_size // 2, self.grid_size // 2)]
        self.direction = (0, -1)  # Start moving up
        self.spawn_food()
        self.score = 0
        self.game_over = False
        self.paused = False
        self.last_move_time = time.time()

    def spawn_food(self):
        while True:
            food = (random.randint(0, self.grid_size - 1), random.randint(0, self.grid_size - 1))
            if food not in self.snake:
                self.food = food
                break

    def set_direction(self, dir):
        # Prevent reversing direction
        opposite = (-self.direction[0], -self.direction[1])
        if dir != opposite:
            self.direction = dir

    def step(self):
        if self.game_over or self.paused:
            return
        head = (self.snake[0][0] + self.direction[0], self.snake[0][1] + self.direction[1])
        # Check wall collision
        if not (0 <= head[0] < self.grid_size and 0 <= head[1] < self.grid_size):
            self.game_over = True
            self.high_score = max(self.high_score, self.score)
            return
        # Check self collision
        if head in self.snake:
            self.game_over = True
            self.high_score = max(self.high_score, self.score)
            return
        self.snake.insert(0, head)
        if head == self.food:
            self.score += 1
            self.spawn_food()
        else:
            self.snake.pop()

    def toggle_pause(self):
        self.paused = not self.paused

    def get_state(self):
        return {
            'snake': self.snake,
            'food': self.food,
            'score': self.score,
            'high_score': self.high_score,
            'game_over': self.game_over,
            'paused': self.paused
        }
