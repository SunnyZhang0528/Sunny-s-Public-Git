def result(r , initial_deposit):
    return initial_deposit * (1 + r/12)**36

ans,step=0,0
initial_deposit=float(input())

def judge(x):
    if abs(result(x,initial_deposit)-200000)<100:
        return True
    return False

def find_ans(left,right,step):
    half=(left+right)/2
    if judge(half):
        return half,step+1
    if result(half,initial_deposit)>200000:
        return find_ans(left,half,step+1)
    else:
        return find_ans(half,right,step+1)

if initial_deposit>=200000-100:
    r=0.0
elif result(1.0,initial_deposit)<=200000-100:
    r=None
else:
    r,step=find_ans(0.0,1.0,0)
print(r,step)