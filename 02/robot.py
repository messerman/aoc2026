class Robot:
    def __init__(self, start='r', pattern='roygbv'):
        self.current = start
        self.pattern = list(pattern)

    def distance_to(self, c):
        p2 = self.pattern * 2
        return p2[self.pattern.index(self.current)+1:].index(c)+1

    def follow(self, program):
        distance = 0
        for p in program:
            distance += self.distance_to(p)
            self.current = p
        return distance
