import pygame

pygame.init()

screen = pygame.display.set_mode((640, 640))

background = pygame.image.load('background.png').convert_alpha()

background = pygame.transform.scale(background, 
                                 (background.get_width() * 6.4, 
                                  background.get_height() * 6.4))

daisyImg = pygame.image.load('daisy.png').convert_alpha()

daisyImg = pygame.transform.scale(daisyImg, 
                                 (daisyImg.get_width() * 2, 
                                  daisyImg.get_height() * 2))

successImg = pygame.image.load('money.png').convert_alpha()

successImg = pygame.transform.scale(successImg, 
                                 (successImg.get_width() * 2, 
                                  successImg.get_height() * 2))

gatsbyBall = pygame.image.load('gatsby head pixilart.png').convert_alpha()

gatsbyBall = pygame.transform.scale(gatsbyBall, 
                                 (gatsbyBall.get_width() * 1.7, 
                                  gatsbyBall.get_height() * 1.7))

gatsbyPredict = pygame.image.load('tracer.png').convert_alpha()

gatsbyPredict = pygame.transform.scale(gatsbyPredict, 
                                 (gatsbyPredict.get_width(), 
                                  gatsbyPredict.get_height()))

gatsCutscene1 = pygame.image.load('gats death 1.png').convert_alpha()

gatsCutscene1 = pygame.transform.scale(gatsCutscene1, 
                                 (gatsCutscene1.get_width() * 6.4, 
                                  gatsCutscene1.get_height() * 6.4))

gatsCutscene2 = pygame.image.load('gats death 2.png').convert_alpha()

gatsCutscene2 = pygame.transform.scale(gatsCutscene2, 
                                 (gatsCutscene2.get_width() * 6.4, 
                                  gatsCutscene2.get_height() * 6.4))

gatsCutscene3 = pygame.image.load('gats death 3.png').convert_alpha()

gatsCutscene3 = pygame.transform.scale(gatsCutscene3, 
                                 (gatsCutscene3.get_width() * 6.4, 
                                  gatsCutscene3.get_height() * 6.4))

gatsCutscene4 = pygame.image.load('gats death 4.png').convert_alpha()

gatsCutscene4 = pygame.transform.scale(gatsCutscene4, 
                                 (gatsCutscene4.get_width()  * 6.4, 
                                  gatsCutscene4.get_height() * 6.4))


font = pygame.font.Font(None, size = 60)
running = True

x = 0
y = 300
x2 = 200
y2 = 300
x3 = 600
y3 = 300
x4 = 200
y4 = 300

xVel = 150

clock = pygame.time.Clock()

deltaTime = 0.1
movingUp = False
movingDown = False
ballDirx = -1
ballDiry = -1
predictDiry = -1
predictDirx = -1
yVelocityPlayer = 0
yVelocityBall = 0
yVelocityPredict = 0
playColl = False
collCount = 0
gatsDeathCutscene = False
gatsSuccessCutscene = False
cutsceneCounter = 0
while running:
    collCount -= 1
    if collCount < 0:
        collCount = 0
    if gatsDeathCutscene == False:
        screen.fill((255, 255, 255))
        screen.blit(background, (0, 0))
        screen.blit(daisyImg, (x, y))
        screen.blit(gatsbyBall, (x2, y2))
        screen.blit(successImg, (x3, y2))
        screen.blit(gatsbyPredict, (x4, y4))


    if gatsDeathCutscene:
        if cutsceneCounter < 21:
            screen.blit(gatsCutscene1, (0,0))
        elif cutsceneCounter < 61 and cutsceneCounter > 20:
            screen.blit(gatsCutscene2, (0,0))
        elif cutsceneCounter < 101 and cutsceneCounter > 60:
            screen.blit(gatsCutscene3, (0,0))
        elif cutsceneCounter < 141 and cutsceneCounter > 100:
            screen.blit(gatsCutscene4, (0,0))
        elif cutsceneCounter > 100:
            cutsceneCounter = 0
        cutsceneCounter += 1
        text = font.render('It was Inevitable', True, (255, 0, 0))
        screen.blit(text, (180, 300))
        print(cutsceneCounter)

 

    hitbox =  pygame.Rect(x + daisyImg.get_width(), y, 1, daisyImg.get_height())
    hitbox2 =  pygame.Rect(x2, y2, gatsbyBall.get_width(), gatsbyBall.get_height())
    hitbox3 =  pygame.Rect(x3, y2, 1, successImg.get_height())
    hitbox4 =  pygame.Rect(x4, y4, gatsbyPredict.get_width(), gatsbyPredict.get_height())

    wall1 =  pygame.Rect(0, -50, 640, 50)
    wall2 =  pygame.Rect(0, 640, 640, 50)
    wall3 =  pygame.Rect(-40, 0, 40, 640)
    wall4 =  pygame.Rect(640, 0, 40, 640)
    pygame.draw.rect(screen, (255, 0, 0), wall1)
    pygame.draw.rect(screen, (255, 0, 0), wall2)
    pygame.draw.rect(screen, (255, 0, 0), wall3)
    pygame.draw.rect(screen, (255, 0, 0), wall4)

    collision = hitbox.colliderect(hitbox2)
    collisionPredictx = wall3.colliderect(hitbox4)
    if  collisionPredictx == False:
        collisionPredictx = wall4.colliderect(hitbox4)

    if collision:
        playColl = True

    else:
        playColl = False

    if collision == False:
        collision = hitbox3.colliderect(hitbox2)
    if collision:
        AIColl = True

    else:
        AIColl = False
    
    collisiony = wall1.colliderect(hitbox2)
    collisionPredicty = wall1.colliderect(hitbox4)

    if collisiony == False:
        collisiony = wall2.colliderect(hitbox2)
    if collisionPredicty == False:
        collisionPredicty = wall2.colliderect(hitbox4)
    
    if movingDown:
        y += 225 * deltaTime
    if movingUp:
        y += -225 * deltaTime
    
    if collisiony:
        ballDiry *= -1
    if collisionPredicty:
        predictDiry *= -1

    

    if collision and playColl and collCount == 0:
        ballDirx *= -1
        yVelocityBall += yVelocityPlayer
    elif collision and collCount == 0:
        ballDirx *= -1
    if yVelocityBall >= 225:
        yVelocityBall -= 150 * deltaTime 
        
    if yVelocityBall <= -225: 
        yVelocityBall += -150 * deltaTime

    if collision and playColl or AIColl:
        predictDirx *= -1
        yVelocityPredict = yVelocityBall * 2
    if collisionPredictx:
        predictDirx = 0
        predictDiry = 0
        yVelocityPredict = 0 
    if playColl or AIColl:
        x4 = x2
        y4 = y2
        predictDirx = ballDirx
        predictDiry = ballDiry
        yVelocityPredict = yVelocityBall * 2
    
    y2 += (yVelocityBall * ballDiry)
    x2 += ((xVel) * ballDirx) * deltaTime 
    y4 += (yVelocityPredict * predictDiry)
    x4 += ((xVel*2) * predictDirx) * deltaTime 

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
    if playColl or AIColl:
        collCount = 50
        xVel += 10

    if hitbox2.colliderect(wall3):
        gatsDeathCutscene = True
    if hitbox2.colliderect(wall4):
        gatsSuccessCutscene = True
    pygame.display.flip()

    deltaTime = clock.tick(60) / 1000
    deltaTime = max(0.001, min(0.1, deltaTime))
pygame.quit()
