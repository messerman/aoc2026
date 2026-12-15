from collections.abc import Hashable, Iterable, Iterator
from heapq import heappush, heappop
from typing import Protocol, Self

class HeapItemType(Hashable, Protocol):
    def __lt__(self, other: Self, /) -> bool: ...

class Heap[T: HeapItemType](Iterable):
    def __init__(self) -> None:
        self.heap: list[T] = list()

    def __contains__(self, item: object) -> bool:
        return item in self.heap

    def __iter__(self) -> Iterator[T]:
        return iter(self.heap)

    def __len__(self) -> int:
        return len(self.heap)

    def push(self, item: T) -> None:
        heappush(self.heap, item)

    def pop(self) -> T:
        return heappop(self.heap)

