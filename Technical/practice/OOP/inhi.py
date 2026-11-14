class a:
    pass
class b(a):
    pass
class c(a):
    pass
class d(c,b):
    pass
print(d.mro())