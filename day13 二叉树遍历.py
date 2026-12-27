class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

#给出根节点，实现广度，先序，中序，后序遍历，输出遍历顺序
def bfs(root: TreeNode,l: list):
    if root

#中序
def dfs1(root: TreeNode,l: list):
    if root==None:
        return
    dfs1(root.left,l)
    l.append(root.val)
    dfs1(root.right,l)

#检验

    

