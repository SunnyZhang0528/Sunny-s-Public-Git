class Workout(object):
    cal_per_hr=200
    def __init__(self,start,end,calories=None):
        self.start=start
        self.end=end
        self.calories=calories
        self.icon='**'
        self.kind='Workout'

    def set_start(self,x):
        self.start=x

    def set_end(self,x):
        self.ebd=x

    def set_calories(self,x):
        self.calories=x

    def get_start(self):
        return(self.start)

    def get_end(self):
            return(self.end)

    def get_calories(self):
        if self.calories==None:
            return Workout.cal_per_hr*(self.end-self.start)
        return(self.calories)

class RunWorkout(Workout):
    def __init__(self,start,end,elev=0,calories=None):
        super().__init__(start,end,calories)
        self.icon='##'
        self.kind='RunWorkout'
        self.elev=elev

    def set_elev(self,x):
            self.elev=x
    
    def get_elev(self):
        return(self.elev)

#testing
w1=Workout(0,10)
w2=Workout(10,20)
w2.set_calories(300)
rw1=RunWorkout(20,30)
print(w1.get_calories(),w2.get_calories(),rw1.get_calories())

Workout.cal_per_hr=250
print(w1.get_calories(),w2.get_calories(),rw1.get_calories())
