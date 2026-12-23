import random 
import matplotlib.pyplot as plt
import pylab

#创建二维坐标点表示
class Location(object):
    def __init__(self, x: float, y: float): 
        self.x = x 
        self.y = y 
    def move(self, deltaX, deltaY):
        return Location(self.x + deltaX, self.y + deltaY) 
    def getX(self): 
        return self.x 
    def getY(self): 
        return self.y 
    def distFrom(self, other):
        xDist = self.x - other.x 
        yDist = self.y - other.y 
        return (xDist**2 + yDist**2)**0.5 
    def __str__(self): 
        return '(' + str(self.x) + ', ' + str(self.y) + ')' 

#创建醉汉类型和二维无限空间，保存醉汉位置
class Drunk(object): 
    def __init__(self, name=None): 
        self.name = name 
    def __str__(self): 
        if self.name != None: 
            return self.name 
        return 'Anonymous'
    
class Field(object): 
    def __init__(self): 
        self.drunks = {} 
    def addDrunk(self, drunk: Drunk, loc: Location): 
        if drunk in self.drunks: 
            raise ValueError('Duplicate drunk') 
        else: 
            self.drunks[drunk] = loc 
    def moveDrunk(self, drunk): 
        if drunk not in self.drunks: 
            raise ValueError('Drunk not in field') 
        xDist, yDist = drunk.takeStep() 
        currentLocation = self.drunks[drunk]
        self.drunks[drunk] = currentLocation.move(xDist, yDist) 
    def getLoc(self, drunk): 
        if drunk not in self.drunks: 
            raise ValueError('Drunk not in field') 
        return self.drunks[drunk] 
 
#创建不同的醉汉子类
class UsualDrunk(Drunk):
    """普通醉汉：以等概率向东、南、西、北四个方向移动单位距离""" 
    def takeStep(self): 
        stepChoices = [(0.0, 1.0), (0.0, -1.0), (1.0, 0.0), (-1.0, 0.0)] 
        return random.choice(stepChoices)

class ColdDrunk(Drunk): 
    """有偏醉汉：向南移动速度更快""" 
    def takeStep(self): 
        stepChoices = [(0.0, 1.0), (0.0, -1.5), (1.0, 0.0), (-1.0, 0.0)] 
        return random.choice(stepChoices) 

class EWDrunk(Drunk): 
    """偏向醉汉：仅在东西方向移动""" 
    def takeStep(self): 
        stepChoices = [(1.0, 0.0), (-1.0, 0.0)] 
        return random.choice(stepChoices)

class anyDrunk(Drunk):
    """自定义醉汉，自行输入方向偏向"""
    def __init__(self,n,s,w,e):
        self.n=n
        self.s=s
        self.w=w
        self.e=e
    def takeStep(self): 
        stepChoices = [(0.0, self.n), (0.0, -self.s), (self.e, 0.0), (-self.w, 0.0)] 
        return random.choice(stepChoices)

#醉汉行走模拟
def walk(f, d, numSteps): 
    """模拟单次游走 numSteps 步""" 
    start = f.getLoc(d) 
    for s in range(numSteps): 
        f.moveDrunk(d) 
    return start.distFrom(f.getLoc(d)) 

def getTrace(numSteps,dClass): 
    """模拟游走 numSteps 步,获得轨迹""" 
    f = Field() 
    f.addDrunk(dClass, Location(0, 0))
    x=[]
    y=[]
    for s in range(numSteps): 
        f.moveDrunk(dClass) 
        x.append(f.getLoc(dClass).getX())
        y.append(f.getLoc(dClass).getY())
    return x,y 

def simWalks(numSteps, numTrials, dClass): 
    """模拟 numTrials 次游走，每次游走 numSteps 步（修复后的正确版本）""" 
    Homer = dClass() 
    origin = Location(0, 0) 
    distances = [] 
    for t in range(numTrials): 
        f = Field() 
        f.addDrunk(Homer, origin) 
        distances.append(round(walk(f, Homer, numSteps), 1)) 
    return distances 

def drunkTest(walkLengths, numTrials, dClass): 
    """对于 walkLengths 中的每个步数，运行 numTrials 次模拟并输出统计数据""" 
    for numSteps in walkLengths: 
        distances = simWalks(numSteps, numTrials, dClass) 
        print(dClass.__name__, 'random walk of', numSteps, 'steps') 
        print(' Mean =', round(sum(distances)/len(distances), 4)) 
        print(' Max =', max(distances), 'Min =', min(distances))

#可视化绘图
def showPath(figure,n,s,w,e,numSteps):
    plt.figure(figure)
    x,y=getTrace(numSteps,anyDrunk(n,s,w,e))
    plt.plot(x,y,'r-')
    plt.show()

def showDis(figure,n,s,w,e,numSteps):
    plt.figure(figure)
    x,y=getTrace(numSteps,anyDrunk(n,s,w,e))
    x=pylab.array(x)
    y=pylab.array(y)
    plt.plot((x**2+y**2)**0.5,'b-')
    plt.show()

#输出
showPath('f1',1,1,1,1,100)
showDis('f1',1,1,1,1,100)
showPath('f2',1.5,1,1,1,100)
showDis('f2',1.5,1,1,1,100)