class Player:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.size = 32
        self.speed = 3
        self.idle_frames = [
            "player_idle_1",
            "player_idle_2",
            "player_idle_3",
            "player_idle_4",
        ]
        self.down_frames = ["player_walk_down_1", "player_walk_down_2"]
        self.up_frames = ["player_walk_up_1", "player_walk_up_2"]
        self.left_frames = ["player_walk_left_1", "player_walk_left_2"]
        self.right_frames = ["player_walk_right_1", "player_walk_right_2"]
        self.animation_timer = 0
        self.direction = "down"
        self.frame = 0
        self.image = self.idle_frames[0]
        self.moving = False

    def animate(self):
        self.animation_timer += 1

        if self.animation_timer >= 20:
            self.animation_timer = 0
            self.frame = (self.frame + 1) % len(self.idle_frames)
            if self.moving:
                if self.direction == "left":
                    frames = self.left_frames
                elif self.direction == "right":
                    frames = self.right_frames
                elif self.direction == "up":
                    frames = self.up_frames
                else:
                    frames = self.down_frames
            else:
                frames = self.idle_frames
            self.image = frames[self.frame % len(frames)]

    def move(self, keyboard, is_wall):
        self.moving = False

        if keyboard.left:
            self.direction = "left"

            if not is_wall(self.x - self.speed, self.y) and not is_wall(
                self.x - self.speed, self.y + self.size - 1
            ):
                self.x -= self.speed
                self.moving = True

        if keyboard.right:
            self.direction = "right"

            if not is_wall(self.x + self.size + self.speed - 1, self.y) and not is_wall(
                self.x + self.size + self.speed - 1, self.y + self.size - 1
            ):
                self.x += self.speed
                self.moving = True

        if keyboard.up:
            self.direction = "up"

            if not is_wall(self.x, self.y - self.speed) and not is_wall(
                self.x + self.size - 1, self.y - self.speed
            ):
                self.y -= self.speed
                self.moving = True

        if keyboard.down:
            self.direction = "down"

            if not is_wall(self.x, self.y + self.size + self.speed - 1) and not is_wall(
                self.x + self.size - 1, self.y + self.size + self.speed - 1
            ):
                self.y += self.speed
                self.moving = True

    def draw(self, screen):
        screen.blit(self.image, (self.x, self.y))
