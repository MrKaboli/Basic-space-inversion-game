import pygame
import random
import math
from pygame import mixer

#Initialize pygame
pygame.init()

# Create the screen
screen = pygame.display.set_mode((800, 600))

#Title and Icon
pygame.display.set_caption("Kaboli's Space invasion")
icon= pygame.image.load('assets/spaceship.png')
pygame.display.set_icon(icon)
background = pygame.image.load('assets/Background.jpg')

#Add Music
mixer.music.load('assets/background_music.mp3')
mixer.music.set_volume(0.3)
mixer.music.play(-1)

#Player variables
player_img = pygame.image.load('assets/spacecraft.png')
player_x = 368
player_y = 500
player_x_change = 0

#Enemy variables
enemy_img= []
enemy_x = []
enemy_y = []
enemy_x_change = []
enemy_y_change = []
number_of_enemies = 8
for e in range(number_of_enemies):
    enemy_img.append(pygame.image.load('assets/enemy.png'))
    enemy_x.append(random.randint(0, 736))
    enemy_y.append(random.randint(50, 200))
    enemy_x_change.append(0.5)
    enemy_y_change.append(50)


#Bullet variables
bullet_img= pygame.image.load('assets/bullet.png')
bullet_x = 0
bullet_y = 500
bullet_x_change = 0
bullet_y_change = 3
visible_bullet = False

#Score Variable
score = 0
my_font = pygame.font.Font('freesansbold.ttf', 32)
text_x = 10
text_y = 10

#End Of Game Text
end_font = pygame.font.Font('freesansbold.ttf', 40)


def final_text():
    my_final_font =end_font.render('GAME OVER', True, (255, 255, 255))
    screen.blit(my_final_font, (250, 250))

#Show Score Function
def show_score(x,y):
    text = my_font.render(f'Score: {score}', True, (255, 255, 255))
    screen.blit(text, (x, y))

#Player function
def player(x, y):
    screen.blit(player_img, (x, y))


#Enemy function
def enemy(x, y, en):
    screen.blit(enemy_img[en], (x, y))

#Shoot Bullet Function
def shoot(x, y):
    global visible_bullet
    visible_bullet = True
    screen.blit(bullet_img, (x + 16, y + 10))

#Detect Collision Function

def there_is_a_collision(x_1, y_1, x_2, y_2):
    distance = math.sqrt(math.pow(x_1 - x_2, 2) + math.pow(y_2 - y_1, 2))
    if distance < 27:
        return True
    else:
        return False

#Game loop
is_running = True
while is_running:
    #Background Image
    screen.blit(background, (0, 0))

    #Event iteration
    for event in pygame.event.get():

        #Closing Event
        if event.type == pygame.QUIT:
            is_running = False

        #Press Arrow Key Event
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                player_x_change = -1
            if event.key == pygame.K_RIGHT:
                player_x_change = 1

            if event.key == pygame.K_SPACE:
                bullet_sound = mixer.Sound('assets/shot.mp3')
                bullet_sound.play()
                if not visible_bullet:
                    bullet_x=player_x
                    shoot(bullet_x, bullet_y)

        #Release Key Event
        if event.type == pygame.KEYUP:
            if event.key == pygame.K_LEFT or event.key == pygame.K_RIGHT:
                player_x_change = 0

    #Modify Player Location
    player_x += player_x_change

    #keep Player Inside Screen
    if player_x <= 0:
        player_x = 0
    elif player_x >= 736:
        player_x = 736

    # Modify Enemy Location
    for enem in range(number_of_enemies):
        #End Of Game
        if enemy_y [enem] > 500:
            for k in range(number_of_enemies):
                enemy_y[k] = 1000
            final_text()
            break
        enemy_x[enem]+= enemy_x_change[enem]

    # keep Enemy Inside Screen
        if enemy_x[enem] <= 0:
            enemy_x_change [enem]= 1
            enemy_y[enem] += enemy_y_change[enem]
        elif enemy_x[enem]>= 736:
            enemy_x_change [enem]= -1
            enemy_y[enem] += enemy_y_change[enem]

        # Collision
        collision = there_is_a_collision(enemy_x[enem], enemy_y[enem], bullet_x, bullet_y)
        if collision:
            collision_sound =mixer.Sound('assets/punch.mp3')
            collision_sound.play()
            bullet_y = 500
            visible_bullet = False
            score += 1
            print(score)
            enemy_x[enem] = random.randint(0, 736)
            enemy_y[enem]= random.randint(50, 200)
        enemy(enemy_x[enem], enemy_y[enem], enem)

    #Bullets Movement
    if bullet_y <= -64:
        bullet_y = 500
        visible_bullet = False
    if visible_bullet:
        shoot(bullet_x, bullet_y)
        bullet_y -= bullet_y_change

    player(player_x, player_y)

    show_score(text_x, text_y)

    #Update
    pygame.display.update()