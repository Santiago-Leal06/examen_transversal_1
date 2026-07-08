#GameHub

def leer_opcion():
    while True:
        try:
            opcion = int(input("Ingrese opción: "))
            if 1 <= opcion <= 6:
                return opcion
            else:
                print("Debe seleccionar una opción válida")
        except ValueError:
            print("Debe ingresar valores enteros")


def solicitar_entero(mensaje):
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print("Debe ingresar valores enteros")


def solicitar_texto(mensaje):
    while True:
        valor = input(mensaje).strip()
        if valor:
            return valor
        print("[ERROR] El campo no puede estar vacío.")



def validar_codigo(codigo, dicc_juegos):
    clave = codigo.strip().upper()
    if not codigo.strip():
        return False
    for k in dicc_juegos:
        if k.upper() == clave:
            return False
    return True

def validar_titulo(titulo):
    return bool(titulo.strip())

def validar_plataforma(plataforma):
    return bool(plataforma.strip())

def validar_genero(genero):
    return bool(genero.strip())

def validar_clasificacion(clasificacion):
    return clasificacion.strip().upper() in ['E', 'T', 'M']

def validar_multiplayer(multiplayer):
    return multiplayer.strip().lower() in ['s', 'n']

def validar_editor(editor):
    return bool(editor.strip())

def validar_precio(precio_str):
    try:
        valor = int(precio_str)
        return valor > 0  
    except ValueError:
        return False

def validar_stock(stock_str):
    try:
        valor = int(stock_str)
        return valor >= 0 
    except ValueError:
        return False
    

def buscar_codigo(codigo, dicc_juegos):
    for k in dicc_juegos:
        if k.upper() == codigo.strip().upper():
            return True
    return False


def stock_plataforma(plataforma, dicc_juegos, dicc_inventario):
    """
    Opción 1: Recorre el catálogo filtrando por plataforma (case-insensitive)
    y acumula la cantidad total de unidades disponibles desde el inventario.
    """
    total_stock = 0
    plat_buscar = plataforma.strip().lower()
    
    for codigo in dicc_juegos:
        if dicc_juegos[codigo][1].lower() == plat_buscar:
            if codigo in dicc_inventario:
                total_stock += dicc_inventario[codigo][1]
                
    print(f"El total de stock disponibles es: {total_stock}")


def busqueda_precio(p_min, p_max, dicc_juegos, dicc_inventario):
    resultados = []
    
    for codigo in dicc_inventario:
        precio = dicc_inventario[codigo][0]
        stock = dicc_inventario[codigo][1]
        
        if p_min <= precio <= p_max and stock > 0:
            titulo = dicc_juegos[codigo][0]
            resultados.append(f"{titulo}--{codigo}")
            
    if resultados:
        resultados.sort()
        print(f"Los juegos encontrados son: {resultados}")
    else:
        print("No hay juegos en ese rango de precios.")


def actualizar_precio(codigo, nuevo_precio, dicc_juegos, dicc_inventario):
    if buscar_codigo(codigo, dicc_juegos):
        for k in dicc_juegos:
            if k.upper() == codigo.strip().upper():
                dicc_inventario[k][0] = nuevo_precio
                return True
    return False


def agregar_juego(codigo, titulo, plataforma, genero, clasificacion, multiplayer_str, editor, precio, stock, dicc_juegos, dicc_inventario):
    clave = codigo.strip().upper()
    if clave in dicc_juegos:
        return False
    is_multiplayer = True if multiplayer_str.strip().lower() == 's' else False
    
    dicc_juegos[clave] = [
        titulo.strip(), 
        plataforma.strip(), 
        genero.strip(), 
        clasificacion.strip().upper(), 
        is_multiplayer, 
        editor.strip()
    ]
    
    dicc_inventario[clave] = [precio, stock]
    return True


def eliminar_juego(codigo, dicc_juegos, dicc_inventario):
    if buscar_codigo(codigo, dicc_juegos):
        clave_real = None
        for k in dicc_juegos:
            if k.upper() == codigo.strip().upper():
                clave_real = k
                break
        if clave_real:
            del dicc_juegos[clave_real]
            del dicc_inventario[clave_real]
            return True
    return False


def menu_principal():
    
    juegos = {
        'G001': ['Eclipse Runner', 'PC', 'accion', 'T', True, 'NovaStudio'],
        'G002': ['Puzzle Atlas', 'Switch', 'puzzle', 'E', False, 'BrightWorks'],
        'G003': ['Sky Legends', 'PS5', 'aventura', 'T', True, 'OrionGames'],
        'G004': ['Racing Pulse', 'PC', 'carreras', 'E', True, 'VelocityLab'],
        'G005': ['Mystic Farm', 'Switch', 'simulacion', 'E', False, 'GreenSeed'],
        'G006': ['Shadow Tactics', 'Xbox', 'estrategia', 'M', False, 'IronGate']
    }
    
    inventario = {
        'G001': [9990, 7],
        'G002': [19990, 0],
        'G003': [42990, 3],
        'G004': [14990, 5],
        'G005': [17990, 9],
        'G006': [39990, 2]
    }

    opcion = 0

    while opcion != 6:
        print("\n========== MENÚ PRINCIPAL ==========")
        print("1. Stock por plataforma")
        print("2. Búsqueda de juegos por rango de precio")
        print("3. Actualizar precio de juego")
        print("4. Agregar juego")
        print("5. Eliminar juego")
        print("6. Salir")
        print("=====================================")
        
        opcion = leer_opcion()

        if opcion == 1:
            plataforma = input("Ingrese plataforma a consultar: ")
            stock_plataforma(plataforma, juegos, inventario)
            
        elif opcion == 2:
            while True:
                try:
                    p_min = int(input("Ingrese precio mínimo: "))
                    p_max = int(input("Ingrese precio máximo: "))
                    if p_min >= 0 and p_max >= 0 and p_min <= p_max:
                        break
                    print("[AVISO] Recuerde que los valores deben ser mayores a cero y min <= max.")
                except ValueError:
                    print("Debe ingresar valores enteros")
            
            busqueda_precio(p_min, p_max, juegos, inventario)
            
        elif opcion == 3:
            otra_actualizacion = "s"
            while otra_actualizacion.lower() == "s":
                codigo = input("Ingrese código del juego: ")
                nuevo_precio_str = input("Ingrese nuevo precio: ")
                while not (nuevo_precio_str.isdigit() and int(nuevo_precio_str) > 0):
                    print("[ERROR] El precio debe ser un número entero mayor a cero.")
                    nuevo_precio_str = input("Ingrese nuevo precio: ")
                
                nuevo_precio = int(nuevo_precio_str)
                
                if actualizar_precio(codigo, nuevo_precio, juegos, inventario):
                    print("Precio actualizado")
                else:
                    print("El código no existe")
                    
                otra_actualizacion = input("¿Desea actualizar otro precio (s/n)?: ")
                
        elif opcion == 4:
            codigo = input("Ingrese código del juego: ")
            titulo = input("Ingrese título: ")
            plataforma = input("Ingrese plataforma: ")
            genero = input("Ingrese género: ")
            clasificacion = input("Ingrese clasificación: ")
            multiplayer = input("¿Es multiplayer? (s/n): ")
            editor = input("Ingrese editor: ")
            precio_str = input("Ingrese precio: ")
            stock_str = input("Ingrese stock: ")
            
            v_cod = validar_codigo(codigo, juegos)
            v_tit = validar_titulo(titulo)
            v_plat = validar_plataforma(plataforma)
            v_gen = validar_genero(genero)
            v_cl = validar_clasificacion(clasificacion)
            v_mul = validar_multiplayer(multiplayer)
            v_edi = validar_editor(editor)
            v_pre = validar_precio(precio_str)
            v_st = validar_stock(stock_str)
            
            if v_cod and v_tit and v_plat and v_gen and v_cl and v_mul and v_edi and v_pre and v_st:
                exito = agregar_juego(
                    codigo, titulo, plataforma, genero, clasificacion, 
                    multiplayer, editor, int(precio_str), int(stock_str), 
                    juegos, inventario
                )
                if exito:
                    print("Juego agregado")
                else:
                    print("El código ya existe")
            else:
                print("[ERROR] Datos inválidos o el código ya se encuentra en uso. No se registró el juego.")
                
        elif opcion == 5:
            codigo = input("Ingrese código del juego a eliminar: ")
            if eliminar_juego(codigo, juegos, inventario):
                print("Juego eliminado")
            else:
                print("El código no existe")
                
        elif opcion == 6:
            print("Programa finalizado.")

if __name__ == "__main__":
    menu_principal()