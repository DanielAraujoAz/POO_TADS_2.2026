import math

class Retangulo:
    def __init__(self, base, altura):
        self.set_base(base)
        self.set_altura(altura)

    def set_base(self, x): self.__base = x
    def set_altura(self, x):  self.__altura = x

    def get_base(self): return self.__base
    def get_altura(self): return self.__altura

    def calc_area(self):
        return self.__base * self.__altura

    def calc_diagonal(self):
        return math.sqrt((self.__base*self.__base)+(self.__altura*self.__altura))

    def __str__(self):
        return f"Base = {self.__base} | Altura = {self.__altura}"

class Quadrado(Retangulo):
    def __init__(self, x):
        super().__init__(x,x)

    def set_base(self, x): self.__base = x
    def set_altura(self, x):  self.__altura = x

    def get_base(self): return self.__base
    def get_altura(self): return self.__altura

    def calc_area(self):
        return super().calc_area()

    def calc_diagonal(self):
        return super().calc_diagonal()

    def __str__(self):
        return f"Base = {self.__base} | Altura = {self.__altura}"

x = Retangulo(10, 15)
y = Quadrado(10)

print(x)
print(y)

print(type(x))
print(type(y))

print(isinstance(x, Quadrado))
print(isinstance(x, Retangulo))

print(isinstance(y, Quadrado))
print(isinstance(y, Retangulo))