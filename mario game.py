import pgzrun
WIDTH=800
HEIGHT=450
jump=False
mario=Actor('mario.png',(100,340))
def draw():
    screen.blit('mario_bg.jpg',(0,0))
    mario.draw()
def update():
    global jump
    if mario.y<340 and jump==False:
        mario.y+=1.5
    if keyboard.w and jump==False and mario.y>320:
        jump=True
        for i in range(50):
            mario.y-=2
        jump=False



pgzrun.go()