class infohiding(object):
    def __init__(self):
        self.visible='Look at me'
        self.__alsoVisible__='Look at me too'
        self.__invisible="Don't look at me"

    def printVisible(self):
        print(self.visible)

    def printInvisible(self):
            print(self.__invisible)

    def __printInvisible(self):
            print(self.__invisible)

    def __printInvisible__(self):
            print(self.__invisible)

class subClass(infohiding):
    def __init__(self):
          super().__init__()

#testing
test=infohiding()
try:
    print(test.__invisible)
except:
    print('AttributeError')
try:
    test.printVisible()
except:
    print('AttributeError')
try:
    test.printInvisible()
except:
    print('AttributeError')
try:
    test.__printInvisible()
except:
    print('AttributeError')
try:
    test.__printInvisible__()
except:
    print('AttributeError')

test2=subClass()
try:
    print(test1.__invisible)
except:
    print('AttributeError')
try:
    test2.printVisible()
except:
    print('AttributeError')
try:
    test2.printInvisible()
except:
    print('AttributeError')
try:
    test2.__printInvisible()
except:
    print('AttributeError')
try:
    test2.__printInvisible__()
except:
    print('AttributeError')
