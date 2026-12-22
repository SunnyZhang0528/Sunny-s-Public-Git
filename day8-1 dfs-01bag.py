#类定义
class Item(object): 
    def __init__(self, n, v, w): 
        self.name = n 
        self.value = float(v) 
        self.weight = float(w) 
    def getName(self): 
        return self.name 
    def getValue(self): 
        return self.value 
    def getWeight(self): 
        return self.weight 
    def __str__(self): 
        result = '<' + self.name + ', ' + str(self.value) + ', ' + str(self.weight) + '>' 
        return result

def value(item): 
    return item.getValue() 
def weight(item): 
    return item.getWeight() 
def density(item): 
    return item.getValue() / item.getWeight()

#基础dfs搜索
def dfs(choosedItems: list,leftItems: list,totValue,leftWeight):
    leftItems = [item for item in leftItems if weight(item) <= leftWeight]
    if len(leftItems)==0:
        return totValue
    choosedItems1=choosedItems[:]
    choosedItems1.append(leftItems[0])
    leftItems1=leftItems[:]
    leftItems1.pop(0)
    ans1=dfs(choosedItems1,leftItems1,totValue+value(leftItems[0]),leftWeight-weight(leftItems[0]))
    ans2=dfs(choosedItems,leftItems1,totValue,leftWeight)
    return max(ans1,ans2)

#带记忆的dfs搜索
def dfspro(leftItems: list,leftWeight,memo: dict):
    leftItems = [item for item in leftItems if weight(item) <= leftWeight]
    if len(leftItems)==0:
        result=0
    elif (len(leftItems),leftWeight) in memo:
        return memo[(leftItems,leftWeight)]
    else:
        leftItems1=leftItems[:]
        leftItems1.pop(0)
        ans1=value(leftItems[0])+dfspro(leftItems1,leftWeight-weight(leftItems[0]),memo)
        ans2=dfspro(leftItems1,leftWeight,memo)
        result=max(ans1,ans2)
    memo[(len(leftItems),leftWeight)]=result
    return result

Items=[Item('a',175,10),Item('b',90,9),Item('c',20,4),Item('d',50,2),Item('e',10,1),Item('f',200,20)]
maxWeight=20
print(dfspro(Items,maxWeight,{}))