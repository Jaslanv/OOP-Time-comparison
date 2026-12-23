
class Time:
    def __init__(self, h, m, s):
        self.h = h
        self.m = m
        self.s = s

    def __gt__(self, t):
        time1 = self.h * 3600 + self.m * 60 + self.s
        time2 = t.h * 3600 + t.m * 60 + t.s

        return time1 > time2


h1 = int(input("Enter first hour: "))
m1 = int(input("Enter first minute: "))
s1 = int(input("Enter first second: "))

h2 = int(input("Enter second hour: "))
m2 = int(input("Enter second minute: "))
s2 = int(input("Enter second second: "))

t1 = Time(h1, m1, s1)
t2 = Time(h2, m2, s2)

if t1 > t2:
    print("First time is greater")
else :
    print("Second time is greater")

    
