from cmu_graphics import * 
from cmu_graphics.shape_logic import loadImageFromStringReference
from _obstacles import Platform, Spike, Saw

def initApp(app):  
    app.stepsPerSecond = 60
    app.width = 1000
    app.height = 700
    app.steps = 0
    
    #start menu:
    #comment for change
    app.url1 = loadImageFromStringReference("src\Assets\MenuBackgroundImage (1).png")
    app.onMenu = True
    app.url2="Assets\musicBG.mp3"
    app.sound=Sound(app.url2)

    app.lvlBG=[loadImageFromStringReference("src\cmu_graphics\lvl1bg.png"),
               loadImageFromStringReference("src\Assets\lvl2bg.png"),
               loadImageFromStringReference("src\Assets\lvl3bg.jpg"),
               loadImageFromStringReference("src\Assets\lvl4bg.png"),
               loadImageFromStringReference("src\Assets\lvl5bg.png")]
    
    app.props=[loadImageFromStringReference("src\Assets\lvl1prop.png"),
               loadImageFromStringReference("src\Assets\lvl2prop.png"),
               loadImageFromStringReference("src\Assets\lvl3prop.png"),
               loadImageFromStringReference("src\Assets\lvl4prop.png"),
               loadImageFromStringReference("src\Assets\lvl5prop.png")]
    
    app.sfx={"jump": Sound("Assets\jumpSFX.mp3"), 
             "saw": Sound("Assets\sawSFX.mp3")}

    app.playButtonColor = 'lightGreen'
    app.playTextColor = 'black'
    app.customButtonColor = 'lightBlue'
    app.customTextColor = 'black'
    app.settingsButtonColor = 'lightBlue'
    app.settingsTextColor = 'black'

    #customization menu:
    app.onCustom = False

    #settings menu:
    app.onSettings = False
    app.musicLabel="Press Here to Toggle Music"
    app.musicColor="purple"
    app.sfxLabel = "Press Here to Toggle SFX"
    app.sfxColor = "purple"
    app.sfxCount = 0
    app.musicCount=0
    app.leftButtonCount=0
    app.hardModeCount = 1
    app.hardModeColor = "red"
    app.leftBindButtonLabel="Keybind for Left"
    app.leftButtonColor="purple"
    app.rightButtonCount=0
    app.rightBindButtonLabel="Keybind for Right"
    app.rightButtonColor="purple"
    app.spaceButtonCount=0
    app.spaceBindButtonLabel="Keybind for Space"
    app.spaceButtonColor="purple"

    #gameplay:
    app.gaming = False
    app.level = 0
    app.platforms = []
    app.spikes= []
    app.saws = []
    app.sawRotateAngle = 0
    app.jumping = False
    app.fails = 0
    app.openingScreen = False
    app.onTransition1 = False
    app.onTransition2 = False
    app.onTransition3 = False
    app.onTransition4 = False
    app.onTransition5 = False
    app.victory = False
    app.winScreen = False
    app.dy = 0
    
    #setting up the default character model:
    app.colors = ['red', 'orange', 'goldenrod', 'green', 'blue', 'purple']
    app.playerColor = 'red'
    app.playerColorIndex = 0
    app.face = 0
    app.playerLeft = 40
    app.playerTop = 620
    app.agentLeft=900
    app.agentTop=600
    app.agentDx=0
    app.agentDy=0
    app.playerSize = 35
    
    #controls:
    app.controls = ['a', 'd', 'space']

def reset(app):
    app.onMenu = True
    app.gaming = False
    app.onSettings = False
    app.onCustom = False
    app.openingScreen = False
    app.onTransition1 = False
    app.onTransition2 = False
    app.onTransition3 = False
    app.onTransition4 = False
    app.onTransition5 = False
    app.winScreen = False
    app.fails = 0
    app.level = 0
    app.platforms = []
    app.spikes = []
    app.saws = []

def initializeLevel1(app):
    app.agentLeft=590
    app.agentTop=510
    app.steps = 0
    app.fails=0
    app.platforms.append(Platform(0,680,1000,'brown'))
    app.platforms.append(Platform(800, 160, 80, 'tan'))

    app.platforms.append(Platform(100,600,650,'tan'))
    app.platforms.append(Platform(800,520,100,'tan'))
    app.platforms.append(Platform(155,440,165,'tan'))
    app.platforms.append(Platform(385,440,95,'tan'))
    app.platforms.append(Platform(570,440,60,'tan'))
    app.platforms.append(Platform(685,460,60,'tan'))
    app.platforms.append(Platform(40,360,80,'tan'))
    app.platforms.append(Platform(215,280,80,'tan'))
    app.platforms.append(Platform(385,240,80,'tan'))
    app.platforms.append(Platform(570,200,80,'tan'))
    app.spikes.append(Spike(425,602))
    app.spikes.append(Spike(850,522))
    app.spikes.append(Spike(600,442))
    app.spikes.append(Spike(450,442))
    app.spikes.append(Spike(415,442))
    app.spikes.append(Spike(290,442))
    app.spikes.append(Spike(255,442))
    app.spikes.append(Spike(220,442))
    app.spikes.append(Spike(185,442))

def initializeLevel2(app):
    app.agentLeft=820
    app.agentTop=330
    app.platforms = []
    app.spikes = []
    app.saws = []
    app.platforms.append(Platform(0,680,1000,'gray'))
    app.platforms.append(Platform(800, 160, 80, 'purple'))

    app.platforms.append(Platform(100, 600, 80, 'purple'))
    app.platforms.append(Platform(340, 560, 80, 'purple'))
    app.platforms.append(Platform(600, 560, 80, 'purple'))
    app.platforms.append(Platform(800, 540, 80, 'purple'))
    app.platforms.append(Platform(800, 460, 80, 'purple'))
    app.platforms.append(Platform(600, 420, 80, 'purple'))
    app.platforms.append(Platform(340, 400, 80, 'purple'))
    app.platforms.append(Platform(100, 360, 80, 'purple'))
    app.platforms.append(Platform(100, 295, 80, 'purple'))
    app.platforms.append(Platform(100, 230, 680, 'purple'))
    app.platforms.append(Platform(495,550,30,'red'))
    app.platforms.append(Platform(495,400,30,'red'))
    app.spikes.append(Spike(510, 552))
    app.spikes.append(Spike(510, 402))
    app.spikes.append(Spike(250, 232))
    app.spikes.append(Spike(310, 232))
    app.spikes.append(Spike(370, 232))
    app.spikes.append(Spike(430, 232))
    app.spikes.append(Spike(490, 232))
    app.spikes.append(Spike(550, 232))
    app.spikes.append(Spike(610, 232))
    app.spikes.append(Spike(670, 232))

def initializeLevel3(app):
    app.agentLeft=610
    app.agentTop=400

    app.platforms = []
    app.spikes = []
    app.saws = []
    app.platforms.append(Platform(0,680,1000,'yellow'))
    app.platforms.append(Platform(800, 160, 80, 'pink'))

    app.platforms.append(Platform(190,620,40,'pink'))
    app.platforms.append(Platform(330,540,140,'pink'))
    app.platforms.append(Platform(530,560,60,'pink'))
    app.platforms.append(Platform(600,500,60,'pink'))
    app.platforms.append(Platform(360,440,80,'pink'))
    app.platforms.append(Platform(100,360,60,'pink'))
    app.platforms.append(Platform(260,360,60,'pink'))
    app.platforms.append(Platform(20,280,60,'pink'))
    app.platforms.append(Platform(100,200,60,'pink'))
    app.platforms.append(Platform(335,200,450,'pink'))
    app.saws.append(Saw(140,645))
    app.saws.append(Saw(280,590))
    app.saws.append(Saw(500,460))
    app.saws.append(Saw(210,320))
    app.saws.append(Saw(210,200))
    app.saws.append(Saw(285,200))

def initializeLevel4(app):
    app.platforms = []
    app.spikes = []
    app.saws = []
    app.platforms.append(Platform(0,680,1000,'blue'))
    app.agentLeft=950
    app.agentTop=400

    app.platforms.append(Platform(100,600,100,"green"))
    app.platforms.append(Platform(280,530,100,"green"))
    app.platforms.append(Platform(100,450,100,"green"))
    app.platforms.append(Platform(100,340,100,"green"))
    app.platforms.append(Platform(250,280,400,"green"))
    app.platforms.append(Platform(250,170,400,"green"))
    app.platforms.append(Platform(740,370,100,"green"))
    app.platforms.append(Platform(890,290,100,"green"))
    app.platforms.append(Platform(800,230,80,"green"))
    app.spikes.append(Spike(340,282))
    app.spikes.append(Spike(400,282))
    app.spikes.append(Spike(460,282))
    app.spikes.append(Spike(520,282))
    app.spikes.append(Spike(580,282))
    app.spikes.append(Spike(930,292))
    app.spikes.append(Spike(850,232))
    app.saws.append(Saw(740 ,240))
    app.saws.append(Saw(285 ,415))
    app.spikes.append(Spike(180,452))
    app.platforms.append(Platform(0,395,100,"green"))


    app.platforms.append(Platform(800,160,80,"green"))

def initializeLevel5(app):
    app.agentLeft=950
    app.agentTop=270
    app.platforms = []
    app.spikes = []
    app.saws = []
    app.platforms.append(Platform(0,680,1000,'brown'))

    app.spikes.append(Spike(315,602))
    app.spikes.append(Spike(280,602))
    app.spikes.append(Spike(245,602))
    app.spikes.append(Spike(210,602))
    app.platforms.append(Platform(150,600,300,"purple"))

    app.platforms.append(Platform(450, 560, 80, 'purple'))
    app.platforms.append(Platform(700, 560, 80, 'purple'))
    app.platforms.append(Platform(900, 540, 80, 'purple'))
    app.platforms.append(Platform(900, 460, 80, 'purple'))
    app.platforms.append(Platform(700, 420, 80, 'purple'))
    app.platforms.append(Platform(450, 400, 80, 'purple'))
    app.platforms.append(Platform(595,550,30,'red'))
    app.platforms.append(Platform(595,400,30,'red'))
    app.spikes.append(Spike(610, 552))
    app.spikes.append(Spike(610, 402))

    app.spikes.append(Spike(390,382))
    app.spikes.append(Spike(330,382))
    app.spikes.append(Spike(270,382))
    app.spikes.append(Spike(210,382))
    app.platforms.append(Platform(30,380,400,"purple"))
    app.platforms.append(Platform(30,270,400,"purple"))
    app.platforms.append(Platform(0,325,35,"purple"))
    app.platforms.append(Platform(0,195,35,"purple"))
    app.saws.append(Saw(110,235))
    app.saws.append(Saw(180,235))
    app.spikes.append(Spike(230,272))
    app.spikes.append(Spike(250,272))
    app.platforms.append(Platform(430,200,250,'purple'))
    app.saws.append(Saw(500,200))
    app.saws.append(Saw(575,200))
    app.platforms.append(Platform(800,160,80,"purple"))