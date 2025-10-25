import random
import pygame
import os
from pygame.constants import QUIT, K_DOWN, K_UP, K_LEFT, K_RIGHT, K_ESCAPE

pygame.init()

FPS = pygame.time.Clock()

HEIGHT = 800
WIDTH = 1200

current_window = "game"  

FONT = pygame.font.SysFont('Verdana', 20)

COLOR_WHITE = (255, 255, 255)
COLOR_WHITISH = (245, 245, 245)
COLOR_BLACK = (0, 0, 0)
COLOR_BLUE = (20, 1, 237)
COLOR_PINK = (255, 171, 216)
COLOR_PINK_MENU = (255, 141, 200)
COLOR_YELLOW = (241, 255, 111)

IMAGE_PATH = "goose"
PLAYER_IMAGES = os.listdir(IMAGE_PATH)
button_path = os.path.join(os.path.dirname(__file__), "buttons", "button_x.png")

bg = pygame.transform.scale(pygame.image.load('background.png'), (WIDTH, HEIGHT))
bg_X1 = 0
bg_X2 = bg.get_width()
bg_move = 3

def load_highest_score():
    """Load the highest score from a file."""
    try:
        with open("highest_score.txt", "r") as file:
            return int(file.read().strip())
    except (FileNotFoundError, ValueError):
        return 0
    
def save_highest_score(score):
    """Save the highest score to a file."""
    with open("highest_score.txt", "w") as file:
        file.write(str(score))

def scroll_background():
    global bg_X1, bg_X2
    
    if current_window == "game":
        bg_X1 -= bg_move
        bg_X2 -= bg_move
        if bg_X1 < -bg.get_width():
            bg_X1 = bg.get_width()
        if bg_X2 < -bg.get_width():
            bg_X2 = bg.get_width()

    main_display.blit(bg, (bg_X1, 0))
    main_display.blit(bg, (bg_X2, 0))

main_display = pygame.display.set_mode((WIDTH, HEIGHT))

player_size = (20, 20)
player = pygame.image.load('player.png').convert_alpha()   
player_rect = player.get_rect()
player_rect.x = 0
player_rect.centery = HEIGHT // 2
player_move_up = [0, -4]
player_move_down = [0, 4]
player_move_right = [4, 0]
player_move_left = [-4, 0]

bonuses = []
enemies = []
score = 0
highest_score = load_highest_score()
image_index = 0

CREATE_BONUS = pygame.USEREVENT + 2
pygame.time.set_timer(CREATE_BONUS, 3000)

CREATE_ENEMY = pygame.USEREVENT + 1
pygame.time.set_timer(CREATE_ENEMY, 1500)

CHANGE_IMAGE = pygame.USEREVENT + 3
pygame.time.set_timer(CHANGE_IMAGE, 200)

def create_bonus():
    bonus_size = (100, 130)
    bonus = pygame.transform.scale(pygame.image.load('bonus.png').convert_alpha(), (100, 130))  #pygame.Surface(bonus_size)
    bonus_rect = pygame.Rect(random.randint(50, 1000), 0,  *bonus_size)
    bonus_move = [0, random.randint (4, 8)]
    return [bonus, bonus_rect, bonus_move]


def create_enemy():
    enemy_size = (200, 100)
    enemy = pygame.transform.scale(pygame.image.load('enemy.png').convert_alpha(), (200, 100) )  #pygame.Surface(enemy_size)
    enemy_rect = pygame.Rect(WIDTH, random.randint(150, 650), *enemy_size)
    enemy_move =[random.randint(-8, -4), 0]
    return [enemy, enemy_rect, enemy_move]

def show_try_again_screen():
    global playing
    global highest_score
    global current_window
    global score
    scroll_background()
            
    game_over_font_path = os.path.join("fonts", "Silkscreen-Regular.ttf")
    Font_game_over = pygame.font.Font(game_over_font_path, 64)

    score_font_path = os.path.join("fonts", "Bungee-Regular.ttf")
    Font_score = pygame.font.Font(score_font_path, 24)

    try_again_rect = pygame.Surface((600, 400))
    try_again_rect.set_alpha(200)
    try_again_rect.fill(COLOR_BLUE)
    main_display.blit(try_again_rect, (WIDTH // 2 - 300, HEIGHT // 2 - 200))

    message = Font_game_over.render("Game Over!", True, COLOR_YELLOW)
    message_2 = Font_game_over.render("Game Over!", True, COLOR_BLACK)
    your_score = Font_score.render(f"Your Score = {score}", True, COLOR_PINK)
    highest_score_text = Font_score.render(f"The Highest Score = {highest_score}", True, COLOR_PINK)

    #button
    button_width, button_height = 200, 50
    button_x = WIDTH // 2 - button_width // 2
    button_y = HEIGHT // 2 + 50
    pygame.draw.rect(main_display, COLOR_YELLOW, (button_x, button_y, button_width, button_height)) 
    button = Font_score.render("Try Again", True, COLOR_BLUE)
    button_text_rect = button.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 75))  # Center the text inside the button

    button_menu_x = WIDTH // 2 - button_width // 2
    button_menu_y = HEIGHT // 2 + 115
    pygame.draw.rect(main_display, COLOR_PINK, (button_menu_x, button_menu_y, button_width, button_height))
    button_menu_text = Font_score.render("MENU", True, COLOR_YELLOW)
    button_menu_text_rect = button_menu_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 140))


    message_rect = message.get_rect(center=(WIDTH // 2 + 3 , HEIGHT // 2 - 120))
    message_2_rect = message_2.get_rect(center=(WIDTH // 2 - 3 , HEIGHT // 2 - 120))
    button_rect = pygame.Rect(button_x, button_y, button_width, button_height)
    button_menu_rect = pygame.Rect(button_menu_x, button_menu_y, button_width, button_height)
    your_score_rect = your_score.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 30))
    highest_score_text_rect = highest_score_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 12))

    main_display.blit(message_2, message_2_rect)
    main_display.blit(message, message_rect)
    main_display.blit(your_score, your_score_rect)
    main_display.blit(highest_score_text, highest_score_text_rect)
    main_display.blit(button, button_text_rect)
    main_display.blit(button_menu_text, button_menu_text_rect)

    pygame.display.flip()

    waiting = True
    while waiting:
        for event in pygame.event.get():
            if event.type == QUIT:
                playing = False
                pygame.quit()
                exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                if button_rect.collidepoint(event.pos):
                    waiting = False
                    current_window = "game"
                    score = 0
                elif button_menu_rect.collidepoint(event.pos):
                    waiting = False
                    current_window = "menu"
                    score = 0  
        

def show_menu (paused=False):
    global playing
    global highest_score
    menu_running = True
    scroll_background()

    menu_font_path = os.path.join("fonts", "Silkscreen-Regular.ttf")
    Font_menu = pygame.font.Font(menu_font_path, 78)

    menu_button_font_path = os.path.join("fonts", "Bungee-Regular.ttf")
    Font_menu_button = pygame.font.Font(menu_button_font_path, 40)

    #rectangle
    rectangle_width, rectangle_height = 572, 591
    x_position = (WIDTH - rectangle_width) // 2
    y_position = (HEIGHT - rectangle_height) // 2

    show_menu_rect = pygame.Surface((rectangle_width, rectangle_height))
    show_menu_rect.set_alpha(200)
    show_menu_rect.fill(COLOR_PINK_MENU)
    

    title = Font_menu.render("MENU", True, COLOR_WHITISH)
    title2 = Font_menu.render("MENU", True, COLOR_BLUE)
    title_rect = title.get_rect(center=(WIDTH // 2 + 3, HEIGHT // 2 - 200))
    title2_rect = title2.get_rect(center=(WIDTH // 2 - 3, HEIGHT // 2 - 200))

    #buttons
    button_width, button_height = 300, 50
    button_x = WIDTH // 2 - button_width // 2
    button_y_start = HEIGHT // 2 - 100
    button_gap = 34

    play_button_rect = pygame.Rect(button_x - 2, button_y_start, button_width, button_height)
    play2_button_rect = pygame.Rect(button_x + 2, button_y_start, button_width, button_height)

    highest_score_button_rect = pygame.Rect(button_x - 2, button_y_start + button_height + button_gap, button_width, button_height)
    highest2_score_button_rect = pygame.Rect(button_x + 2, button_y_start + button_height + button_gap, button_width, button_height)

    credits_button_rect = pygame.Rect(button_x - 2, button_y_start + 2 * (button_height + button_gap), button_width, button_height)
    credits2_button_rect = pygame.Rect(button_x + 2, button_y_start + 2 * (button_height + button_gap), button_width, button_height)

    quit_button_rect = pygame.Rect(button_x - 2, button_y_start + 3 * (button_height + button_gap), button_width, button_height)
    quit2_button_rect = pygame.Rect(button_x + 2, button_y_start + 3 * (button_height + button_gap), button_width, button_height)

    #text for buttons
    play_text = Font_menu_button.render("PLAY", True, COLOR_YELLOW)
    play2_text = Font_menu_button.render("PLAY", True, COLOR_BLUE)

    highest_score_text = Font_menu_button.render("HIGHEST SCORE", True, COLOR_YELLOW)
    highest2_score_text = Font_menu_button.render("HIGHEST SCORE", True, COLOR_BLUE)

    credits_text = Font_menu_button.render("CREDITS", True, COLOR_YELLOW)
    credits2_text = Font_menu_button.render("CREDITS", True, COLOR_BLUE)

    quit_text = Font_menu_button.render("QUIT", True, COLOR_YELLOW)
    quit2_text = Font_menu_button.render("QUIT", True, COLOR_BLUE)


    play_text_rect = play_text.get_rect(center=play_button_rect.center)
    play2_text_rect = play2_text.get_rect(center=play2_button_rect.center)

    highest_score_text_rect = highest_score_text.get_rect(center=highest_score_button_rect.center)
    highest2_score_text_rect = highest2_score_text.get_rect(center=highest2_score_button_rect.center)

    credits_text_rect = credits_text.get_rect(center=credits_button_rect.center)
    credits2_text_rect = credits2_text.get_rect(center=credits2_button_rect.center)

    quit_text_rect = quit_text.get_rect(center=quit_button_rect.center)
    quit2_text_rect = quit2_text.get_rect(center=quit2_button_rect.center)


    while menu_running:
        for event in pygame.event.get():
            if event.type == QUIT:
                pygame.quit()
                exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                if play_button_rect.collidepoint(event.pos):
                    menu_running = False
                    if paused:
                        return
                    else:
                        playing = True

                elif highest_score_button_rect.collidepoint(event.pos):
                    show_highest_score_screen()
                elif credits_button_rect.collidepoint(event.pos):
                    show_credits_screen()
                elif quit_button_rect.collidepoint(event.pos):
                    pygame.quit()
                    exit()
        #show on screen
        main_display.blit(show_menu_rect, (x_position, y_position))

        main_display.blit(title, title_rect)
        main_display.blit(title2, title2_rect)  

        main_display.blit(play2_text, play2_text_rect)
        main_display.blit(play_text, play_text_rect)

        main_display.blit(highest2_score_text, highest2_score_text_rect)
        main_display.blit(highest_score_text, highest_score_text_rect)

        main_display.blit(credits2_text, credits2_text_rect)
        main_display.blit(credits_text, credits_text_rect)

        main_display.blit(quit2_text, quit2_text_rect)
        main_display.blit(quit_text, quit_text_rect)

        
        pygame.display.flip()

def show_credits_screen() :
    global highest_score
    global current_window
    scroll_background()
    credits_running = True

    credits_font_path = os.path.join("fonts", "Silkscreen-Regular.ttf")
    Font_credits = pygame.font.Font(credits_font_path, 78)

    credits_text_font_path = os.path.join("fonts", "Bungee-Regular.ttf")
    Font_credits_text = pygame.font.Font(credits_text_font_path, 40)

    #rectangle
    rectangle_width, rectangle_height = 722, 495
    x_position = (WIDTH - rectangle_width) // 2
    y_position = (HEIGHT - rectangle_height) // 2

    show_credits_rect = pygame.Surface((rectangle_width,rectangle_height))
    show_credits_rect.set_alpha(200)
    show_credits_rect.fill(COLOR_BLUE)

    title = Font_credits.render("CREDITS", True, COLOR_BLACK)
    title2 = Font_credits.render("CREDITS", True, COLOR_YELLOW)
    
    rect_center_x = x_position + rectangle_width // 2
    title_rect = title.get_rect(center=(rect_center_x + 3, y_position + 120))
    title2_rect = title2.get_rect(center=(rect_center_x - 3, y_position + 120))

    credits_text = Font_credits_text.render("developed and designed", True, COLOR_BLACK)
    credits_text_2 = Font_credits_text.render("developed and designed", True, COLOR_PINK)
    credits_text_name = Font_credits_text.render("by Anna Semeriuk", True, COLOR_BLACK)
    credits_text_name_2 = Font_credits_text.render("by Anna Semeriuk", True, COLOR_PINK)

    credits_text_rect = credits_text.get_rect(center=(rect_center_x + 2, y_position + 270))
    credits_text_2_rect = credits_text_2.get_rect(center=(rect_center_x - 2, y_position + 270))
    credits_text_name_rect = credits_text_name.get_rect(center=(rect_center_x + 2, y_position + 320))
    credits_text_name_2_rect = credits_text_name_2.get_rect(center=(rect_center_x - 2, y_position + 320))

    try:
        button_x_img = pygame.image.load(button_path).convert_alpha()
        button_x_img = pygame.transform.smoothscale(button_x_img, (26,26))
    except Exception:
        button_x_img = None
    btn_margin = 10
    if button_x_img:
        button_rect = button_x_img.get_rect(topright=(x_position + rectangle_width - 40, y_position + 40))
    else:
        
        button_rect = pygame.Rect(x_position + rectangle_width - 20, y_position + btn_margin, 20, 20)

    while credits_running:

        main_display.blit(show_credits_rect, (x_position, y_position))

        main_display.blit(title, title_rect)
        main_display.blit(title2, title2_rect)

        main_display.blit(credits_text, credits_text_rect)
        main_display.blit(credits_text_2, credits_text_2_rect)
        main_display.blit(credits_text_name, credits_text_name_rect)
        main_display.blit(credits_text_name_2, credits_text_name_2_rect)

        main_display.blit(button_x_img, button_rect)

        for event in pygame.event.get():
            if event.type == pygame.KEYDOWN:
                if event.key == K_ESCAPE:
                    
                    scroll_background()
                    pygame.display.flip()
                    credits_running = False
                    return
            if event.type == pygame.MOUSEBUTTONDOWN:
                if button_rect.collidepoint(event.pos):
                    
                    scroll_background()
                    pygame.display.flip()
                    credits_running = False
                    current_window = "menu"
                    return
        pygame.display.flip()



#def show_highest_score_screen ():





playing = True
current_window = "game"

while playing:
    FPS.tick(120)
    for event in pygame.event.get():
        if event.type == QUIT:
            playing = False
            pygame.quit()
            exit() 

        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE and current_window == "game":
            current_window = "menu"

        if current_window == "game": 
            if event.type == CREATE_ENEMY:
                enemies.append(create_enemy())
            if event.type == CREATE_BONUS:
                bonuses.append(create_bonus())
            if event.type == CHANGE_IMAGE:
                player = pygame.image.load(os.path.join(IMAGE_PATH, PLAYER_IMAGES[image_index]))
                image_index += 1
                if image_index >= len(PLAYER_IMAGES):
                    image_index = 0
    
    scroll_background()

    if current_window == "game": 
    # main_display.fill(COLOR_BLACK)

        keys = pygame.key.get_pressed()

        if keys[K_DOWN] and player_rect.bottom < HEIGHT:
            player_rect = player_rect.move(player_move_down)
        
        if keys[K_UP] and player_rect.top > 0:
            player_rect = player_rect.move(player_move_up)

        if keys[K_RIGHT] and player_rect.right < WIDTH:
            player_rect = player_rect.move(player_move_right)
        
        if keys[K_LEFT] and player_rect.left > 0:
            player_rect = player_rect.move(player_move_left)

        for enemy in enemies:
            enemy[1] = enemy[1].move(enemy[2])
            main_display.blit(enemy[0], enemy[1])

            if player_rect.colliderect(enemy[1]):
                current_window = "try_again"
                player_rect.x = 0
                player_rect.centery = HEIGHT // 2
                bonuses = []
                enemies = []
                

        for bonus in bonuses:
            bonus[1] = bonus[1].move(bonus[2])
            main_display.blit(bonus[0], bonus[1])

            if player_rect.colliderect(bonus[1]):
                score += 1
                bonuses.pop(bonuses.index(bonus))
                if score > highest_score:
                    highest_score = score
                    save_highest_score(highest_score)
                    
        
        for enemy in enemies:
            if enemy[1].left < 0:
                enemies.pop(enemies.index(enemy))
            
        
        for bonus in bonuses:
            if bonus[1].bottom >= HEIGHT:
                bonuses.pop(bonuses.index(bonus))
        
        main_display.blit(FONT.render(str (score), True, COLOR_BLACK), (WIDTH-50, 20))
        main_display.blit(player, player_rect)

        pygame.display.flip()

    elif current_window == "menu":
        # Show the menu
        show_menu(paused=True)
        current_window = "game"  # Return to the game after the menu

    elif current_window == "try_again":
        # Show the "Try Again" screen
        show_try_again_screen()
    
    elif current_window == "credits":
        show_credits_screen()

