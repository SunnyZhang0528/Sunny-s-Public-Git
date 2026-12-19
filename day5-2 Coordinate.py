class Coordinate(object):
    def __init__(self,x,y):
        self.x=x
        self.y=y

    def distance(self,other : Coordinate):
        return ((self.x-other.x)**2+(self.y-other.y)**2)**0.5

    def __str__(self):
        return '<'+str(self.x)+','+str(self.y)+'>'

#testing
p1=Coordinate(0,0)
p2=Coordinate(3,4)
print(str(p1),str(p2),p1.distance(p2))