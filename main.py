from player import Player
from enemy import Enemy
from pygame import Rect

WINDOW_WIDTH = 800
WINDOW_HEIGHT = 600

mouse_pos = (0, 0)

TILE_SIZE = 50
game_map = [
    "################",
    "#..............#",
    "#..####........#",
    "#..............#",
    "#...####.......#",
    "#..............#",
    "#.......####...#",
    "#..............#",
    "#......####....#",
    "#..............#",
    "#.....####.....#",
    "################",
]

game_state = "menu"

start_button = Rect((250, 240), (300, 50))
music_button = Rect((250, 300), (300, 50))
sound_button = Rect((250, 360), (300, 50))
exit_button = Rect((250, 420), (300, 50))

player = Player(100, 100)

bat = Enemy(500, 200, 450, 650, "bat")
skeleton = Enemy(200, 350, 150, 350, "skeleton")
enemies = [bat, skeleton]

key_x = 650
key_y = 350
key_collected = False

door_x = 25
door_y = 4 * TILE_SIZE

sound_enabled = True
music_enabled = True
if music_enabled:
    music.play("dungeon")


def check_enemies():
    global game_state

    for enemy in enemies:
        if abs(player.x - enemy.x) < 25 and abs(player.y - enemy.y) < 25:
            game_state = "game_over"
            if sound_enabled:
                sounds.game_over.play()


def check_key():
    global key_collected
    if not key_collected:
        if abs(player.x - key_x) < 25 and abs(player.y - key_y) < 25:
            key_collected = True
            if sound_enabled:
                sounds.key.play()


def check_victory():
    global game_state

    if key_collected:
        if abs(player.x - door_x) < 30 and abs(player.y - door_y) < 30:
            game_state = "victory"
            if sound_enabled:
                sounds.victory.play()


def is_wall(x, y):
    col = x // TILE_SIZE
    row = y // TILE_SIZE
    if row < 0 or row >= len(game_map):
        return True
    if col < 0 or col >= len(game_map[0]):
        return True
    return game_map[row][col] == "#"


def on_key_down(key):
    global game_state
    if game_state in ["game_over", "victory"]:
        if key == keys.R:
            reset_game()


def on_mouse_down(pos):
    global game_state
    if game_state != "menu":
        return

    if start_button.collidepoint(pos):
        game_state = "playing"
    elif music_button.collidepoint(pos):
        toggle_music()
    elif sound_button.collidepoint(pos):
        toggle_sounds()
    elif exit_button.collidepoint(pos):
        raise SystemExit


def on_mouse_move(pos):
    global mouse_pos
    mouse_pos = pos


def reset_game():
    global key_collected, game_state

    player.x = 100
    player.y = 100

    bat.x = 500
    bat.y = 200
    bat.speed = bat.base_speed
    skeleton.x = 200
    skeleton.y = 350
    skeleton.speed = skeleton.base_speed

    key_collected = False

    game_state = "playing"


def toggle_music():
    global music_enabled
    music_enabled = not music_enabled
    if music_enabled:
        music.play("dungeon")
    else:
        music.stop()


def toggle_sounds():
    global sound_enabled
    sound_enabled = not sound_enabled


def draw():
    if game_state == "menu":
        screen.clear()

        screen.draw.text(
            "THE LOST KEY",
            center=(WINDOW_WIDTH // 2, 120),
            fontsize=60,
            color="yellow",
        )

        screen.draw.text(
            "Trova la chiave ed esci dal dungeon",
            center=(WINDOW_WIDTH // 2, 180),
            fontsize=25,
            color="white",
        )
        screen.draw.text(
            "Evita pipistrelli e scheletri",
            center=(WINDOW_WIDTH // 2, 205),
            fontsize=25,
            color="white",
        )

        start_color = "green" if start_button.collidepoint(mouse_pos) else "darkgreen"
        music_color = "blue" if music_button.collidepoint(mouse_pos) else "darkblue"
        sound_color = "blue" if sound_button.collidepoint(mouse_pos) else "darkblue"
        exit_color = "red" if exit_button.collidepoint(mouse_pos) else "darkred"
        screen.draw.filled_rect(start_button, start_color)
        screen.draw.filled_rect(music_button, music_color)
        screen.draw.filled_rect(sound_button, sound_color)
        screen.draw.filled_rect(exit_button, exit_color)
        screen.draw.text(
            "AVVIA GIOCO", center=start_button.center, fontsize=30, color="white"
        )
        screen.draw.text(
            f"MUSICA: {'ON' if music_enabled else 'OFF'}",
            center=music_button.center,
            fontsize=30,
            color="white",
        )
        screen.draw.text(
            f"SUONI: {'ON' if sound_enabled else 'OFF'}",
            center=sound_button.center,
            fontsize=30,
            color="white",
        )
        screen.draw.text("ESCI", center=exit_button.center, fontsize=30, color="white")

        screen.draw.text(
            "Clicca un pulsante per iniziare",
            center=(WINDOW_WIDTH // 2, 520),
            fontsize=20,
            color="gray",
        )

        return

    screen.clear()

    for row in range(len(game_map)):
        for col in range(len(game_map[row])):
            x = col * TILE_SIZE
            y = row * TILE_SIZE
            if game_map[row][col] == "#":
                screen.draw.filled_rect(
                    Rect((x, y), (TILE_SIZE, TILE_SIZE)), (90, 90, 90)
                )
            else:
                screen.draw.filled_rect(
                    Rect((x, y), (TILE_SIZE, TILE_SIZE)), (40, 40, 40)
                )

    player.draw(screen)

    for enemy in enemies:
        enemy.draw(screen)

    if not key_collected:
        screen.blit("key", (key_x, key_y))

    if key_collected:
        screen.draw.text(
            "CHIAVE TROVATA!",
            center=(WINDOW_WIDTH // 2, 30),
            fontsize=40,
            color="yellow",
        )
        screen.blit("door", (door_x, door_y))

    if game_state == "game_over":
        screen.draw.text(
            "GAME OVER",
            center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2),
            fontsize=60,
            color="red",
        )

        screen.draw.text(
            "Premi R per ricominciare",
            center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 + 60),
            fontsize=30,
            color="white",
        )

    if game_state == "victory":
        screen.draw.text(
            "HAI VINTO!",
            center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2),
            fontsize=60,
            color="yellow",
        )

        screen.draw.text(
            "Premi R per ricominciare",
            center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 + 60),
            fontsize=30,
            color="white",
        )


def update():
    if game_state != "playing":
        return

    player.move(keyboard, is_wall)
    player.animate()

    for enemy in enemies:
        enemy.move()
        enemy.animate()

    check_enemies()
    check_key()
    check_victory()
