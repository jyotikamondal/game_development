import os
import pygame
from PIL import Image
import random
import math
from pygame import mixer

# Initialize Pygame
pygame.init()

#create the screen
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("space_fun")

#icon image
image_path = "D:\\spaceship.png"
if os.path.exists(image_path):
    icon = pygame.image.load(image_path)
    pygame.display.set_icon(icon)
else:
    print("Image file not found:", image_path)

icon=pygame.image.load("spaceship.png")
pygame.display.set_icon(icon)


# main charater image
image_path2 = r"C:\Users\DELL\Music\git\ufo.png"
if os.path.exists(image_path2):
    spaceship = pygame.image.load(image_path2)
else:
    print("Image file not found:", image_path2)


# food charater image
image_path3 = r"C:\Users\DELL\Music\git_demo1\hamburger.png"
if os.path.exists(image_path3):
    food_0= pygame.image.load(image_path3)
else:
    print("Image file not found:", image_path3)


# background image
image_path5 = r"C:\Users\DELL\Music\git_demo1\background1.png"
if os.path.exists(image_path5):
    background_orginal= pygame.image.load(image_path5)
else:
    print("Image file not found:", image_path5)

#background sound
mixer.music.load(r"C:\Users\DELL\Music\git_demo1\game-music-loop-7-145285.mp3")
mixer.music.play(-1)

#bullet image
image_path4 = r"C:\Users\DELL\Music\git_demo1\bullet.png"
if os.path.exists(image_path4):
    bullet= pygame.image.load(image_path4)
else:
    print("Image file not found:", image_path4)


#player coordinates
playerImg=pygame.image.load("ufo.png")
playerX=360 #lenght
playerY=480 #height
playerX_change=0

#food coordinates
food_0XImg=[]
food_0X=[]
food_0Y=[]
food_0X_change=[]
food_0Y_change=[]
num_of_foods=6

for i in range(num_of_foods):
 food_0XImg.append(pygame.image.load("hamburger.png"))
 food_0X.append(random.randint(0,735)) #lenght
 food_0Y.append(random.randint(50,150)) #height
 food_0X_change.append(0.3)
 food_0Y_change.append(40)

#bullet coordinates
bullet_0Img=pygame.image.load("bullet.png")
bullet_0X=0 #lenght
bullet_0Y=480 #height
bullet_0X_change=0
bullet_0Y_change=10
bullet_state="ready" #ready - you can't see the bullet on the screen
#Fire- the bullet is currently moving

#score &font
score_value=0
font=pygame.font.SysFont('Arial',40)

textX=10
textY=10

#game over
over_font=pygame.font.SysFont('Arial',64)

def show_score(x,y):
    score=font.render("Score : "+str(score_value),True,(255,255,255))
    screen.blit(score,(x,y))

def game_over_text():
    over_text=over_font.render("GAME OVER",True,(255,255,255))
    screen.blit(over_text,(200,250))

#movement
def player(x,y):
    screen.blit(playerImg,(x,y))

def food_0(x,y,i):
    screen.blit(food_0XImg[i],(x,y))

def fire_bullet(x,y):
    global bullet_state
    bullet_state="fire"
    screen.blit(bullet_0Img,(x+16,y+10))

def isCollision(food_0X, food_0Y, bullet_0X, bullet_0Y):
    distance = math.sqrt((math.pow(food_0X - bullet_0X, 2)) + (math.pow(food_0Y - bullet_0Y, 2)))
    if distance < 27:
        return True
    else:
        return False

# Game loop
running = True
while running:

        #RGB
    screen.fill((0, 0, 255))  # Fill the screen with black
    #backgound image
    screen.blit(background_orginal,(0,0))
    #playerY-=0.2

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
   
         
         #if keystroke is pressed check whether its right or left
        if event.type==pygame.KEYDOWN:
            print("a keystroke is pressed")
            if event.key==pygame.K_LEFT:
                playerX_change=-2
            if event.key==pygame.K_RIGHT:
                playerX_change=2
            if event.key==pygame.K_SPACE:
                if bullet_state is "ready": 
                  bullet_sound=mixer.Sound(r"C:\Users\DELL\Music\git_demo1\laser-gun-81720.mp3")
                  bullet_sound.play()
                 #get the current x coordinate of the spaceship
                  bullet_0X=playerX
                  fire_bullet(bullet_0X,bullet_0Y)

        if event.type==pygame.KEYUP:
            if event.key==pygame.K_LEFT or event.key==pygame.K_RIGHT:
                playerX_change=0
                #to stop the spaceships

   
    # 5=5+-0.1 ->5=5-0.1
    #5=5+0.1 movement
    playerX+=playerX_change
   
    #boundary spaceship
    if playerX<=0:
        playerX=0
    elif playerX>=736:
        playerX=736


         #food movement
    for i in range(num_of_foods):

        #game over
        if food_0Y[i]>200:
            for j in range(num_of_foods):
                food_0Y[j]=2000
            game_over_text()
            break
        
        food_0X[i]+=food_0X_change[i]
        if food_0X[i]<=0:
           food_0X_change[i]=0.3
           food_0Y[i]+=food_0Y_change[i]
        elif food_0X[i]>=736:
           food_0X_change[i]=-0.3
           food_0Y[i]+=food_0Y_change[i]

        #collision
        collision=isCollision(food_0X[i], food_0Y[i], bullet_0X, bullet_0Y)
        if collision:
          explosion_sound=mixer.Sound(r"C:\Users\DELL\Music\git_demo1\large-underwater-explosion-190270.mp3")
          explosion_sound.play()

          bullet_0Y=480
          bullet_state="ready"
          score_value +=1
          food_0X[i]=random.randint(0,735) #lenght
          food_0Y[i]=random.randint(50,150) #height
        food_0(food_0X[i],food_0Y[i],i)

    #bullet movement
    if bullet_0Y<=0:
        bullet_0Y=480
        bullet_state="ready"
    if bullet_state is "fire":
        fire_bullet(bullet_0X,bullet_0Y)
        bullet_0Y-=bullet_0Y_change

    

        
    player(playerX,playerY)
    show_score(textX,textY)
    pygame.display.update()
    
 