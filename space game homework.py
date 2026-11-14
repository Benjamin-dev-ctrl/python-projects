import pgzrun
import random
HEIGHT=480
WIDTH=500
friendly_ship=Actor('friendlyspacecraft.png',(250,440))
enemy_fleet=[]
friendly_bullets=[]
score=0
def draw ():
    screen.blit('spacebg.jpg',(0,0))
    friendly_ship.draw()
    for i in enemy_fleet:
        i.draw()
    for i in friendly_bullets:
        i.draw()
    screen.draw.text('score: '+str(score),(40,20))
def enemy_Fleet ():
    for i in range(5):
        enemy_ship=Actor('spacecraft.png',(50+i*100,0))
        enemy_fleet.append(enemy_ship)
    clock.schedule(enemy_Fleet,3)
def update ():
    global score
    if keyboard.a:
        friendly_ship.x-=3
    if keyboard.d:
        friendly_ship.x+=3
    for i in enemy_fleet:
        i.y+=3
    for i in friendly_bullets:
        i.y-=5
    for enemy_ship in enemy_fleet:
        for bullet in friendly_bullets:
            if enemy_ship.colliderect(bullet):
                enemy_fleet.remove(enemy_ship)
                score+=1

def on_key_down(key):
    if key == keys.SPACE:
        bullet=Actor('bullet.png',(friendly_ship.x,friendly_ship.y-5))
        friendly_bullets.append(bullet)
enemy_Fleet()
pgzrun.go()