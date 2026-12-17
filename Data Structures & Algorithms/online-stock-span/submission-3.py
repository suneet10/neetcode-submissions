class StockSpanner:

    def __init__(self):
        self.arr2 = []

    def next(self, price: int) -> int:
        
        if self.arr2 == [] or self.arr2[-1][0] > price:
            self.arr2.append([price,1])
        else:
            temp = 1
            while self.arr2 != [] and self.arr2[-1][0] <= price:
                temp += self.arr2.pop()[1]
            self.arr2.append([price,temp])
        

        return self.arr2[-1][1]