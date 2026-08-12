import math 

class trigonometria:
    def seno(self, a):
        return round(math.sin(math.radians(a)),10)
    def coseno(self, a):
        return round(math.cos(math.radians(a)),10)
    def tangente(self, a):
        return round(math.tan(math.radians(a)),10)
    def raiz_cuadrada(self, a):
        return a**0.5
    def mcd(self, a, b):
        return math.gcd(a, b)
    def mcm(self, a, b):
        return (a * b) // math.gcd(a, b)