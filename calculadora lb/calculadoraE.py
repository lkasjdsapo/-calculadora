class especial:
    def factorial(self, a):
        fact = 1
        for i in range(1, a + 1):
            fact *= i
        return fact
    def fibonacci(self, n):
        a, b = 0, 1
        secuencia = []
        for i in range(n):
            secuencia.append(a)
            a, b = b, a + b
        return secuencia
    def iva(self, a,b):
        iva = a * b/100
        total = a + iva
        return total