# matplotlib 验证脚本
# 在 VS Code 中右键「运行 Python 文件」即可看到图形窗口

import matplotlib.pyplot as plt
plt.grid(True)

plt.figure(1)
plt.plot([1, 3, 5], [2, 4, 7])
plt.scatter([1,3,5],[2,4,6])
plt.title("matplotlib 测试")
plt.xlabel("x")
plt.ylabel("y")
plt.show()  # 显示图形窗口；缺少这一行时脚本运行不会弹窗

plt.figure(2)
plt.plot([3,1,3])
plt.title("matplotlib 测试2")
plt.xlabel("x")
plt.ylabel("y")
plt.show()