class Frete:
    def __init__(self, dist, peso):
        self.set_dist(dist)
        self.set_peso(peso)

    def set_dist(self, x): self.__dist = x
    def set_peso(self, x): self.__peso = x

    def get_dist(self): return self.__dist
    def get_peso(self): return self.__peso

    def ValorFrete(self):
        return self.__dist*self.__peso*0.01

    def __str__(self):
        return f"distancia = {self.__dist}| Peso = {self.__peso}"

class FreteExpresso(Frete):
    def __init__(self, dist, peso, seguro):
        super().__init__(dist,peso)
        self.set_seguro(seguro)

    def set_dist(self, x): self.__dist = x
    def set_peso(self, x): self.__peso = x
    def set_seguro(self, x): self.__seguro = x

    def get_dist(self): return self.__dist
    def get_peso(self): return self.__peso
    def get_seguro(self): return self.__seguro

    def ValorFrete(self):
        x = self.__dist*self.__peso*0.01
        return (x*2)+(self.__seguro*0.01)

    def __str__(self):
        return f"distancia = {self.__dist}| Peso = {self.__peso} | Seguro = {self.__seguro}"

x = Frete(10, 10)
y = FreteExpresso(12, 12, 10)

print(x)
print(y)

print(x.ValorFrete())
print(y.ValorFrete())

print(type(x))
print(type(y))

print(isinstance(x, Frete))
print(isinstance(x, FreteExpresso))

print(isinstance(y, Frete))
print(isinstance(y, FreteExpresso))