from libro import Libro

# 1. Creamos un libro válido y lo mostramos
l1 = Libro("1984", "George Orwell", "978-0451524935")
print(l1)

# 2. Probamos la validación al intentar devolver un libro que ya está disponible
try:
    l1.devolver()
except ValueError as error:
    print("Validación correcta:", error)