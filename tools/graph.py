from collections.abc import Hashable, Collection, Iterator

from tools.logger import DebugLogger as logger

class Node(Hashable):
    def __init__(self, value: Hashable) -> None:
        self.value = value

    def __eq__(self, other: object) -> bool:
        return hash(self) == hash(other)

    def __hash__(self) -> int:
        return hash(repr(self))

    def __repr__(self) -> str:
        return f'Node({self})'

    def __str__(self) -> str:
        return str(self.value)

class Graph(Collection):
    def __init__(self, nodes: dict[Node, set[Node]] = {}) -> None:
        self._nodes: set[Node] = set()
        self._connections: dict[Node, set[Node]] = {}
        [self.add_node(node) for node in nodes.keys()]
        self._paths: dict[frozenset[Node], list[Node]] = {}
        for node in self._nodes:
            for connection in self[node]:
                self.connect(node, connection)

    def __contains__(self, node: object) -> bool:
        return type(node) == Node and node in self._nodes

    def __getitem__(self, node: Node) -> frozenset[Node]:
        return frozenset(self._connections[node])

    def __iter__(self) -> Iterator[Node]:
        return self._nodes.__iter__()

    def __len__(self) -> int:
        return len(self._nodes)

    def __str__(self) -> str:
        return str([str(node) for node in self._nodes])

    def __repr__(self) -> str:
        return f'Graph({self._connections})'

    def add_node(self, node: Node) -> None:
        self._nodes.add(node)
        if node not in self._connections:
            self._connections[node] = set()

    def get_nodes_with_value(self, value: Hashable) -> set[Node]:
        return set([node for node in self._nodes if node.value == value])

    def connect(self, node1: Node, node2: Node) -> None:
        self._connections[node1].add(node2)
        self._connections[node2].add(node1)

        # goddamn dynamic programming?
        self._add_path(node1, [node1], node2)

    def _add_path(self, node1: Node, path: list[Node], node2: Node) -> list[Node]:
        key = frozenset((node1, node2))
        if key not in self._paths:
            self._paths[key] = path + [node2]
        elif len(path) + 1 < len(self._paths[key]):
            self._paths[key] = path + [node2]
        else:
            return self._paths[key]

        if False:
            for neighbor in self[node1]:
                self._add_path(neighbor, [neighbor] + path, node2)
            for neighbor in self[node2]:
                self._add_path(neighbor, [neighbor] + list(reversed(path)), node1)
            
        return self._paths[key]

    def find_path(self, node1: Node, node2: Node) -> list[Node]:
        logger.trace(f'Graph.find_path({node1}, {node2})')
        assert(node1 in self and node2 in self)

        key = frozenset((node1, node2))

        if key in self._paths:
            return self._paths[key]

        if node1 == node2:
            return [node1]

        to_visit = [(node1, [])]
        visited = set()
        next_tier = []

        while to_visit:
            node, path = to_visit.pop()
            logger.trace(f'  {path} -> {node}')

            new_path = self._add_path(node1, path, node)
            if node == node2:
                logger.trace(f'    Found!')
                return new_path

            logger.trace('    Extending...')
            visited.add(node)
            next_tier.extend([(n, new_path) for n in self[node] if n not in visited])

            if not to_visit:
                logger.trace('    Replacing...')
                to_visit.extend(next_tier)
                next_tier = []

        logger.trace('  Not Found')
        return []


    def distance(self, node1: Node, node2: Node) -> int:
        return len(self.find_path(node1, node2))
