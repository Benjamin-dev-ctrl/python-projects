import pgzrun
import random
HEIGHT=480
WIDTH=500
friendly_ship=Actor('friendlyspacecraft.png',(250,440))
enemy_fleet=[]
friendly_bullets=[]
enemy_bullets=[]
isboss=False
boss=Actor('enemy_boss.png',(100,50))
score=99
def draw ():
    global isboss
    if score<0:
        screen.blit('endscreen.png',(100,100))
        return
    screen.blit('spacebg.jpg',(0,0))
    friendly_ship.draw()
    if isboss == False:
        for i in enemy_fleet:
            i.draw()
        for i in enemy_bullets:
            i.draw()

    for i in friendly_bullets:
        i.draw()
    if score==100 and isboss==False:
        isboss=True
    if isboss == True:
        boss.draw()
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
        i.y+=1
    for i in friendly_bullets:
        i.y-=5
    for enemy_ship in enemy_fleet: 
        for bullet in friendly_bullets:
            if bullet.y>=480:
                friendly_bullets.remove(bullet)
            if enemy_ship.colliderect(bullet):
                enemy_fleet.remove(enemy_ship)
                score+=1
        if enemy_ship.colliderect(friendly_ship) and enemy_ship in enemy_fleet:
            score-=1
            enemy_fleet.remove(enemy_ship)
        if enemy_ship.y>=490:
            enemy_fleet.remove(enemy_ship)
    for enemy_bullet in enemy_bullets:
        enemy_bullet.y+=5
        if enemy_bullet.colliderect(friendly_ship):
            score-=10
            enemy_bullets.remove(enemy_bullet)
        if enemy_bullet.y>=480:
            enemy_bullets.remove(enemy_bullet)
    
        
def enemy_attack():
    enemy_Ship=random.choice(enemy_fleet)
    enemy_bullet=Actor('enemybullet.png',(enemy_Ship.x,enemy_Ship.y))
    enemy_bullets.append(enemy_bullet)
    clock.schedule(enemy_attack,2)
def on_key_down(key):
    if key == keys.SPACE:
        bullet=Actor('bullet.png',(friendly_ship.x,friendly_ship.y-5))
        friendly_bullets.append(bullet)
enemy_Fleet()
enemy_attack()
pgzrun.go()