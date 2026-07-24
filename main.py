import pygame
import os
import random

pygame.font.init()
pygame.mixer.init()


HEALTH_FONT = pygame.font.SysFont('comicsans', 40)
TITLE_FONT = pygame.font.SysFont('comicsans', 100)

BULLET_SOUND = pygame.mixer.Sound(os.path.join('Assets', 'gun.mp3'))
EXPLOISION_SOUND = pygame.mixer.Sound(os.path.join('Assets', 'explode.mp3'))

WIDTH, HEIGHT = 800, 600
GAME_TITLE = "Space Battle"
SHIP_WIDTH, SHIP_HEIGHT = 40, 55
SABER_WIDTH, SABER_HEIGHT = WIDTH // 10, HEIGHT
FPS = 60
SHIP_VEIL = 5
BULLET_VEIL = 8
YELLOW = (255, 255, 0)
RED = (255, 0, 0)
MAX_BULLETS = 3
MAX_HEALTH = 5

#custom events we can POST and CHECK FOR
YELLOW_HIT = pygame.USEREVENT + 1
RED_HIT = pygame.USEREVENT + 2

#game stages
SPLASH = 1
PLAYING = 2
OVER = 3


SPACE_IMAGE = pygame.image.load(os.path.join('assets', 'space.jpg'))
SPACE_IMAGE = pygame.transform.scale(SPACE_IMAGE, (WIDTH, HEIGHT))

SABER = pygame.image.load(os.path.join('assets', 'saber.png'))
SABER = pygame.transform.scale(SABER, (SABER_WIDTH, SABER_HEIGHT))

YELLOW_SHIP = pygame.image.load(os.path.join('assets', 'spaceship_yellow.png'))
YELLOW_SHIP = pygame.transform.rotate(YELLOW_SHIP, 90)
YELLOW_SHIP = pygame.transform.scale(YELLOW_SHIP, (SHIP_WIDTH, SHIP_HEIGHT))

RED_SHIP = pygame.image.load(os.path.join('assets', 'spaceship_red.png'))
RED_SHIP = pygame.transform.rotate(RED_SHIP, 270)
RED_SHIP = pygame.transform.scale(RED_SHIP, (SHIP_WIDTH, SHIP_HEIGHT))

WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption(GAME_TITLE)

def move_yellow_ship(keys_pressed, yellow):
    if keys_pressed[pygame.K_a]:  
        yellow.x -= SHIP_VEIL
        if yellow.x < 0:
            yellow.x = 0
    if keys_pressed[pygame.K_d]:  
        yellow.x += SHIP_VEIL
        # when yellow ship hiots saber set to x = 10 and random y
        if yellow.x + SHIP_WIDTH > WIDTH // 2:
            yellow.x = 10
            yellow.y = random.randrange(0,HEIGHT - SHIP_HEIGHT)
        
    if keys_pressed[pygame.K_w]:  
        yellow.y -= SHIP_VEIL
        if yellow.y < 0:
            yellow.y = 0
    if keys_pressed[pygame.K_s]:  
        yellow.y += SHIP_VEIL
        if yellow.y + SHIP_HEIGHT > HEIGHT:
            yellow.y = HEIGHT - SHIP_HEIGHT

def move_red_ship(keys_pressed, red):
    if keys_pressed[pygame.K_LEFT]:
        red.x -= SHIP_VEIL
        if red.x < WIDTH // 2:
            red.x = WIDTH - SHIP_WIDTH - 10
            red.y = random.randrange(0, HEIGHT - SHIP_HEIGHT)
    if keys_pressed[pygame.K_RIGHT]:
        red.x += SHIP_VEIL
        if red.x + SHIP_WIDTH > WIDTH:
            red.x = WIDTH - SHIP_WIDTH
    if keys_pressed[pygame.K_UP]:
        red.y -= SHIP_VEIL
        if red.y < 0:
            red.y = 0
    if keys_pressed[pygame.K_DOWN]:
        red.y += SHIP_VEIL
        if red.y + SHIP_HEIGHT > HEIGHT:
            red.y = HEIGHT - SHIP_HEIGHT

def move_bullets(yellow_bullets, red_bullets, yellow, red):
    for bullet in yellow_bullets: 
        bullet.x += BULLET_VEIL
        if bullet.x > WIDTH:
            yellow_bullets.remove(bullet)
        elif red.colliderect(bullet):
            yellow_bullets.remove(bullet)
            pygame.event.post(pygame.event.Event(RED_HIT))
            EXPLOISION_SOUND.play()

    # Move red bullets
    for bullet in red_bullets:
        bullet.x -= BULLET_VEIL
        if bullet.x < 0:
            red_bullets.remove(bullet)
        elif yellow.colliderect(bullet):
            red_bullets.remove(bullet)
            pygame.event.post(pygame.event.Event(YELLOW_HIT))
            EXPLOISION_SOUND.play()

def draw_splash():
    WIN.blit(SPACE_IMAGE, (0, 0))
    splash_text = TITLE_FONT.render("SPACE BATTLE", True, RED)
    WIN.blit(splash_text, (WIDTH//2 - splash_text.get_width()//2, HEIGHT//2 - splash_text.get_height()//2)) 

    pygame.display.update()

def draw_over(message):
    WIN.blit(SPACE_IMAGE, (0, 0))
    game_over_text = TITLE_FONT.render(message, True, RED)
    WIN.blit(game_over_text, (WIDTH//2 - game_over_text.get_width()//2, HEIGHT//2 - game_over_text.get_height()//2)) 

    pygame.display.update()



def draw_game(yellow, red, saber, yellow_bullets, red_bullets, red_health, yellow_health):
    WIN.blit(SPACE_IMAGE, (0, 0))

    #display helath and text
    red_health_font = HEALTH_FONT.render("Health: " + str(red_health), True, RED)
    yellow_health_font = HEALTH_FONT.render("Health: " + str(yellow_health), True, YELLOW)
    WIN.blit(red_health_font, (WIDTH*3//4 - red_health_font.get_width()//2,10)) 
    WIN.blit(yellow_health_font, (WIDTH*1/4- yellow_health_font.get_width()//2,10))


    WIN.blit(SABER, (saber.x, saber.y))
    WIN.blit(YELLOW_SHIP, (yellow.x, yellow.y))
    WIN.blit(RED_SHIP, (red.x, red.y))

    

    # Draw bullets
    for bullet in yellow_bullets:
        pygame.draw.rect(WIN, YELLOW, bullet)
    for bullet in red_bullets:
        pygame.draw.rect(WIN, RED, bullet)

    pygame.display.update()

def main():
    clock = pygame.time.Clock()

    yellow = pygame.Rect(10, HEIGHT//2 - SHIP_HEIGHT//2, SHIP_WIDTH, SHIP_HEIGHT)
    red = pygame.Rect(WIDTH - 10 - SHIP_WIDTH, HEIGHT//2 - SHIP_HEIGHT//2, SHIP_WIDTH, SHIP_HEIGHT)
    saber = pygame.Rect(WIDTH//2 - SABER_WIDTH//2, HEIGHT//2 - SABER_HEIGHT//2, SABER_WIDTH, SABER_HEIGHT)

    yellow_bullets = []
    red_bullets = []


    yellow_health = MAX_HEALTH
    red_health = MAX_HEALTH
    stage = SPLASH



    run = True
    while run:
        clock.tick(FPS)

        my_events = pygame.event.get()


        for event in my_events:
            if event.type == pygame.QUIT:
                run = False

            if event.type == RED_HIT:
                red_health -= 1
                if red_health == 0:
                    stage = OVER

            if event.type == YELLOW_HIT:
                yellow_health -= 1
                if yellow_health == 0:
                    stage = OVER
            
            # FIRE BULLETS
            if event.type == pygame.KEYDOWN:
                if stage == SPLASH:
                    stage = PLAYING

                elif stage == OVER:
                    # reset important variables so that the game is ready
                    # to play again and set the stage to Playing
                    red_health = MAX_HEALTH
                    yellow_health = MAX_HEALTH
                    yellow.x, yellow.y = 10, HEIGHT//2 - SHIP_HEIGHT//2
                    red.x, red.y = WIDTH - SHIP_WIDTH - 10, HEIGHT//2 - SHIP_HEIGHT//2
                    yellow_bullets.clear()
                    red_bullets.clear()
                    stage = PLAYING

                # Yellow fires
                elif event.key == pygame.K_LCTRL and len(yellow_bullets) < MAX_BULLETS:
                    bullet = pygame.Rect(
                        yellow.x + SHIP_WIDTH,
                        yellow.y + SHIP_HEIGHT//2 - 2,
                        10,
                        5
                    )
                    yellow_bullets.append(bullet)
                    BULLET_SOUND.play()
                    
                # Red fires
                if event.key == pygame.K_RCTRL and len(red_bullets) < MAX_BULLETS:
                    bullet = pygame.Rect(
                        red.x,
                        red.y + SHIP_HEIGHT//2 - 2,
                        10,
                        5
                    )
                    red_bullets.append(bullet)
                    BULLET_SOUND.play()

        if stage == SPLASH:
            draw_splash()
        elif stage == PLAYING:
            keys_pressed = pygame.key.get_pressed()
            move_yellow_ship(keys_pressed, yellow)
            move_red_ship(keys_pressed, red)
            move_bullets(yellow_bullets, red_bullets, yellow, red)
            draw_game(yellow, red, saber, yellow_bullets, red_bullets, red_health, yellow_health)
        elif stage == OVER:
            if red_health == 0:
                draw_over("YELLOW WINS!")
            else:
               draw_over("RED WINS!") 

    pygame.quit()
if __name__ == "__main__":
    main()