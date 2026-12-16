class StockSpanner:

    def __init__(self):
        self.arr = []
        self.arr2 = []

    def next(self, price: int) -> int:
        print(price)
        if self.arr != [] and self.arr[-1] > price:
            self.arr2.append([self.arr[-1],len(self.arr)])
            self.arr = []
        self.arr.append(price)

        ans = len(self.arr)
        i = 1
        while self.arr2 != [] and i <= len(self.arr2) and self.arr2[0-i][0] <= price:
            ans += self.arr2[0-i][1]
            i += 1

        return ans
        



# Your StockSpanner object will be instantiated and called as such:
# obj = StockSpanner()
# param_1 = obj.next(price)