class Enemy:
    def __init__(self, x, y, left_limit, right_limit, enemy_type):
        self.x = x
        self.y = y
        self.left_limit = left_limit
        self.right_limit = right_limit
        if enemy_type == "bat":
            self.base_speed = 2
            self.frames = ["bat_1", "bat_2", "bat_3", "bat_4"]
        elif enemy_type == "skeleton":
            self.base_speed = 1
            self.frames = ["skeleton_1", "skeleton_2", "skeleton_3", "skeleton_4"]
        self.speed = self.base_speed
        self.animation_timer = 0
        self.frame = 0
        self.image = self.frames[0]

    def animate(self):
        self.animation_timer += 1

        if self.animation_timer >= 10:
            self.animation_timer = 0
            self.frame = (self.frame + 1) % len(self.frames)
            self.image = self.frames[self.frame]

    def move(self):
        self.x += self.speed
        if self.x < self.left_limit:
            self.speed = self.base_speed
        if self.x > self.right_limit:
            self.speed = -self.base_speed

    def draw(self, screen):
        screen.blit(self.image, (self.x, self.y))
