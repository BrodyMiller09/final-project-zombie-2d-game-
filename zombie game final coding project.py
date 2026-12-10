
import pygame
import sys

pygame.init()

# Game window
WIDTH = 800
HEIGHT = 600

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Zombie Survival")

clock = pygame.time.Clock()

# Background
background = pygame.image.load("background.png")
background = pygame.transform.scale(background, (WIDTH, HEIGHT))


# Load character animations
def load_animation(names):
    images = []

    for name in names:
        image = pygame.image.load(name).convert_alpha()

        width = image.get_width()
        height = image.get_height()

        new_width = int(width * (64 / height))
        image = pygame.transform.scale(image, (new_width, 64))

        images.append(image)

    return images


# Character animations
idle_images = load_animation([
    "idle0.png", "idle1.png", "idle2.png",
    "idle3.png", "idle4.png"
])

run_images = load_animation([
    "run0.png", "run1.png", "run2.png",
    "run3.png", "run4.png", "run5.png"
])

jump_images = load_animation(["jump0.png"])

death_images = load_animation([
    "0.png", "1.png", "2.png", "3.png",
    "4.png", "5.png", "6.png", "7.png"
])


# Player settings
player_x = 375
player_y = 275
player_speed = 220

# Jump settings
jumping = False
jump_height = 0
jump_speed = 350
gravity = 900

# Death settings
dead = False

# Animation settings
animation_frame = 0
animation_timer = 0
animation_speed = 0.12
last_animation = None

font = pygame.font.SysFont(None, 28)

running = True

while running:

    dt = clock.tick(60) / 1000

    # Events
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            # Start jumping
            if event.key == pygame.K_SPACE:
                if not jumping and not dead:
                    jumping = True
                    jump_height = 0

            # Test death animation
            if event.key == pygame.K_k and not dead:
                dead = True
                jumping = False
                animation_frame = 0
                animation_timer = 0

            # Restart after death
            if event.key == pygame.K_r and dead:
                dead = False
                jumping = False
                jump_height = 0
                animation_frame = 0
                animation_timer = 0
                last_animation = None

    # Movement
    keys = pygame.key.get_pressed()

    moving = False

    if not dead:

        if keys[pygame.K_w]:
            player_y -= player_speed * dt
            moving = True

        if keys[pygame.K_s]:
            player_y += player_speed * dt
            moving = True

        if keys[pygame.K_a]:
            player_x -= player_speed * dt
            moving = True

        if keys[pygame.K_d]:
            player_x += player_speed * dt
            moving = True

    # Jump physics
    if jumping and not dead:

        jump_height += jump_speed * dt
        jump_speed -= gravity * dt

        if jump_height <= 0:
            jump_height = 0
            jump_speed = 350
            jumping = False

    # Keep player inside window
    player_x = max(0, min(WIDTH - 64, player_x))
    player_y = max(0, min(HEIGHT - 64, player_y))

    # Select animation
    if dead:
        current_animation = death_images

    elif jumping:
        current_animation = jump_images

    elif moving:
        current_animation = run_images

    else:
        current_animation = idle_images

    # Reset animation when switching
    if current_animation != last_animation:
        animation_frame = 0
        animation_timer = 0
        last_animation = current_animation

    # Update animation
    animation_timer += dt

    if animation_timer >= animation_speed:

        animation_timer = 0

        if dead:
            if animation_frame < len(death_images) - 1:
                animation_frame += 1

        elif len(current_animation) > 1:
            animation_frame = (
                animation_frame + 1
            ) % len(current_animation)

    # Keep frame in range
    animation_frame = min(
        animation_frame,
        len(current_animation) - 1
    )

    # Get player image
    player_image = current_animation[animation_frame]

    # Draw background
    screen.blit(background, (0, 0))

    # Draw player with jump height
    screen.blit(
        player_image,
        (int(player_x), int(player_y - jump_height))
    )

    # Controls
    controls = font.render(
        "WASD: Move | SPACE: Jump | K: Death Test | R: Restart",
        True,
        (255, 255, 255)
    )

    screen.blit(controls, (10, 10))

    pygame.display.update()

pygame.quit()
sys.exit()



