import pgzrun
import random
HEIGHT=480
WIDTH=500
enemy_count=0
boss_hp=100
friendly_ship=Actor('friendlyspacecraft.png',(250,440))
enemy_fleet=[]
friendly_bullets=[]
enemy_bullets=[]
boss_bullets=[]
isboss=False
boss=Actor('enemy_boss.png',(250,50))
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
    if enemy_count==100 and isboss==False:
        isboss=True
        boss_attack()
    if isboss==True:
        for Bullet in boss_bullets:
            Bullet.draw()
        boss.draw()
    screen.draw.text('score: '+str(score),(40,20))
def enemy_Fleet ():
    for i in range(5):
        enemy_ship=Actor('spacecraft.png',(50+i*100,0))
        enemy_fleet.append(enemy_ship)
    clock.schedule(enemy_Fleet,3)
def update ():
    global boss_hp,score,isboss,enemy_count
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
            if enemy_ship.colliderect(bullet) and isboss==False:
                enemy_fleet.remove(enemy_ship)
                enemy_count+=50
                score+=1
                friendly_bullets.remove(bullet)
            if boss.colliderect(bullet):
                boss_hp+=-1
                friendly_bullets.remove(bullet)
        if enemy_ship.colliderect(friendly_ship) and enemy_ship in enemy_fleet and isboss==False:
            score-=1
            enemy_fleet.remove(enemy_ship)
        if enemy_ship.y>=490 and enemy_ship in enemy_fleet and isboss==False:
            enemy_fleet.remove(enemy_ship)
    for enemy_bullet in enemy_bullets:
        enemy_bullet.y+=5
        if enemy_bullet.colliderect(friendly_ship):
            score-=10
            enemy_bullets.remove(enemy_bullet)
        if enemy_bullet.y>=480 and enemy_bullet in enemy_bullets:
            enemy_bullets.remove(enemy_bullet)
    if enemy_count>=100:
        boss.y+=0.1
    if boss_hp<0 and isboss==True:
        isboss=False
        score+=100
    for Bullet in boss_bullets:
        Bullet.y+=3
        if Bullet.colliderect(friendly_ship):
            boss_bullets.remove(Bullet)
            score-=10
    if enemy_count==100 and isboss==False:
        isboss=True
        boss_hp=100
        enemy_count=0
        boss_attack()
        
def enemy_attack():
    enemy_Ship=random.choice(enemy_fleet)
    enemy_bullet=Actor('enemybullet.png',(enemy_Ship.x,enemy_Ship.y))
    enemy_bullets.append(enemy_bullet)
    clock.schedule(enemy_attack,2)
def boss_attack():
    pos=(random.randint(230,270),boss.y)
    boss_bullet=Actor('enemybullet.png',pos)
    boss_bullets.append(boss_bullet)
    if isboss==True:
        clock.schedule(boss_attack,2)
def on_key_down(key):
    if key == keys.SPACE:
        bullet=Actor('bullet.png',(friendly_ship.x,friendly_ship.y-5))
        friendly_bullets.append(bullet)
enemy_Fleet()
enemy_attack()
pgzrun.go()