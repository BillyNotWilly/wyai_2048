class Board:
    def __init__(self, boarddict, previousboardstate=None):
        self.boarddict = boarddict
        self.previousboardstate = previousboardstate
    # def validMoves(self):
    #     moves = []
    #     for i in range(4):
    #         for j in range(4):

    def moveRight(self):
        result = self.boarddict.copy()
        for i in range(4):
            furthest = 4*(i+1)
            furthestValue = self.boarddict[furthest]
            for j in range(furthest-1, furthest-4, -1):
                pointerValue = self.boarddict[j]
                if pointerValue != 0:
                    if furthestValue == 0:
                        furthestValue = pointerValue
                        result[j] = 0
                        result[furthest] = pointerValue
                    elif furthestValue == pointerValue:
                        result[j] = 0
                        result[furthest] = pointerValue * 2
                        furthest -= 1
                        furthestValue = 0
                    else:
                        furthestValue = pointerValue
                        furthest -= 1
                        result[j] = 0
                        result[furthest] = pointerValue
        return Board(result)
    def moveLeft(self):
        result = self.boarddict.copy()
        for i in range(4):
            furthest = 4*i
            furthestValue = self.boarddict[furthest]
            for j in range(furthest+1, furthest+4):
                pointerValue = self.boarddict[j]
                if pointerValue != 0:
                    if furthestValue == 0:
                        furthestValue = pointerValue
                        result[j] = 0
                        result[furthest] = pointerValue
                    elif furthestValue == pointerValue:
                        result[j] = 0
                        result[furthest] = pointerValue * 2
                        furthest += 1
                        furthestValue = 0
                    else:
                        furthestValue = pointerValue
                        furthest += 1
                        result[j] = 0
                        result[furthest] = pointerValue
        return Board(result)

    def moveUp(self):
        result = self.boarddict.copy()
        for i in range(4):
            furthest = i
            furthestValue = self.boarddict[furthest]
            for j in range(furthest + 4, furthest+16, 4):
                pointerValue = self.boarddict[j]
                if pointerValue != 0:
                    if furthestValue == 0:
                        furthestValue = pointerValue
                        result[j] = 0
                        result[furthest] = pointerValue
                    elif furthestValue == pointerValue:
                        result[j] = 0
                        result[furthest] = pointerValue * 2
                        furthest += 4
                        furthestValue = 0
                    else:
                        furthestValue = pointerValue
                        furthest += 4
                        result[j] = 0
                        result[furthest] = pointerValue
        return Board(result)

    def moveDown(self):
        result = self.boarddict.copy()
        for i in range(4):
            furthest = i+12
            furthestValue = self.boarddict[furthest]
            for j in range(furthest-4, i-4, -4):
                pointerValue = self.boarddict[j]
                if pointerValue != 0:
                    if furthestValue == 0:
                        furthestValue = pointerValue
                        result[j] = 0
                        result[furthest] = pointerValue
                    elif furthestValue == pointerValue:
                        result[j] = 0
                        result[furthest] = pointerValue * 2
                        furthest -= 4
                        furthestValue = 0
                    else:
                        furthestValue = pointerValue
                        furthest -= 4
                        result[j] = 0
                        result[furthest] = pointerValue
        return Board(result)
    def __str__(self):
        return str(self.boarddict)

test = Board({1:0, 2:0, 3:0, 4:0,
        5:0, 6:0, 7:0, 8:0, 
        9:4, 10:2, 11:0, 12:2,
        13:0, 14:0, 15:0, 16:0})
print(test.moveRight())


empty = {1:0, 2:0, 3:0, 4:0,
        5:0, 6:0, 7:0, 8:0, 
        9:0, 10:0, 11:0, 12:0,
        13:0, 14:0, 15:0, 16:0}

