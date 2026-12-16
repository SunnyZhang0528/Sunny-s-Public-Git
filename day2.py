#mission 2-2
#ex07_sol（二次方程求值 eval_quadratic）：编写函数接收系数 a, b, c 与 x，计算并返回二次多项式 $a \cdot x^2 + b \cdot x + c$ 的值。
def eval_quadratic(a,b,c,x):
    return a*x**2+b*x+c
#a,b,c,x=map(float,input().split())
#print(eval_quadratic(a,b,c,x))

#**ex08\_sol（字符判定 same\_chars）**：实现函数判断两个字符串是否由相同的字符集合构成。
def same_chars(str1,str2):
    for i in str1:
        if i not in str2:
            return False
    for i in str2:
            if i not in str1:
                return False
    return True
#str1,str2=input(),input()
#print(same_chars(str1,str2))

#**ex09\_sol（向量点积计算 dot\_product）**：传入两个等长数值列表，计算其对应位置元素的乘积之和。
def dot_product(l1,l2):
    if len(l1)!=len(l2):
        return "error"
    ans=0
    for i in range(len(l1)):
        ans+=l1[i]*l2[i]
    return ans
#l1,l2=list(map(float,input().split())),list(map(float,input().split()))
#print(dot_product(l1,l2))

#**ex10\_sol（高阶函数 all\_true）**：编写高阶函数 `all_true(n, Lf)`，接收整数 n 与函数列表 Lf，仅当 Lf 中所有函数作用于 n 均返回 True 时返回 True。
def all_true(n,Lf):
    for f in Lf:
        if f(n)==False:
            return False
        return True
def f1(x):
    if x**2>4:
        return True
    return False
def f2(x):
    if x<3:
        return True
    return False
Lf=[f1,f2]
n=float(input())
print(all_true(n,Lf))