from cmu_graphics import * 
from cmu_graphics.shape_logic import loadImageFromStringReference

def drawMenu(app):
    if app.musicCount%2==0:
        app.sound.play(loop=True)
    drawImage(app.url1,440,350,align="center",width=1120,height=700)
    drawRect(250, 275, 500, 100, fill=app.playButtonColor, border='black',borderWidth=5)
    drawLabel('PLAY', 500, 325, size=50, fill=app.playTextColor, bold=True)
    drawRect(250, 400, 500, 100, fill=app.customButtonColor, border='black',borderWidth=5)
    drawLabel('CUSTOMIZE', 500, 450, size=50, fill=app.customTextColor, bold=True)
    drawRect(250, 525, 500, 100, fill=app.settingsButtonColor, border='black',borderWidth=5)
    drawLabel('SETTINGS', 500, 575, size=50, fill=app.settingsTextColor, bold=True)
    drawLabel('Attendance', 500, 80, size=100, fill='purple',font='sacramento',bold=True)
    drawLabel('Quest', 500, 180, size=100, fill='purple',font='sacramento',bold=True)

def drawCustom(app):
    drawRect(0,0,1000,700,fill='lightBlue')
    drawLabel('Click the arrows to customize',500, 60, bold=True, fill='purple', size=40)
    drawLabel("your player's color and face!",500,100,bold=True,fill='purple',size=40)
    drawLabel('(Press escape to return to the main menu)', 500, 140,size=15)

    #face selection:
    drawRect(500, 300, 200, 200, fill=app.playerColor,border='black',borderWidth=5,align='center')
    drawFace(app)
    drawCircle(650,360,25,fill='lightGreen',border='black')
    drawPolygon(641,347.5,641,372.5,666,360,fill='green')
    drawCircle(350,360,25,fill='lightGreen',border='black')
    drawPolygon(359,347.5,359,372.5,334,360,fill='green')

    #color selection:
    drawLabel('COLOR', 500, 500, size=50,fill=app.playerColor,bold=True)
    drawCircle(650,500,25,fill='lightGreen',border='black')
    drawPolygon(641,487.5,641,512.5,666,500,fill='green')
    drawCircle(350,500,25,fill='lightGreen',border='black')
    drawPolygon(359,487.5,359,512.5,334,500,fill='green')

def drawSettings(app):
    if app.musicCount%2==1:
        app.sound.pause()
    else:
        app.sound.play(loop=True)
        drawRect(0,0,1000,700,fill='lightBlue')
        drawLabel("Music",300,100,size=75, fill='purple',font='sacramento',bold=True,align="center")       
        drawLabel("SFX",700,100,size=75, fill='purple',font='sacramento',bold=True,align="center")
        drawRect(300,200,200,100,fill=app.musicColor,align="center")
        drawLabel(app.musicLabel,300,200,align="center",size=15,fill="white")
        drawRect(700,200,200,100,fill=app.sfxColor,align='center')
        drawLabel(app.sfxLabel,700,200,align='center',size=15,fill='white')
        drawLabel("Controls",500,350,size=75, fill='purple',font='sacramento',bold=True,align="center")
        drawRect(200,450,150,100,fill=app.leftButtonColor,align="center")
        drawLabel(f'{app.controls[0]}',200,450,align="center",font="sacramento",fill="white",size=30)
        drawLabel(app.leftBindButtonLabel,200,414,align="center",font="sacramento",size=12,fill="white",bold=True)
        drawRect(500,450,150,100,fill=app.rightButtonColor,align="center")
        drawLabel(f'{app.controls[1]}',500,450,align="center",font="sacramento",fill="white",size=30)
        drawLabel(app.rightBindButtonLabel,500,414,align="center",font="sacramento",size=12,fill="white",bold=True)
        drawRect(800,450,150,100,fill=app.spaceButtonColor,align="center")
        drawLabel(f'{app.controls[2]}',800,450,align="center",font="sacramento",fill="white",size=30)
        drawLabel(app.spaceBindButtonLabel,800,414,align="center",font="sacramento",size=12,fill="white",bold=True)
        drawLabel("Hard Mode",500,600,size=75,fill=app.hardModeColor,font='sacramento',bold=True,align='center')
        drawLabel("(Press escape to return to the main menu)",500,30,size=14)
        drawLabel("(Purple = on, Red = off)",500,670,size=18)

def drawOpening(app):
    drawLabel("This game is a metaphor for the struggles", 500, 260, size=40)
    drawLabel("involved in making it to 112 lecture on time.", 500, 320, size=40)
    drawLabel("Each level represents a scenario common in", 500, 380, size=40)
    drawLabel("a world that doesn't want you to attend.", 500, 440, size=40)
    drawLabel("Left click to proceed.", 500, 630, size=30, fill='darkGreen')

def drawT1(app):
    drawLabel("Level 1: The Dorm Yap Trap", 500, 90, size=40, fill='red')
    drawLabel("It's 1 AM on a Monday night (Tuesday morning?).", 500, 160, size=40)
    drawLabel("You have a big midterm coming up tomorrow", 500, 220, size=40)
    drawLabel("and your grade is on the edge right now. You need", 500, 280, size=40)
    drawLabel("a good night's rest, but as you are walking to your", 500, 340, size=40)
    drawLabel("room, your friend stops you for a yap session...", 500, 400, size=40)
    drawLabel("You must leave to avoid sleep deprivation.", 500, 460, size=40)
    drawLabel("Reach the door and left click to advance!", 500, 520, size=40)
    drawLabel("Left click to proceed to level 1.", 500, 630, size=30, fill='darkGreen')
        
def drawT2(app):
    drawLabel("Level 2: Fire Alarm Fiasco", 500, 130, size=40, fill='red')
    drawLabel("It's now 2 AM. You are laying comfily in your", 500, 200, size=40)
    drawLabel("bed on the verge of falling asleep when suddenly", 500, 260, size=40)
    drawLabel("the fire alarm starts blaring. Groggily, you put on", 500, 320, size=40)
    drawLabel("some clothes and head toward the exit. You should've", 500, 380, size=40)
    drawLabel("guessed the fire alarm would go off tonight of all nights.", 500, 440, size=40)
    drawLabel("Reach the fireman's hat and left click to advance!", 500, 500, size=40)
    drawLabel("Left click to proceed to level 2.", 500, 630, size=30, fill='darkGreen')
    
def drawT3(app):
    drawLabel("Level 3: The Dream State", 500, 170, size=40, fill='red')
    drawLabel("It's 8:45 AM. You are fast asleep. Unfortunately, you", 500, 230, size=40)
    drawLabel("are in such a deep slumber that you don't hear your", 500, 290, size=40)
    drawLabel("alarm blaring across the room. You need to wake up so", 500, 350, size=40)
    drawLabel("you have time to get ready for the big test tomorrow.", 500, 410, size=40)
    drawLabel("Reach the alarm clock and left click to advance!", 500, 470, size=40)
    drawLabel("Left click to proceed to level 3.", 500, 630, size=30, fill='darkGreen')
    
def drawT4(app):
    drawLabel("Level 4: Last Minute La Prima Run", 500, 130, size=40, fill='red')
    drawLabel("It's 9:10 AM. Due to last night's fire alarm, you", 500, 200, size=40)
    drawLabel("feel awfully tired this morning and decide that", 500, 260, size=40)
    drawLabel("little caffeine is the only option. You order", 500, 320, size=40)
    drawLabel("your usual: a medium latte. Now it's a race against", 500, 380, size=40)
    drawLabel("time to get your coffee before the midterm.", 500, 440, size=40)
    drawLabel("Reach the medium latte and left click to advance!", 500, 500, size=40)
    drawLabel("Left click to proceed to level 4.", 500, 630, size=30, fill='darkGreen')
    
def drawT5(app):
    drawLabel("Level 5: The Last Push to Lecture", 500, 130, size=40, fill='red')
    drawLabel("It's now 9:20 AM. You feel energized and ready to", 500, 200, size=40)
    drawLabel("rock this midterm. You reach for your bag and realize", 500, 260, size=40)
    drawLabel("something dreadful: you forgot to print your check-in", 500, 320, size=40)
    drawLabel("sheet. You have 10 minutes to print it and get back to", 500, 380, size=40)
    drawLabel("the lecture hall before your midterm begins at 9:30.", 500, 440, size=40)
    drawLabel("Reach the check-in sheet and left click to advance!", 500, 500, size=40)
    drawLabel("Left click to proceed to level 5.", 500, 630, size=30, fill='darkGreen')

def drawWin(app):
    drawLabel('Congrats! You made it to your exam!', 500, 240, fill='green', size=50)
    seconds = app.steps//60
    totalMinutes = str(seconds//60)
    totalSeconds = str(seconds % 60)
    if len(totalSeconds) == 1:
        totalSeconds = '0' + totalSeconds
    drawLabel(f'Time: {totalMinutes}:{totalSeconds}', 500, 320,size=40)
    drawLabel(f'Fails: {app.fails}', 500, 400, fill='red',size=40)
    drawLabel("Press escape to return to the main menu.", 500, 630, size=30, fill='darkGreen')

def drawFace(app):
    if app.onCustom:
        if app.face == 0:
            drawArc(500,335,120,50,180,180)
        elif app.face == 1:
            drawArc(500,360,120,50,0,180)
        elif app.face == 2:
            drawLine(450,347.5,550,347.5,lineWidth=5)
        elif app.face == 3:
            drawArc(500,347.5,100,37.5,0,360)
        drawOval(460,270,50,60,fill='white',border='black',borderWidth=4)
        drawOval(540,270,50,60,fill='white',border='black',borderWidth=4)
        drawOval(465,270,25,30)
        drawOval(535,270,25,30)
    if app.gaming:
        if app.face == 0:
            drawArc(app.playerLeft + 17.5,app.playerTop + 22.5,24,10,180,180)
        elif app.face == 1:
            drawArc(app.playerLeft + 17.5,app.playerTop + 27.5,24,10,0,180)
        elif app.face == 2:
            drawLine(app.playerLeft + 7.5,app.playerTop + 25,app.playerLeft+27.5,app.playerTop + 25,lineWidth=2)
        elif app.face == 3:
            drawArc(app.playerLeft + 17.5,app.playerTop + 25,20,7,0,360)
        drawOval(app.playerLeft + 10.75,app.playerTop + 12.75,10,12,fill='white',border='black',borderWidth=1)
        drawOval(app.playerLeft + 24.25,app.playerTop + 12.75,10,12,fill='white',border='black',borderWidth=1)
        drawOval(app.playerLeft + 11.25,app.playerTop + 12.75,5,6)
        drawOval(app.playerLeft + 23.75,app.playerTop + 12.75,5,6)