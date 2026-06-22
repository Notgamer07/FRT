import pygame
import random
from os.path import dirname, join

# helper handlers for various functionality like displaying or gathering data
from display_Elements import *
from datahandle import Question

# Audio management 
from audio import *

# Packages for vaious fundamental elements
from UI import Block, Label


# A GameState object will be create that will store the running game's state so that powerups can modify them
class GameState:
    invisible = False
    pass

def collision(obj, player, button)->bool | None:
    # Checks whether the button has collided or not and if collided, is it correct button or not
    # Returns None, if not collided
    # Returns True, if block/button collided and correct block/block.
    # Returns False, if block/butoon collided but incorrect block/block.
    if player.colliderect(button.rect):
        if obj.correct == button.text:
            return True
        else:
            return False
    return None

def heart(lifes): # Draws the Heart on the Screen
    for i in range(lifes):
        health_rect.center = (WIDTH-50-i*22, 20)
        screen.blit(health, health_rect)

pygame.init()


WIDTH = 800
HEIGHT = 600
screen = pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption("FRT : Please Do Enjoy :) ")

from PowerUps import PowerUpManager

# object of GameState, it needs to ahve running game's state
game = GameState()

playerWidth = 90
playerHeight = 20
playerColor = (255,255,255) #white
player = pygame.Rect(WIDTH//2,HEIGHT,playerWidth,playerHeight)
player.center = (WIDTH//2, HEIGHT-(playerHeight//2)- 4 ) # -4 is the padding of the player from the bottom
playerPos = pygame.math.Vector2(player.center)

health = pygame.image.load(join(dirname(__file__), "img", "red-heart.png")).convert_alpha()
health_rect = health.get_rect()
game.lifes = 3

'''TO HANDLE PLAYER MOVEMENT'''
speed = 400
direction = pygame.math.Vector2(0,0)

game.score = 0

game.ques = Question() 
game.label = Label(
        0, 0, (450, 40), game.ques.question,
        color=(0,0,0), text_color=(177, 90, 255),
        font=('Arial', 40), bold=True,
        autofit=True
    )
game.label.rect.center = (400,70)

menuButtons = menu_button()


clock = pygame.time.Clock()
current_screen = 'menu'

# Timers
spawnTimer = 0 # PowerUps Spawn Timer
blocksTime = 0 # Block Spawn Timer

game.speedOfBlock = 200

power : PowerUpManager = PowerUpManager()

all_block = pygame.sprite.Group()
settings : SettingsUI = SettingsUI()
run = True
while run:
    globalTime = pygame.time.get_ticks()
    dt = clock.tick(200) / 1000 #delta time in seconds, FPS is set 200 for smooth animation.
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
        if event.type == pygame.KEYDOWN and current_screen == 'game':
            if event.key == pygame.K_RSHIFT:
                power.use_next(game)
            
    '''MENU SCREEN'''
    if current_screen == 'menu':
        screen.fill((0,0,0))
        cooldownTimer = 2000 # 2 seconds
        spawnCoolDown = 3500 # 3.5 seconds 
        
        draw_background(screen)
        for i,block in enumerate(menuButtons):
            block.draw(screen)
            if block.isClicked():
                if i == 0:
                    current_screen = 'game'
                    update_state() # imported form Audio.py. updates audio settings in case nay change is made in the setting after opening up the game
                elif i == 1:
                    current_screen = 'settings'
                else:
                    run = False

        pygame.display.flip()
        continue

    '''SETTING SCREEN'''
    if current_screen == 'settings':
        screen.fill((0,0,0))
        draw_background(screen)
        settings.draw(screen)
        if settings.back_pressed():
            current_screen = 'menu'
        pygame.display.flip()
        continue

    '''DEFEAT SCREEN'''
    if current_screen == 'defeat':
        
        screen.fill((0,0,0))
        draw_background(screen)
        draw_score(screen,game.score)
        draw_best_score(screen, settings.game_state["Best Score"])
        current_screen=draw_defeat(screen)
        
        if current_screen == 'quit':
            run=False
            break
        elif current_screen == 'game':
            update_state()
            game.score = 0 # Update the score
            game.lifes = 3 # Refill the lives
            game.ques.reload_data() # Reload all the data.
            game.ques.next_question() # Load The question
            game.label.set_text(game.ques.question) # Set the question onto the label to change the previously set label
            all_block.empty() # empty all the blocks of the previous game
            falling_block(game.ques,all_block) # load a new block
        continue
    
    '''VICTORY SCREEN'''
    if current_screen == 'victory':
        screen.fill((0,0,0))
        draw_background(screen)
        current_screen = draw_victory(screen, game.score)
        if current_screen == 'game':
            update_state()
            game.score = 0 # Starts the score from 0
            game.lifes = 3 # Refill The lifes
            game.ques.reload_data() # Load the 30 question into the class again
            game.ques.next_question() # Load the question into the object
            game.label.set_text(game.ques.question) # reset the label to the lastest question
            all_block.empty() # Delete all the blocks of previous game
            falling_block(game.ques,all_block) # Load a New Block
        elif current_screen == 'quit':
            break
        continue



    '''GAME SCREEN'''
    # Timer to summon Falling Block
    if (globalTime - blocksTime) >= cooldownTimer:
        blocksTime = pygame.time.get_ticks()
        falling_block(game.ques, all_block)
        if game.score >= 27 and cooldownTimer >= 350:
            cooldownTimer = 200 
        elif game.score > 21 and cooldownTimer >= 800:
             cooldownTimer = 400
        elif game.score > 9 and cooldownTimer >= 1000:
            cooldownTimer =  800
        elif cooldownTimer >= 1600:
            cooldownTimer = 2000 - (game.score%7) * 100 # The range of cooldown 1400 - 2000 
        cooldownTimer += random.randint(0,5)*50  #adding 0.0 to 0.5s randomness in summoning falling blocks

    if (globalTime - spawnTimer) >= spawnCoolDown:
        check = all_block.sprites()[-1].rect.x  # x coordinate of last addded Block 
        mid = HEIGHT // 2
        upper = max(check,mid)
        x = ( check + 32 + mid ) % HEIGHT # x coordinate of last added block already uses random x so this 
        # just ensures that it isn't overlapping with that last added block in case it was added not that long ago and also that it 
        #  is in the bounds of the screen with Mod HEIGHT 
        
        helper = max(cooldownTimer, 2000)
        diff = ( spawnCoolDown - helper ) % 2000
        spawnCoolDown = spawnCoolDown + diff + cooldownTimer // 5 
        # doing same thing as before, ensuring that powerups are spawing at psudo - random times  

        power.spawn(x) # spawining the power and adding it to pickups
        
        spawnTimer = pygame.time.get_ticks()

    # Speed of Falling Blocks
    if game.score>=9 and game.score < 18 and game.speedOfBlock != 240:
        game.speedOfBlock = 240
    elif game.score < 27 and game.score >= 18 and game.speedOfBlock != 290:
        game.speedOfBlock = 290
    elif game.score >= 27 and game.speedOfBlock != 350:
        game.speedOfBlock = 350

    """Collision"""
    isPowerCollide = power.check_collision(player)
    if game.invisible is True:  # if the player has invisibility power activated then ignore all collision
        pass
    elif isPowerCollide:
        power.collect(isPowerCollide)
        isPowerCollide.kill()
    else:
        collidedBlock : list[Block, bool] =[None, None] # variable to store the collided blocks
        for block in all_block:
            result = collision(game.ques, player, block) # Checked whether the block has collided or not.. 
            if result is True: 
                collidedBlock = [block, True] # Store the collided button state as correct block
                break
            elif result is False:
                collidedBlock = [block, False] # store the collided button state as incorrect block
                break
        if collidedBlock[0] is not None: # Works when button/block has collided
            if collidedBlock[1] == True: # Correct block/button 
                game.score += 1 
                play(sfx="ScoreUp")
                try:
                    game.ques.next_question()
                    game.label.set_text(game.ques.question)
                except IndexError:
                    current_screen = "victory"
            elif collidedBlock[1] == False: # Incorrect button collided
                game.lifes -= 1
                if game.lifes == 0:
                    settings.game_state["Best Score"] = max(settings.game_state["Best Score"], game.score)
                    settings._update_game_state("Best Score", settings.game_state["Best Score"])
                    current_screen = 'defeat'
            all_block.remove(block)

        # Player Movement
    direction = pygame.math.Vector2(0, 0)
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and player.left >= 0: #Pressing Left and player isn't out of bounds of left screen
        direction.x = -1
    elif keys[pygame.K_RIGHT] and player.right <= WIDTH: #Pressing Right and player isn't out of right screen
        direction.x = 1

    playerPos += direction * speed * dt
    player.center = (round(playerPos.x), round(playerPos.y))

    for block in all_block.copy():  # iterate over a copy
        if block.rect.top > HEIGHT:  
            all_block.remove(block)

    power.update(game,dt)

    # we draw  background->button ->label->player .. so that player is above button and button is behind label
    screen.fill((0,0,0))
    draw_background(screen)
    all_block.update(dt, game.speedOfBlock)
    # Draw all blocks
    all_block.draw(screen)
    power.pickups.update(dt,game.speedOfBlock,HEIGHT)
    power.pickups.draw(screen)
    
    draw_label(screen,game.label)
    for i, powerups in enumerate(power.inventory):
        powerPos = (10 + i * 35, 70)
        pygame.draw.rect(screen, (255,255,0),(powerPos[0] - 2, powerPos[1] - 2, 36, 36),2)  
        #  32 is the size of powerups images + 4 padding = 36
        screen.blit(powerups.IMG,powerPos)


    pygame.draw.rect(screen,playerColor,player,border_radius = 8)
    draw_score(screen,game.score)
    heart(game.lifes)
    pygame.display.flip()
pygame.quit()
