class A:
    def __init__(self): self.x = 10
    def a(self): self.x += 1

class B:
    def __init__(self): self.y = 20
    def b(self): self.y += 2

class C(A, B):
    def __init__(self):
        A.__init__(self)
        B.__init__(self)

p = C()
p.a()
p.b()
print(p.x, p.y)
