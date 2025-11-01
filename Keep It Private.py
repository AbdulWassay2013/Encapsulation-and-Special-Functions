class myclass:
    #private variable
    __privatevar = 99
    def __privmeth(self):
        print("I Am inside My Class")
    def hello(self):
        print("Value Of private Variable", myclass.__privatevar)
obj = myclass()
obj.hello()
obj.__privmeth()
