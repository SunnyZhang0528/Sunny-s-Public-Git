class Node(object): 
    def __init__(self, name): 
        self.name = str(name) 
    def getName(self): 
        return self.name 
    def __str__(self):
        return self.name 

class Edge(object): 
    def __init__(self, src, dest): 
        self.src = src 
        self.dest = dest 
    def getSource(self): 
        return self.src 
    def getDestination(self): 
        return self.dest 
    def __str__(self): 
        return self.src.getName() + '->' + self.dest.getName() 

class WeightedEdge(Edge): 
    def __init___(self, src, dest, weight=1.0): 
        Edge.__init__(self, src, dest) 
        self.weight = weight 
    def getWeight(self): 
        return self.weight 
    def __str__(self): 
        return self.src.getName() + '->' + self.dest.getName() + ' (' + str(self.weight) + ')' 

class Digraph(object): 
    def __init__(self): 
        self.nodes = [] 
        self.edges = {} 
    def addNode(self, node): 
        if node in self.nodes: 
            raise ValueError('Duplicate node') 
        else: 
            self.nodes.append(node) 
            self.edges[node] = [] 
    def addEdge(self, edge): 
        src = edge.getSource() 
        dest = edge.getDestination() 
        if not (src in self.nodes and dest in self.nodes): 
            raise ValueError('Node not in graph') 
        self.edges[src].append(dest) 
    def childrenOf(self, node): 
        return self.edges[node] 
    def hasNode(self, node): 
        return node in self.nodes 
    def __str__(self): 
        result = '' 
        for src in self.nodes: 
            for dest in self.edges[src]: 
                result = result + src.getName() + '->' + dest.getName() + '\n' 
        return result[:-1]