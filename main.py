from turtle import *

A = [0, 0]
B = [500, 0]
C = [250, 500]


def calcular_medio(p1, p2):
    return [(p1[0] + p2[0]) / 2, (p1[1] + p2[1]) / 2]


def desenhar_triangulo(p1, p2, p3):
    penup()
    goto(p1[0], p1[1])
    pendown()
    goto(p2[0], p2[1])
    goto(p3[0], p3[1])
    goto(p1[0], p1[1])


def sierpinski(A, B, C, nivel):
    if nivel == 0:
        desenhar_triangulo(A, B, C)
        return

    AB = calcular_medio(A, B)
    BC = calcular_medio(B, C)
    CA = calcular_medio(C, A)

    sierpinski(A, AB, CA, nivel - 1)
    sierpinski(AB, B, BC, nivel - 1)
    sierpinski(CA, BC, C, nivel - 1)


sierpinski(A, B, C, 5)
done()
