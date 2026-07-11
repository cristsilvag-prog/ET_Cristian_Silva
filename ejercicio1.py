libros = {
    'L001': ['Sombras del Sur', 'A. Rojas', 'novela', 2019, 'AndesPress', False],
    'L002': ['Python en Ruta', 'M. Diaz', 'tecnología', 2023, 'CodeBooks', True],
    'L003': ['Mar y Viento', 'C. Silva', 'poesía', 2017, 'Litoral', False],
    'L004': ['Historia Breve', 'J. Pérez', 'historia', 2015, 'Cronos', False],
    'L005': ['Mundos Lejanos', 'L. Torres', 'ciencia ficción', 2021, 'Orión', True],
    'L006': ['Cocina Simple', 'R. Soto', 'cocina', 2018, 'Sabores', False],
}

prestamos = {
    'L001': [500, 4],
    'L002': [700, 0],
    'L003': [300, 10],
    'L004': [400, 2],
    'L005': [600, 1],
    'L006': [350, 6],
}

def buscar_codigo(codigo, libros):#Apoyos
    return codigo.upper() in libros

def leer_opcion():
    while True:
        try:
            opcion = int(input("Ingrese opción: "))
            if 1 <= opcion <= 6:
                return opcion
            else:
                print("Debe seleccionar una opción válida")
        except ValueError:
            print("Debe seleccionar una opción válida")


def menu():
    while True:
        print("\n========== MENÚ PRINCIPAL ==========")
        print("1. Copias por género")
        print("2. Búsqueda de libros por rango de multa")
        print("3. Actualizar multa de libro")
        print("4. Agregar libro")
        print("5. Eliminar libro")
        print("6. Salir")
        print("=====================================")
        opcion = leer_opcion()
        match opcion:
            case 1:
                genero = input("Ingrese género a consultar: ")
                copias_genero(genero)
            case 2:
                busqueda_multa()
            case 3:
                menu_actualizacion_multa(libros, prestamos)
            case 4:
                menu_agregar_libro(libros, prestamos)
            case 5:
                menu_eliminar_libro(libros, prestamos)
            case 6:
                print("Programa finalizado.")
                break

def copias_genero(genero):#opcion 1
    total_copias = 0
    for codigo, libro in libros.items():
        if libro[2].lower() == genero.lower():
            total_copias += prestamos[codigo][1]
    print(f"El total de copias disponibles es: {total_copias}")

def buscar_libros_por_multa(multa_min, multa_max):#opcion 2
    libros_en_rango = []
    for codigo, datos in prestamos.items():
        multa = datos[0]
        copias = datos[1]
        if multa_min <= multa <= multa_max and copias != 0:
            titulo = libros[codigo][0]
            libros_en_rango.append(f"{titulo}--{codigo}")
    if libros_en_rango:
        libros_en_rango.sort()
        print(f"Los libros encontrados son: {libros_en_rango}")
    else:
        print("No hay libros en ese rango de multa.")

def busqueda_multa():
    while True:
        try:
            m_min = input("Ingrese multa mínima: ")
            m_max = input("Ingrese multa máxima: ")
            multa_min = int(m_min)
            multa_max = int(m_max)
            if multa_min >= 0 and multa_max >= 0 and multa_min <= multa_max:
                buscar_libros_por_multa(multa_min, multa_max)
                break
            else:
                print("Valores de multa inválidos (deben ser positivos y min <= max).")
        except ValueError:
            print("Debe ingresar valores enteros.")

def actualizar_multa_data(codigo, nueva_multa, libros, prestamos): #opcion 3
    if buscar_codigo(codigo, libros):
        prestamos[codigo.upper()][0] = nueva_multa
        return True
    return False

def menu_actualizacion_multa(libros, prestamos):
    while True:
        codigo = input("Ingrese código del libro: ")
        nueva_multa = input("Ingrese nueva multa: ")
        if val_entero_positivo(nueva_multa):
            if actualizar_multa_data(codigo, int(nueva_multa), libros, prestamos):
                print("Multa actualizada.")
            else:
                print("El código no existe.")
        else:
            print("La multa debe ser un número entero positivo.")
        resp = input("¿Desea actualizar otra multa (s/n)?: ")
        if resp.lower() != 's':
            break

def registrar_nuevo_libro(codigo, titulo, autor, genero, año, editorial, es_novedad, precio_multa, copias_disponibles, libros, prestamos): #opcion 4
    cod = codigo.upper()
    if buscar_codigo(cod, libros):
        return False
    es_nov = True if es_novedad.lower() == 's' else False
    libros[cod] = [titulo, autor, genero, int(año), editorial, es_nov]
    prestamos[cod] = [int(precio_multa), int(copias_disponibles)]
    return True

def val_texto(texto): #validadores para opcion 4
    return texto.strip() != ""

def val_entero_positivo(numero):
    try:
        return int(numero) > 0
    except ValueError:
        return False

def val_entero_cero_positivo(numero):
    try:
        return int(numero) >= 0
    except ValueError:
        return False

def val_novedad(opcion):
    return opcion.lower() in ['s', 'n']

def menu_agregar_libro(libros, prestamos):
    codigo = input("Ingrese código del libro: ")
    if not val_texto(codigo) or buscar_codigo(codigo, libros):
        print("Error: El código está vacío o ya existe.")
        return
    titulo = input("Ingrese título: ")
    if not val_texto(titulo):
        print("Error: El título no puede estar vacío.")
        return
    autor = input("Ingrese autor: ")
    if not val_texto(autor):
        print("Error: El autor no puede estar vacío.")
        return
    genero = input("Ingrese género: ")
    if not val_texto(genero):
        print("Error: El género no puede estar vacío.")
        return
    año = input("Ingrese año de publicación: ")
    if not val_entero_positivo(año):
        print("Error: El año debe ser mayor que cero.")
        return
    editorial = input("Ingrese editorial: ")
    if not val_texto(editorial):
        print("Error: La editorial no puede estar vacía.")
        return
    es_novedad = input("¿Es novedad? (s/n): ")
    if not val_novedad(es_novedad):
        print("Error: Debe ingresar 's' o 'n'.")
        return
    precio_multa = input("Ingrese precio de multa: ")
    if not val_entero_positivo(precio_multa):
        print("Error: La multa debe ser mayor que cero.")
        return
    copias_disponibles = input("Ingrese copias disponibles: ")
    if not val_entero_cero_positivo(copias_disponibles):
        print("Error: Las copias deben ser cero o mayor.")
        return
    if registrar_nuevo_libro(codigo, titulo, autor, genero, año, editorial, es_novedad, precio_multa, copias_disponibles, libros, prestamos):
        print("Libro agregado exitosamente.")
    else:
        print("Error al agregar el libro.")

def ejecutar_eliminar_libro(codigo, libros, prestamos): #opcion 5
    if buscar_codigo(codigo, libros):
        cod = codigo.upper()
        del libros[cod]
        del prestamos[cod]
        return True
    return False

def menu_eliminar_libro(libros, prestamos):
    codigo = input("Ingrese código del libro: ")
    if ejecutar_eliminar_libro(codigo, libros, prestamos):
        print("Libro eliminado.")
    else:
        print("El código no existe.")

menu()