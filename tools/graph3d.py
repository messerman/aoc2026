from dataclasses import dataclass, field

from .node3d import Node3D

@dataclass(frozen=True, order=True)
class Connection:
    weight: float = field(init=False)
    node1: Node3D
    node2: Node3D

    def __post_init__(self):
        object.__setattr__(self, 'weight', self.node1.distance_to(self.node2))

    def __contains__(self, node: Node3D) -> bool:
        return self.node1 == node or self.node2 == node

# def _test_Connection() -> None:
#     n0 = Node3D.ORIGIN
#     n1 = Node3D(1, 1, 1)
#     n2 = Node3D(2, 2, 2)
#     n3 = Node3D(3, 4, 5)
# 
#     c1 = Connection(n0, n1)
#     print(f'c1: {c1}')
# 
#     c2 = Connection(n0, n1)
#     print(f'c2: {c2}')
#     print(f'c1 == c2: {c1 == c2}')
# 
#     c3 = Connection(n2, n3)
#     print(c3)
#     print(f'c1 == c3: {c1 == c3}')
# 
# _test_Connection()

class Graph3D:
    def __init__(self, nodes: list[Node3D] = list(), connections: list[Connection] = list()):
        self.nodes: list[Node3D] = list()
        self.networks: list[set[Node3D]] = list()
        for node in nodes:
            self.add_node(node)
        self.connections: list[Connection] = []
        for connection in connections:
            self.connect(connection.node1, connection.node2)

    def add_node(self, node: Node3D):
        self.nodes.append(node)
        self.networks.append(set([node]))

    def connect(self, node1: Node3D, node2: Node3D):
        assert node1 in self.nodes and node2 in self.nodes
        connection = Connection(node1,node2)

        if connection in self.connections:
            return

        self.connections.append(connection)
        my_network: set[Node3D] = set()
        networks_to_remove: list[set[Node3D]] = []
        for network in self.networks:
            if node1 in network or node2 in network:
                my_network = my_network.union(network)
                networks_to_remove.append(network)

        if not my_network:
            my_network = set([node1,node2])
        for network in networks_to_remove:
            self.networks.remove(network)
        self.networks.append(my_network)

    def __contains__(self, item: Node3D) -> bool:
        return item in self.nodes
