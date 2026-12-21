import datetime

class Person(object):
    def __init__(self, name):
        self.name = name
        try:
            lastSpace = name.rindex(' ')
            self.lastName = name[lastSpace+1:]
        except:
            self.lastName = name
        self.birthday = None

    def getName(self):
        return self.name

    def setBirthday(self, birthdate):
        self.birthday = birthdate

    def getAge(self):
        if self.birthday == None:
            raise ValueError
        return (datetime.date.today() - self.birthday).days

    def __lt__(self, other):
        if self.lastName == other.lastName:
            return self.name &lt; other.name
        return self.lastName &lt; other.lastName

    def __str__(self):
        return self.name

class MITPerson(Person):
    nextIdNum = 0 # 类变量：赋予每个 MITPerson 一个独特的标识符

    def __init__(self, name):
        super().__init__(name) # 正确初始化父类属性
        self.idNum = MITPerson.nextIdNum
        MITPerson.nextIdNum += 1

    def getIdNum(self):
        return self.idNum

    def __lt__(self, other):
        return self.idNum &lt; other.idNum



def Grades(object):
    def __init__(self):
        self.students=[]
        self.grades={}
        self.isSorted=True

    def addStudent(self,student):
        if student in self.students:
            raise ValueError('Duplicate student')
        self.students.append(student)
        self.grades[student]=[]
        self.isSorted()=False

    def addGrade(self,student,grade):
