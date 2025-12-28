from cmu_graphics import * 
from cmu_graphics.shape_logic import loadImageFromStringReference
import _init
import _draw
from _obstacles import Platform, Spike, Saw
import random

def onAppStart(app):
    _init.initApp(app)

def redrawAll(app):
    #menu drawings
    if app.onMenu:
        _draw.drawMenu(app)

    #customization drawings:
    elif app.onCustom:
        _draw.drawCustom(app)

    elif app.onSettings:
        _draw.drawSettings(app)

    elif app.openingScreen:
        _draw.drawOpening(app)

    elif app.onTransition1:
        _draw.drawT1(app)
        
    elif app.onTransition2:
        _draw.drawT2(app)
    
    elif app.onTransition3:
        _draw.drawT3(app)
    
    elif app.onTransition4:
        _draw.drawT4(app)
    
    elif app.onTransition5:
        _draw.drawT5(app)
    
    elif app.winScreen:
        _draw.drawWin(app)

    if app.sfxCount % 2 == 0:
        if app.level in {3,4,5}:
                app.sfx["saw"].play(loop=True)
        elif app.onTransition4 or app.onTransition5 or app.winScreen:
                app.sfx["saw"].play()
                app.sfx["saw"].pause()

    if app.level != 0 and app.gaming:
        drawImage(app.lvlBG[app.level-1],500,350,align="center",opacity=60)
        drawImage(app.props[app.level-1],840,120,width=74,height=80, align="center")
        for spike in app.spikes:
            color = gradient("gray","silver")
            drawPolygon(*spike.polygonPts,fill=color,border='black',borderWidth=1.5)
        for platform in app.platforms:
            drawRect(platform.left, platform.top, platform.width, 20, fill=platform.color, border='black')
        for saw in app.saws:
            drawStar(saw.cx,saw.cy,35,35,roundness=85,fill='silver',border='black',borderWidth=1.5,rotateAngle=app.sawRotateAngle)
            drawCircle(saw.cx,saw.cy,4,border='black',borderWidth=1,fill='gray')
        
        #drawing the player's character:
        drawRect(app.playerLeft, app.playerTop, app.playerSize, app.playerSize, 
                fill=app.playerColor, border='black',borderWidth=2)
        _draw.drawFace(app)
        if app.hardModeCount % 2 == 0:
            drawRect(app.agentLeft,app.agentTop,35,35,fill="red",border="yellow")

def agentMovement(app):
    app.agentDx=app.playerLeft-app.agentLeft
    app.agentDy=app.playerTop-app.agentTop
    agentToPlayer=distance(app.playerLeft,app.playerTop,app.agentLeft,app.agentTop)
    if agentToPlayer <= 1:
        app.playerLeft = 50
        app.playerTop = 620
        if distance(app.agentLeft, app.agentTop, 50, 620) <= 150:
            if app.level == 1:
                app.agentLeft=590
                app.agentTop=510
            elif app.level == 2:
                app.agentLeft = 820
                app.agentTop = 330
            elif app.level == 3:
                app.agentLeft=610
                app.agentTop=400
            elif app.level == 4:
                app.agentLeft=950
                app.agentTop=400
            elif app.level == 5:
                app.agentLeft=950
                app.agentTop=270
        app.fails+=1
        return 
    speed=2
    moveIntX=(app.agentDx/agentToPlayer)*speed
    moveIntY=(app.agentDy/agentToPlayer)*speed
    if not collisionCheck(moveIntX,0,app):
        app.agentLeft+=moveIntX
    if not collisionCheck(0,moveIntY,app):
        app.agentTop+=moveIntY

def collisionCheck(dx,dy,app):
    checkLeft=app.agentLeft+dx
    checkTop=app.agentTop+dy
    checkRight=checkLeft+35
    checkBottom=checkTop+35
    for platform in app.platforms:
        if (checkRight+1.5>platform.left and checkLeft<platform.left+platform.width+1.5 and checkBottom-1>platform.top and checkTop<platform.top+20):
            return True
    return False
   
def onKeyHold(app, keys):
    #controls are in order A, D or <left>, <right>
    if app.controls[0] in keys:
        app.playerLeft -= 3.5
    if app.controls[1] in keys:
        app.playerLeft += 3.5

def onKeyPress(app, key):
    #go back to menu with "escape"
    if key == 'escape' and app.level == 0:
        _init.reset(app)
    
    if app.gaming:
        if key == app.controls[2] and not app.jumping:
            takeJump(app)
    elif app.onSettings:      
        if app.leftButtonCount==1:
            app.controls[0]=key if key not in app.controls else app.controls[0]
        elif app.rightButtonCount==1:
            app.controls[1]=key if key not in app.controls else app.controls[1]
        elif app.spaceButtonCount==1:
            app.controls[2]=key if key not in app.controls else app.controls[2]
    
        
def takeJump(app):
    app.jumping = True
    app.dy = 6
    if app.sfxCount % 2 ==0:
        app.sfx["jump"].play()

def onStep(app):
    app.dy -= .2
    app.playerTop -= app.dy
    app.sawRotateAngle += 2.5
    if app.playerTop >= 665:
        app.jumping = False
        app.playerTop = 665
    if app.playerLeft < 0:
        app.playerLeft = 0
    if app.playerLeft > 965:
        app.playerLeft = 965
    if app.dy < -5:
        app.dy = -5
    platformCheck = 0
    for platform in app.platforms:
        if platform.playerOn(app):
            app.playerTop = platform.top - 35
            app.jumping = False
            app.dy = 0
            platformCheck += 1
        if platform.playerHitsLeft(app):
            app.playerLeft = platform.left - 35
        if platform.playerHitsRight(app):
            app.playerLeft = platform.left + platform.width
        if platform.playerBonks(app):
            app.playerTop = platform.top + 20
            app.dy = 0
    if platformCheck != 0:
        app.jumping = False
    else:
        app.jumping = True
    if app.gaming:
        app.steps += 1
    for spike in app.spikes:
        if spike.playerHit(app):
            app.playerLeft = 40
            app.playerTop = 620
            app.fails += 1
    for saw in app.saws:
        if saw.playerHit(app):
            app.playerLeft = 40
            app.playerTop = 620
            app.fails += 1
    if app.hardModeCount % 2 == 0:
        agentMovement(app)

def onMouseMove(app, mouseX, mouseY):
    if app.onMenu:
        if (250 <= mouseX <= 750) and (275 <= mouseY <= 375):
            app.playButtonColor = 'goldenrod'
            app.playTextColor = 'white'
        else:
            app.playButtonColor = 'lightGreen'
            app.playTextColor = 'black'
            
        if (250 <= mouseX <= 750) and (400 <= mouseY <= 500):
            app.customButtonColor = 'goldenrod'
            app.customTextColor = 'white'
        else:
            app.customButtonColor = 'lightBlue'
            app.customTextColor = 'black'
        
        if (250 <= mouseX <= 750) and (525 <= mouseY <= 625):
            app.settingsButtonColor = 'goldenrod'
            app.settingsTextColor = 'white'
        else:
            app.settingsButtonColor = 'lightBlue'
            app.settingsTextColor = 'black'
   
    
def onMousePress(app, mouseX, mouseY):
    app.playerLeft = mouseX
    app.playerTop = mouseY

    if app.openingScreen:
        app.openingScreen = False
        app.onTransition1 = True

    elif app.onTransition1:
        app.gaming = True
        app.onTransition1 = False
        app.level = 1
        app.playerLeft = 50
        app.playerTop = 620
        _init.initializeLevel1(app)
    
    elif app.level == 1:
        if 765 < app.playerLeft < 880 and 100 < app.playerTop + 35 < 170:
            app.gaming = False
            app.onTransition2 = True
            app.playerTop = -100000000000
            app.level = 0
    
    elif app.onTransition2:
        app.gaming = True
        app.onTransition2 = False
        app.level = 2
        app.playerLeft = 50
        app.playerTop = 620
        _init.initializeLevel2(app)
    
    elif app.level == 2:
        if 765 < app.playerLeft < 880 and 100 < app.playerTop + 35 < 170:
            app.gaming = False
            app.onTransition3 = True
            app.playerTop = -100000000000
            app.level = 0

    elif app.onTransition3:
        app.gaming = True
        app.onTransition3 = False
        app.level = 3
        app.playerLeft = 50
        app.playerTop = 620
        _init.initializeLevel3(app)
    
    elif app.level == 3:
        if 765 < app.playerLeft < 880 and 100 < app.playerTop + 35 < 170:
            app.gaming = False
            app.onTransition4 = True
            app.playerTop = -100000000000
            app.level = 0
    
    elif app.onTransition4:
        app.gaming = True
        app.onTransition4 = False
        app.level = 4
        app.playerLeft = 50
        app.playerTop = 620
        _init.initializeLevel4(app)
    
    elif app.level == 4:
        if 765 < app.playerLeft < 880 and 100 < app.playerTop + 35 < 170:
            app.gaming = False
            app.onTransition5 = True
            app.playerTop = -100000000000
            app.level = 0
    
    elif app.onTransition5:
        app.gaming = True
        app.onTransition5 = False
        app.level = 5
        app.playerLeft = 50
        app.playerTop = 620
        _init.initializeLevel5(app)
    
    elif app.level == 5:
        if 765 < app.playerLeft < 880 and 100 < app.playerTop + 35 < 170:
            app.winScreen = True
            app.level = 0
            app.gaming = False
            app.playerTop = -100000000000
    
    elif app.onCustom:
        #distance to face right circle
        if distance(mouseX, mouseY, 650, 360) <= 25:
            app.face += 1
            app.face %= 4
        #distance to face left circle
        elif distance(mouseX, mouseY, 350, 360) <= 25:
            app.face -= 1
            app.face %= 4
        elif distance(mouseX, mouseY, 650, 500) <= 25:
            app.playerColorIndex += 1
            app.playerColorIndex %= 6
            app.playerColor = app.colors[app.playerColorIndex]
        elif distance(mouseX, mouseY, 350, 500) <= 25:
            app.playerColorIndex -= 1
            app.playerColorIndex %= 6
            app.playerColor = app.colors[app.playerColorIndex]
    if app.onSettings:
        if 200<=mouseX<=400 and 150<=mouseY<=250:
            app.musicCount+=1
            if app.musicCount%2==1:
                app.musicColor="red"
            else:
                app.musicColor="purple"
        if 600<=mouseX<=800 and 150<=mouseY<=250:
            app.sfxCount+=1
            if app.sfxCount%2==1:
                app.sfxColor="red"
            else:
                app.sfxColor="purple"
        if 125<=mouseX<=275 and 400<=mouseY<=500 and app.rightButtonCount==0 and app.spaceButtonCount==0:
            app.leftButtonCount+=1
            app.leftButtonCount%=2
            app.leftBindButtonLabel="Keybind for Left" if app.leftButtonCount==0 else "Choose a left keybind"
            app.leftButtonColor="red" if app.leftButtonCount==1 else "purple"
        elif 425<=mouseX<=575 and 400<=mouseY<=500 and app.leftButtonCount==0 and app.spaceButtonCount==0:
            app.rightButtonCount+=1
            app.rightButtonCount%=2
            app.rightBindButtonLabel="Keybind for Right" if app.rightButtonCount==0 else "Choose a right keybind"
            app.rightButtonColor="red" if app.rightButtonCount==1 else "purple"
        elif 725<=mouseX<=875 and 400<=mouseY<=500 and app.leftButtonCount==0 and app.rightButtonCount==0:
            app.spaceButtonCount+=1
            app.spaceButtonCount%=2
            app.spaceBindButtonLabel="Keybind for Space" if app.spaceButtonCount==0 else "Choose a space keybind"
            app.spaceButtonColor="red" if app.spaceButtonCount==1 else "purple"
        elif 300<=mouseX<=700 and 560<=mouseY<=640:
            app.hardModeCount += 1
            app.hardModeColor = 'purple' if app.hardModeColor == 'red' else 'red'
    if app.onMenu:
        if (250 <= mouseX <= 750) and (275 <= mouseY <= 375):
            app.onMenu = False
            app.openingScreen = True
        if (250 <= mouseX <= 750) and (400 <= mouseY <= 500):
            app.onMenu = False
            app.onCustom = True
        if (250 <= mouseX <= 750) and (525 <= mouseY <= 625):
            app.onMenu = False
            app.onSettings = True
  
runApp()