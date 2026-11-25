from math import sqrt

class GaussLegendre:
    # Tabla 7.9 del libro, nodo y peso
    TABLA = {
        2: [(-0.5773502692, 1.0000000000),
            (0.5773502692, 1.0000000000)],
            
        3: [(-0.7745966692, 0.5555555556),
            (0.0000000000, 0.8888888888),
            (0.7745966692, 0.5555555556)],

        4: [(-0.8611363116, 0.3478548451),
            (-0.3399810436, 0.6521451549),
            (0.3399810436, 0.6521451549),
            (0.8611363116, 0.3478548451)],

        5: [(-0.9061798459, 0.2369268851),
            (-0.5384693101, 0.4786286705),
            (0.0000000000, 0.5688888888),
            (0.5384693101, 0.4786286705),
            (0.9061798459, 0.2369268851)],

        6: [(-0.9324695142,0.1713244924),
            (-0.6612093865,0.3607615730),
            (-0.2386191861,0.4679139346),
            (0.2386191861,0.4679139346),
            (0.6612093865,0.3607615730),
            (0.9324695142,0.1713244924)],

        7: [(-0.9491079123, 0.1294849662),
            (-0.7415311856, 0.2797053915),
            (-0.4058451514, 0.3818300505),
            (0.0000000000, 0.4179591837),
            (0.4058451514, 0.3818300505),
            (0.7415311856, 0.2797053915),
            (0.9491079123, 0.1294849662)],

        8: [(-0.9602898565, 0.1012285363),
            (-0.7966664774, 0.2223810345),
            (-0.5255324099, 0.3137066459),
            (-0.1834346425, 0.3626837834),
            (0.1834346425, 0.3626837834),
            (0.5255324099, 0.3137066459),
            (0.7966664774, 0.2223810345),
            (0.9602898565, 0.1012285363)],
    }

    #n: numero de nodos
    def __init__(self, n):
        if n not in self.TABLA:
            raise ValueError(f"N debe ser uno de {sorted(self.TABLA)}")
        self.n = n
        self.pares = self.TABLA[n] #guarda dentro del objeto la lista de parejas del n seleccionado

    def integrar(self, f, a, b):
        #Aproxima la integral de f en los intervalos de integracion [a, b] mediante cambio de variable para dejar en el intervalo [-1,1]
        mitad = (b - a) / 2          # (b-a)/2
        centro = (a + b) / 2         # (a+b)/2
        suma = 0.0
        
        #Recorre la lista pareja por pareja, asignando x y w 
        for x, w in self.pares:
            t = centro + mitad * x   # cambio de variable (formula 20)
            suma += w * f(t)         # Evalua la funcion en el punto trasladado y se multiplica por el peso
        return mitad * suma          # dt = (b-a)/2 dx