class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

#给出根节点，实现层序，先序，中序，后序遍历，输出遍历顺序
#层序
def bfs(root: TreeNode):
    if root is None:
        return []
    l=[root]
    point=0
    while point<len(l):
        if not l[point].left is None:
            l.append(l[point].left)
        if not l[point].right is None:
            l.append(l[point].right)
        point+=1
    return l

#中序
def dfs1(root: TreeNode,l: list):
    if root==None:
        return
    dfs1(root.left,l)
    l.append(root.val)
    dfs1(root.right,l)

#先序
def dfs1(root: TreeNode,l: list):
    if root==None:
        return    
    l.append(root.val)
    dfs1(root.left,l)
    dfs1(root.right,l)

#后序
def dfs1(root: TreeNode,l: list):
    if root==None:
        return   
    dfs1(root.left,l)
    dfs1(root.right,l) 
    l.append(root.val)

#检验

    

