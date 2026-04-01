from random import randint
import pgzrun

WIDTH=500
HEIGHT=309
TITLE="SNOWMAN GAME"

gifts_left = 10

snowman=Actor("snowman")
gift=Actor("gift")

snowman.pos=(100,100)
gift.pos=(200,100)

def draw():
    screen.fill("black")
    screen.blit("snowbackground",(0,0))
    snowman.draw()
    gift.draw()
    screen.draw.text("Gifts left: " +str(gifts_left), color="white",topleft=(10,10))

    if gifts_left == 0:
        screen.fill("light blue")
        screen.draw.text("All gifts collected!", color="black", midtop=(200,10))

def move_gift():
    gift.x=randint(50,450)
    gift.y=randint(50,259)

def update():
    global gifts_left

    if gifts_left > 0:
        if keyboard.right:
            snowman.x=snowman.x+2
        if keyboard.left:
            snowman.x=snowman.x-2
        if keyboard.up:
            snowman.y=snowman.y-2
        if keyboard.down:
            snowman.y=snowman.y+2
        
        if snowman.colliderect(gift):
            gifts_left = gifts_left - 1
            move_gift()

pgzrun.go()