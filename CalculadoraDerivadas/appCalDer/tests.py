from django.test import TestCase
from sympy import *
# Create your tests here.

x = symbols('x')
function = input("Ingrese la función a derivar: ")
result=(diff(function, x))

def polynomial_term(coefficient, exponent):
    return f"{coefficient}*x**{exponent}"

print("La derivada de la función es: {}".format(result))