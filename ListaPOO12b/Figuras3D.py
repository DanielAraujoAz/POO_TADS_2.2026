from abc import ABC, abstractmethod

class Figura3D(ABC):
    def __init__(self):
        super().__init__()

    @abstractmethod
    def get_vol(self):
        pass

class Esfera(Figura3D):
    def __init__(self, raio):
        self.set_raio(raio)

    def set_raio(self, x): self.__raio = x
    def get_raio(self): return self.__raio

    def get_vol(self):
        v = (4*3.14*(self.__raio*self.__raio*self.__raio))/3
        return v

    def __str__(self):
        return f"raio = {self.__raio}"

class Cubo(Figura3D):
    def __init__(self, lado):
        self.set_lado(lado)

    def set_lado(self, x): self.__lado = x
    def get_lado(self): return self.__lado

    def get_vol(self):
        v = (self.__lado*self.__lado*self.__lado)
        return v

    def __str__(self):
        return f"lado = {self.__lado}"

x = Esfera(5)
y = Cubo(5)

print(x)
print(y)

print(x.get_vol())
print(y.get_vol())

print(type(x))
print(type(y))

print(isinstance(x, Cubo))
print(isinstance(x, Esfera))
print(isinstance(x, Figura3D))

print(isinstance(y, Cubo))
print(isinstance(y, Esfera))
print(isinstance(y, Figura3D))
