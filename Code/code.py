import pygame, random, os, sys #IMPORTING NECESSARY LIBRARIES
import button #IMPORTING MODULE FOR MAIN MENU AND FOR PAUSE
from player import Player
from enemy import Enemy
from droppable import Droppable
from support import game_asset_paths, load_game_asset, load_image

pygame.init() # Initialising Pygame

HEIGHT = 680
WIDTH = 800
HEALTH_INCREASE_PER_LEVEL = 10
# Two variables above helps in setting up the basic window

WIN = pygame.display.set_mode((WIDTH,HEIGHT),pygame.RESIZABLE) #Setting up the basic window for the game


fullscreen = False #Checks if the user is in fullscreen or not
before_fullscreen = False #If this is false, the [no_fullscreen sound] is played
after_fullscreen_sound = True #When True, an audio is played for the mainmenu
# The three variables above will aid in checking whether if the window is in fullscreen or in the values of WIDTH AND HEIGHT


clock = pygame.time.Clock() #Helps to set FPS for the game


# -------------- GETTING ASSETS --------------------------- #

first_font = pygame.font.Font("UI related/FONTS/rainyhearts.ttf",24)
second_font = pygame.font.Font("UI related/FONTS/dogica.otf",40)
third_font = pygame.font.Font("UI related/FONTS/Retro Gaming.ttf",24)

game_icon = pygame.image.load("UI related/ICON/myicon.ico")

background_after_fullscreen = pygame.image.load("UI related/BACKGROUNDS/maybe_main_menu.png")
after_fullscreen = pygame.mixer.Sound("Sound Effects/after_fullscreen.mp3")

arena = load_image("UI related/BACKGROUNDS/arena.png") # --> Uses the load_image function from support.py as it is a game asset, rather than a menu asset.
shop_background = load_image("UI related/BACKGROUNDS/shop.png")
game_paused_image = pygame.transform.scale(pygame.image.load("UI related/BACKGROUNDS/game_paused.png"),(420,330))
resume_button_image = pygame.transform.scale(pygame.image.load("UI related/BUTTONS/resume_button.png"), (350,250))

back_to_main_menu = pygame.transform.scale(pygame.image.load("UI related/BUTTONS/back_mainmenu.png").convert_alpha(), (300,300))

start_button_img = pygame.transform.scale(pygame.image.load("UI related/BUTTONS/start_button.png"), (350,350))
exit_button_img = pygame.transform.scale(pygame.image.load("UI related/BUTTONS/exit_button.png"), (350,350))

game_over = pygame.mixer.Sound("Sound Effects/game_over.mp3")
game_pause = pygame.mixer.Sound("Sound Effects/game_pause.mp3")

click_button_sound = pygame.mixer.Sound("Sound Effects/button_click.mp3")
win_level = pygame.mixer.Sound("Sound Effects/win_level.mp3")
new_level = pygame.mixer.Sound("Sound Effects/new_level.mp3")
null = pygame.mixer.Sound("Sound Effects/null.mp3")
success = pygame.mixer.Sound("Sound Effects/success.mp3")
# -------- END OF ASSETS ------ #

pygame.display.set_icon(game_icon) #Removes the ugly snake on the window (finally)

running = True # Checks if the actual game is running
# Setting up player username
username = ""
MAX_USERNAME_LENGTH = 16


def loading_screen():
    pygame.display.set_caption("LOADING...") #Diffirentiates this screen from other screens 
    
    after_fullscreen.fadeout(1000) #Stops all audio played previously
    


    loading_messages = [
    "Destroy the enemy before you're destroyed.",
    "The shop doesn't appear every time.",
    "Keep an eye out for the shop.",
    "Beware of the banana peel.",
    "Keep your eyes open.",
    "No pressure. Just don't lose.",
    "Everything is under control. Hopefully."
    ]

    random_message = random.choice(loading_messages) #Gives user a message to read as they wait for the game to load

    asset_paths = game_asset_paths()  # --> Uses the function from support.py to get all the game asset paths (images and sounds) that need to be loaded.
    total_assets = len(asset_paths)  # --> Total number of assets to be loaded, used to calculate the loading progress.

    def draw_loading_screen(progress):
        WIN.fill("grey26") # Colour of the screen

        loading_bar_empty = pygame.draw.rect(WIN,"azure3", (WIDTH*0.36,HEIGHT * 0.525,400,10), 1) #The loading bar
        loading_bar_full = pygame.draw.rect(WIN,"white", (WIDTH*0.36,HEIGHT * 0.525,400 * progress,10)) #This is what fills up the loading bar

        loading_message_display = first_font.render(f"Tip : {random_message}", True, "white") #Outputs a tip for the player (how generous)
        loading_message_rect = loading_message_display.get_rect(center=(WIDTH * 0.36 + 200, HEIGHT * 0.45))
        WIN.blit(loading_message_display, loading_message_rect) #Actual display of the message
        
        loading_percentage = round(progress * 100, 1)
        loading_percentage_message = first_font.render(F"Loading : {loading_percentage}%", True, "white")
        WIN.blit(loading_percentage_message, ((WIDTH*0.47),(HEIGHT * 0.55))) #Outputting the percentage of how much loading is completed

    draw_loading_screen(0) # --> Initially draws the loading screen with 0% progress
    pygame.display.flip()

    for loaded_assets, asset_path in enumerate(asset_paths, start=1):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False

        load_game_asset(asset_path) # --> Assets are loaded one by one via this function from support.py.
        draw_loading_screen(loaded_assets / total_assets) # --> Updates the loading screen with the current progress.
        pygame.display.flip()
        clock.tick(60)

    return True # If all assets are loaded, the game will start and the loading screen will disappear.

def username_screen(screen_width, screen_height, current_username):
    pygame.display.set_caption("Choose Username")
    player_name = current_username
    username_input_rect = pygame.Rect(0,0, min(500, max(1, screen_width - 40)),56,) # Setting up the rectangle based upon the dimensions of the screen
    username_input_rect.center = (screen_width // 2, round(screen_height * 0.52)) # Will aid in displaying the username rectangle [Values used via trial and error]
    
    background = pygame.transform.scale(background_after_fullscreen,(screen_width, screen_height)) # For which username is selected at
    pygame.key.start_text_input()
    
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                global running
                running = False
                pygame.key.stop_text_input()
                return None

            # All the relevant possibilites as to what can happen

            if event.type == pygame.TEXTINPUT:
                if len(player_name) + len(event.text) <= MAX_USERNAME_LENGTH and event.text.isprintable():
                    player_name += event.text # The name of the player changes if the name isn't too long and no special symbols are used.
            
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_BACKSPACE: # To remove a letter of a name
                    player_name = player_name[:-1]
               
                elif event.key in (pygame.K_RETURN, pygame.K_KP_ENTER): # Once the name is selected (or no change at all), we go into the game
                    pygame.key.stop_text_input()
                    return player_name.strip() or "Player"  # We remove any spaces or any trailing characters if necessary
                
                elif event.key == pygame.K_ESCAPE: # Likewise here
                    pygame.key.stop_text_input()
                    return current_username.strip() or "Player"

        # What is to be displayed onto the screen.

        WIN.blit(background, (0, 0)) 
        
        title = third_font.render("CHOOSE YOUR USERNAME", True, "white") 
        WIN.blit(title, title.get_rect(center=(screen_width // 2, screen_height * 0.38)))
        
        instructions = first_font.render("Type your name, then press ENTER", True, "white")
        WIN.blit(instructions,instructions.get_rect(center=(screen_width // 2, screen_height * 0.45)),)
        
        pygame.draw.rect(WIN, "gray10", username_input_rect, border_radius=6)
        pygame.draw.rect(WIN, "white", username_input_rect, 2, border_radius=6)
        
        visible_name = player_name or "Type your name..."
        name_color = "white" if player_name else "gray75"
        name_text = first_font.render(visible_name, True, name_color)
        WIN.blit(name_text, name_text.get_rect(center=username_input_rect.center))
        
        pygame.display.flip()
        clock.tick(60)


def end_game(screen_width, screen_height): 
    game_over.play() # Plays the sound effect
    pygame.display.set_caption("Game Over")

    background = pygame.transform.scale(arena, (screen_width, screen_height))
    overlay = pygame.Surface((screen_width, screen_height), pygame.SRCALPHA)
    overlay.fill((0, 0, 0, 180))
    # Give the screen a dark overlay.
    
    game_over_title = second_font.render("GAME OVER", False, "white")
    title_rect = game_over_title.get_rect(center=(screen_width / 2, screen_height * 0.4))
    # Displaying the Game Over Text
    
    screen_duration = max(2000, round(game_over.get_length() * 1000))
    screen_started = pygame.time.get_ticks()
    # Setting a duration for as how long the screen is to remain 

    while pygame.time.get_ticks() - screen_started < screen_duration:
        # Keep the game-over screen visible for the configured duration.
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                global running
                running = False
                return False

        # Redraw the background, dark overlay, and title each frame.
        WIN.blit(background, (0, 0))
        WIN.blit(overlay, (0, 0))
        WIN.blit(game_over_title, title_rect)
        pygame.display.flip()
        # Limit the refresh loop to 60 frames per second.
        clock.tick(60)

    return True


def load_into_new_level(screen_width, screen_height):
    new_level.play()
    pygame.display.set_caption("New Level")

    background = pygame.transform.scale(arena, (screen_width, screen_height))
    overlay = pygame.Surface((screen_width, screen_height), pygame.SRCALPHA)
    overlay.fill((0, 0, 0, 180))
    # Give the screen a dark overlay.
    
    game_over_title = second_font.render("NEW LEVEL", False, "white")
    title_rect = game_over_title.get_rect(center=(screen_width / 2, screen_height * 0.4))
    # Displaying the Game Over Text

    screen_duration = max(2000, round(new_level.get_length() * 1000))
    screen_started = pygame.time.get_ticks()
    # Setting a duration for as how long the screen is to remain 

    while pygame.time.get_ticks() - screen_started < screen_duration:
        # Keep the New Level screen visible for the configured duration.
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                global running
                running = False
                return

        # Redraw the background, dark overlay, and title each frame.
        WIN.blit(background, (0, 0))
        WIN.blit(overlay, (0, 0))
        WIN.blit(game_over_title, title_rect)
        pygame.display.flip()
        # Limit the refresh loop to 60 frames per second.
        clock.tick(60)

    return True

def shop(player):
    pygame.display.set_caption("Shop")
    screen_width, screen_height = WIN.get_size()
    background_scale = min(screen_width / shop_background.get_width(), screen_height / shop_background.get_height(),)
    # To get the ratio by how much our background is being stretched by to the aspect ratio of the player's screen.
    
    # New size of the background after being stretched
    background_size = (max(1, round(shop_background.get_width() * background_scale)),max(1, round(shop_background.get_height() * background_scale)),)
    background_rect = pygame.Rect(0, 0, *background_size)
    background_rect.center = (screen_width // 2, screen_height // 2)
    background = pygame.transform.scale(shop_background, background_size)
    
    value_boxes = [ # All the diffirent info to be displayed
        (pygame.Rect(99, 318, 130, 39), lambda: str(player.exp), "white", 24),
        (pygame.Rect(535, 252, 111, 43), lambda: f"{round(player.health_being_updated)}/{player.health}", "white", 20),
        (pygame.Rect(530, 307, 119, 40), lambda: f"{player.base_speed:g}", "black", 22),
        (pygame.Rect(529, 353, 119, 30), lambda: str(player.sword_attributes["Damage"]), "black", 20),
        (pygame.Rect(719, 286, 177, 29), lambda: str(player.blue_blast_attributes["Damage"]), "black", 20),
        (pygame.Rect(710, 350, 180, 29), lambda: str(player.purple_blast_attributes["Damage"]), "black", 20),
        (pygame.Rect(190, 525, 53, 43), lambda: str(player.health_exp), "white", 22),
        (pygame.Rect(887, 620, 41, 49), lambda: str(player.blue_blast_attributes["exp_for_upgrade"]), "white", 22),
        (pygame.Rect(208, 742, 58, 47), lambda: str(player.speed_exp), "white", 22),
        (pygame.Rect(496, 639, 49, 47), lambda: str(player.purple_blast_attributes["exp_for_upgrade"]), "white", 22),
        (pygame.Rect(821, 517, 49, 43), lambda: str(player.sword_attributes["exp_for_upgrade"]), "white", 22),]

    def draw_value(canvas, box, text, color, preferred_size): # Drawing relevant info onto the shop
        # Start at the preferred size, then shrink it when necessary to fit its display box.
        font_size = preferred_size
        font = pygame.font.Font("UI related/FONTS/Retro Gaming.ttf", font_size)
        while font_size > 8 and (font.size(text)[0] > box.width or font.get_linesize() > box.height): # [Needed help from Copilot]
            font_size -= 1
            font = pygame.font.Font("UI related/FONTS/Retro Gaming.ttf", font_size)

        # Render the value and center it within the associated shop information box.
        value = font.render(text, False, color)
        canvas.blit(value, value.get_rect(center=box.center))

    while True:
        shop_canvas = shop_background.copy()
        for box, get_value, color, preferred_size in value_boxes: # Using all relevant info to display onto the screen
            draw_value(shop_canvas, box, get_value(), color, preferred_size)

        WIN.fill(shop_background.get_at((0, 0)))
        WIN.blit(pygame.transform.scale(shop_canvas, background_size), background_rect) # Drawing the shop

        # The loop in which the skills upgrade is going to happen.

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                global running
                running = False
                return False

            if event.type != pygame.KEYDOWN:
                continue

            if event.key in (pygame.K_RETURN, pygame.K_KP_ENTER):
                click_button_sound.play()
                return True


            # If an upgrade does occur, a sound effect is played with the relevant stats being changed alongisde changes in prices as well. 
            # If there isn't enough exp, a sound effect is used to show that the relevant stat cannot be upgraded

            if event.key == pygame.K_h:
                if player.exp >= player.health_exp:
                    success.play()
                    player.exp -= player.health_exp
                    player.health += player.health_upgrade_amount
                    player.health_being_updated += player.health_upgrade_amount
                    player.health_exp += 30
                    player.health_upgrade_amount += 25
                else:
                    null.play()
            elif event.key == pygame.K_b:
                blue_blast = player.blue_blast_attributes
                if player.exp >= blue_blast["exp_for_upgrade"]:
                    success.play()

                    player.exp -= blue_blast["exp_for_upgrade"]
                    blue_blast["Damage"] += blue_blast["upgrade_amount"]
                    blue_blast["exp_for_upgrade"] += 35
                    blue_blast["upgrade_amount"] += 2
                else:
                    null.play()
            elif event.key == pygame.K_s:
                if player.exp >= player.speed_exp:
                    success.play()

                    player.exp -= player.speed_exp
                    player.base_speed += player.speed_upgrade_amount
                    player.speed = player.base_speed
                    player.sprint_speed = player.base_speed * 2
                    player.speed_exp += 40
                    player.speed_upgrade_amount += 0.5
                else:
                    null.play()
            elif event.key == pygame.K_p:
                purple_blast = player.purple_blast_attributes
                if player.exp >= purple_blast["exp_for_upgrade"]:
                    success.play()

                    player.exp -= purple_blast["exp_for_upgrade"]
                    purple_blast["Damage"] += purple_blast["upgrade_amount"]
                    purple_blast["exp_for_upgrade"] += 45
                    purple_blast["upgrade_amount"] += 2
                else:
                    null.play()
            elif event.key == pygame.K_g:
                sword = player.sword_attributes
                if player.exp >= sword["exp_for_upgrade"]:
                    success.play()
                    
                    player.exp -= sword["exp_for_upgrade"]
                    sword["Damage"] += sword["upgrade_amount"]
                    sword["exp_for_upgrade"] += 50
                    sword["upgrade_amount"] += 2
                else:
                    null.play()

        pygame.display.flip()
        clock.tick(60)

def play(play_width,play_height,player_name): # This subroutine is where the actual game will occur
    pygame.key.stop_text_input()
    playing = True
    level = 1
    arena_bigger = pygame.transform.scale(arena, (WIDTH,HEIGHT))
    WIN.blit(arena_bigger, (0,0))
    pygame.display.flip()
    me = Player(100, 5 + level - 1, 1 + level - 1,0, WIN, player_name)

    enemy_1 = Enemy(100,100,7,5,WIN)
    droppable = Droppable(WIN, me)
    pygame.display.set_caption("Zain's Game")

# ---- Changes above are to set up for what is to come next ---

    while playing:
        WIN.blit(arena_bigger, (0,0)) #Remove everything from main menu
        me.player_update(enemy_1)
        me.update()

        enemy_1.enemy_update(me)
        enemy_1.update()

        # Start the next level after the current enemy is defeated.
        if enemy_1.enemy_health <= 0 and enemy_1.frame_index == 0:
            level += 1
            if not load_into_new_level(play_width, play_height):
                playing = False
                continue

            if random.random() < 0.5 and not shop(me):
                playing = False
                continue

            # All Relevant player variables to be updated
            player_health = me.health + HEALTH_INCREASE_PER_LEVEL
            current_health = me.health_being_updated
            player_speed = me.base_speed + 1
            player_exp = me.exp
            health_exp = me.health_exp
            health_upgrade_amount = me.health_upgrade_amount
            speed_exp = me.speed_exp
            speed_upgrade_amount = me.speed_upgrade_amount
            blue_blast_attributes = me.blue_blast_attributes.copy()
            purple_blast_attributes = me.purple_blast_attributes.copy()
            sword_attributes = me.sword_attributes.copy()
            
            me = Player(player_health, player_speed, level, player_exp, WIN, me.username)
            
            me.health_exp = health_exp
            me.health_upgrade_amount = health_upgrade_amount
            me.speed_exp = speed_exp
            me.speed_upgrade_amount = speed_upgrade_amount
            me.blue_blast_attributes = blue_blast_attributes
            me.purple_blast_attributes = purple_blast_attributes
            me.sword_attributes = sword_attributes
            me.health_being_updated = current_health

            droppable = Droppable(WIN, me)
            enemy_1 = Enemy(100, 100, 7 + level - 1, 5 + level - 1, WIN)
            
        droppable.update_with_player(me)

        if not me.is_player_alive and me.frame_index == 0: # If the player has lost all of its health AND THE DEATH ANIMATION HAS FULLY PLAYED, we go into the end_game() function.
            end_game(play_width, play_height)
            playing = False
            continue
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    status =  pause(play_width, play_height) # Goes into a diffirent subroutine
                    
                    if status == "MAIN MENU": #We leave this subroutine to go to the main menu
                        WIN.fill("black")
                        playing = False

        pygame.display.flip()
        clock.tick(60) #To not fry the CPU when the game is paused

def pause(screen_width,screen_hEIGHT):
    
    pause_active = True #Checks if the user has paused the game
    game_pause.play()
    pygame.display.set_caption("Pause")
    pygame.display.flip()
    #print(f"WIDTH: {screen_width}, HEIGHT: {screen_hEIGHT}")

    pygame.display.flip()

    while pause_active:
        
        WIN.fill("black")
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()

    # -- Outputting Assets for the pause section of the game -- #
    
        WIN.blit(game_paused_image,(screen_width*0.35,screen_hEIGHT*0.05))
        resume_button = button.Button((screen_width*0.15),(screen_hEIGHT*0.5),resume_button_image, 1,0,0)
        back_to_main_menu_button = button.Button((screen_width*0.5),(screen_hEIGHT*0.5),back_to_main_menu,1,0,0 )
    
    # -- End of outputting asssets -- #


        if resume_button.draw(WIN): #If the user wants to continue the game
            click_button_sound.play() # Sound effect to show the button is pressed
            
            while pygame.mouse.get_pressed()[0]: #Ensures that the button  is only clicked once
                pygame.event.pump()
            pygame.time.delay(25) #Small delay between button being pressed and output to make it look smoother
            
            return "MENU" #Goes back to the play subroutine
        
        elif back_to_main_menu_button.draw(WIN): #If the user wants to return to main menu
            click_button_sound.play() # Sound effect to show the button is pressed
            
            while pygame.mouse.get_pressed()[0]:  #Ensures that the button  is only clicked once
                pygame.event.pump()
            pygame.time.delay(25) #Small delay between button being pressed and output to make it look smoother

            return "MAIN MENU"  #Goes back to the play subroutine

        pygame.display.flip()

        clock.tick(60)

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        
        elif event.type == pygame.WINDOWMAXIMIZED: # When the user's window takes up the fullscreen
            fullscreen = True
            
            get_width , get_height = pygame.display.get_window_size() #We get the dimensions of the user's actual screen
            WIDTH = get_width
            HEIGHT = get_height #The two values WIDTH AND HEIGHT will update the WIN dimensions
            
            after_fullscreen.play(-1,0,500) #This will play the main menu audio
            after_fullscreen_sound = True   

        elif event.type == pygame.WINDOWRESTORED: # When the user presses the middle button
            
            fullscreen = False
            after_fullscreen.stop() #No audio shall play outside fullscreen
            after_fullscreen_sound = False

        elif event.type == pygame.WINDOWMINIMIZED: #The game screen is gone but NOT stopped
            
            after_fullscreen_sound = False
            after_fullscreen.stop() #No audio is to play while minimized
            
## -- Performance Fix --> Minimising CPU Utilisation by fixing loop indenation and timing -- ##
    if fullscreen == False: # When the user is not in fullscreen
        if before_fullscreen == False: 
                
            before_fullscreen = True # All the things needed for this part will be presented.

            # ----- Telling user to go fullscreen ----- #

            pygame.display.set_caption("Fullscreen Needed")
                
            WIN.fill("antiquewhite4")

            message = first_font.render("Fullscreen is needed to play this game ", False, "white")
            WIN.blit(message, (220,330))

    else: #When the user goes into fullscreen
        if before_fullscreen == True: #Just in case
            before_fullscreen = False 
            
            # ---- The Main Menu ---- #
        if after_fullscreen_sound == False: # This will aid us in playing this audio once the user returns from the pause menn
            pygame.mixer.music.set_volume(0.3)
            after_fullscreen.play(-1,0,500)
            after_fullscreen_sound = True

        pygame.display.set_caption("Main Menu")
        menu_surface = pygame.Surface(WIN.get_size())
        menu_width, menu_height = menu_surface.get_size()
        menu_surface.blit(pygame.transform.scale(background_after_fullscreen,(menu_width,menu_height)), (0, 0))

        greetings = second_font.render("A Fighter Game", False, "white")
            #pygame.draw.rect(WIN,"gray68", (WIDTH*0.35,HEIGHT*0.075, 445,HEIGHT*0.1))

        menu_surface.blit(greetings,(menu_width*0.325,menu_height*0.15))

        start_button_actual = button.Button((menu_width*0.375),(menu_height * 0.2), start_button_img,1, 0,-230)
        exit_button_actual = button.Button((menu_width*0.375),(menu_height * 0.5), exit_button_img,1,0,-230)

        if start_button_actual.draw(menu_surface): #When the user clicks on the start button
            after_fullscreen_sound = False #Stops audio being played
                
            click_button_sound.play() #Shows that button is pressed
                
            while pygame.mouse.get_pressed()[0]:  #Ensures that the button  is only clicked once
                pygame.event.pump()
            pygame.time.delay(25) #Makes things look smoother

            if loading_screen():
                player_name = username_screen(WIDTH, HEIGHT, username)
                if player_name is None:
                    running = False
                else:
                    username = player_name
                    play(WIDTH,HEIGHT,username) # The game starts
            else:
                running = False

        if exit_button_actual.draw(menu_surface): # When exit button is pressed                                
            click_button_sound.play()
                
            while pygame.mouse.get_pressed()[0]:  #Ensures that the button  is only clicked once
                after_fullscreen.fadeout(20)
                pygame.event.pump()

                pygame.time.delay(20) #Makes things look smoother


                running = False # The game stops
        WIN.blit(menu_surface, (0, 0))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
