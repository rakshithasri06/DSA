class StockSpanner(object):

    def __init__(self):
        self.st = []
        self.i = 0

    def next(self, price):
        x = 1

        while self.st and self.st[-1][0] <= price:
            x += self.st.pop()[1]

        self.st.append([price, x])

        return x