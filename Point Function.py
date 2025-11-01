class point:
    def __init__(self,x = 0, y = 0):
        self.x = x
        self.y = y
    def __str__(self):
        return "({},{})".format(self.x,self.y)
obj = point(23,99)
print(obj)
a = "abdul"
b = "wassay"
print("{},{}".format(a,b))