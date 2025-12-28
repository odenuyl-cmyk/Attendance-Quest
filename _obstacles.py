class Platform:
    def __init__(self, left, top, width, color):
        self.left = left
        self.top = top
        self.width = width
        self.color = color
    def playerOn(self, app):
        return 0 < app.playerTop + 35 - self.top < 7 and self.left - 30 < app.playerLeft < self.left + self.width - 5
    def playerHitsLeft(self, app):
        return (-5 <= self.left - app.playerLeft - 35 <= 0) and (self.top - 35 < app.playerTop < self.top + 20)
    def playerHitsRight(self, app):
        return (-5 <= app.playerLeft - (self.left + self.width) <= 0) and (self.top - 35 < app.playerTop < self.top + 20)
    def playerBonks(self, app):
        return self.left - 35 < app.playerLeft < self.left + self.width and -5 <= app.playerTop - self.top - 20 <= 0

class Spike:
    def __init__(self, cx, cy):
        self.cx=cx
        self.cy=cy
        self.polygonPts=[self.cx-10,self.cy,self.cx,self.cy-50,self.cx+10,self.cy]
    def playerHit(self, app):
        return (self.cx - 40 <= app.playerLeft <= self.cx + 5) and (self.cy - 40 <= app.playerTop + 35 <= self.cy)

def distance(x1, y1, x2, y2):
    return ((x1 - x2)**2 + (y1 - y2)**2)**0.5

class Saw:
    def __init__(self, cx, cy):
        self.cx = cx
        self.cy = cy
    def playerHit(self, app):
        return distance(app.playerLeft + 17.5, app.playerTop + 17.5, self.cx, self.cy) <= 52.5