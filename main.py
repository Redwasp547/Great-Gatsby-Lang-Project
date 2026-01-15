import pygame

pygame.init()

screen = pygame.display.set_mode((640, 640))

sethImg1 = pygame.image.load('sethHeadReal.png').convert_alpha()

sethImg1 = pygame.transform.scale(sethImg1, 
                                 (sethImg1.get_width() * .1, 
                                  sethImg1.get_height() * .1))

sethImg2 = pygame.image.load('sethHeadReal.png').convert_alpha()

sethImg2 = pygame.transform.scale(sethImg2, 
                                 (sethImg2.get_width() * .1, 
                                  sethImg2.get_height() * .1))

sethBall = pygame.image.load('sethHeadReal.png').convert_alpha()

sethBall = pygame.transform.scale(sethBall, 
                                 (sethBall.get_width() * .1, 
                                  sethBall.get_height() * .1))


running = True

x = 0
y = 300
x2 = 200
y2 = 300
x3 = 600

clock = pygame.time.Clock()

deltaTime = 0.1
movingUp = False
movingDown = False
ballDirx = -1
ballDiry = -1
yVelocityPlayer = 0
yVelocityBall = 0
playColl = False
while running:
    screen.fill((255, 255, 255))
    
    screen.blit(sethImg1, (x, y))
    screen.blit(sethBall, (x2, y2))
    screen.blit(sethImg2, (x3, y2))

    hitbox =  pygame.Rect(x, y, sethImg1.get_width(), sethImg1.get_height())
    hitbox2 =  pygame.Rect(x2, y2, sethBall.get_width(), sethBall.get_height())
    hitbox3 =  pygame.Rect(x3, y2, sethImg2.get_width(), sethImg2.get_height())

    wall1 =  pygame.Rect(0, 0, 690, 50)
    wall2 =  pygame.Rect(0, 640, 640, 50)

    collision = hitbox.colliderect(hitbox2)

    if collision:
        playColl = True
    else:
        playColl = False

    if collision == False:
        collision = hitbox3.colliderect(hitbox2)
    
    collisiony = wall1.colliderect(hitbox2)

    if collisiony == False:
        collisiony = wall2.colliderect(hitbox2)
    
    if movingDown:
        y += 225 * deltaTime
    if movingUp:
        y += -225 * deltaTime

    if collisiony:
        ballDiry *= -1


    if collision and playColl:
        ballDirx *= -1
        yVelocityBall += yVelocityPlayer
    elif collision:
        ballDirx *= -1
        
    
    y2 += (yVelocityBall * ballDiry)
    
    x2 += (150 * ballDirx) * deltaTime 
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_w:
                movingUp = True
                yVelocityPlayer = 150 * deltaTime 
        if event.type == pygame.KEYUP:
            if event.key == pygame.K_w:
                movingUp = False
                yVelocityPlayer = 0
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_s:
                movingDown = True
                yVelocityPlayer = -150 * deltaTime 
        if event.type == pygame.KEYUP:
            if event.key == pygame.K_s:
                movingDown = False
                yVelocityPlayer = 0

    pygame.display.flip()

    deltaTime = clock.tick(60) / 1000
    deltaTime = max(0.001, min(0.1, deltaTime))
pygame.quit()



#to start venv code
#.\\env\\Scripts\\activate.bat 
#python main.py