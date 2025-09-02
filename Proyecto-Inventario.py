from typing import Dict, List, Callable
def _s(txt: str) -> str:
    return str(txt).replace(":", "·")


def quicksort(seq: List, key: Callable = lambda x: x) -> List:
    if len(seq) <= 1:
        return seq[:]
    pivot = key(seq[len(seq)//2])
    menores = [x for x in seq if key(x) < pivot]
    iguales = [x for x in seq if key(x) == pivot]
    mayores = [x for x in seq if key(x) > pivot]
    return quicksort(menores, key) + iguales + quicksort(mayores, key)


def busqueda_secuencial(seq: List, pred: Callable) -> List:
    return [x for x in seq if pred(x)]

class Categoria:
    def __init__(self, id_categoria: str, nombre: str):
        self.id_categoria = id_categoria
        self.nombre = nombre
    def __str__(self):
        return f"[{self.id_categoria}] {self.nombre}"


class Producto:
    def __init__(self, id_producto: str, nombre: str, precio: float, id_categoria: str,
                 total_compras: int = 0, total_ventas: int = 0, stock: int = 0):
        self.id_producto = id_producto
        self.nombre = nombre
        self.precio = float(precio)
        self.id_categoria = id_categoria
        self.total_compras = int(total_compras)
        self.total_ventas = int(total_ventas)
        self.stock = int(stock)
    def mostrar_info_producto(self) -> str:
        return (f"Producto({self.id_producto}) | {self.nombre} | "
                f"Precio: {self.precio:.2f} | Categoría: {self.id_categoria} | "
                f"Stock: {self.stock}")


class Cliente:
    def __init__(self, nit: str, nombre: str, direccion: str, telefono: str, correo: str):
        self.nit = nit
        self.nombre = nombre
        self.direccion = direccion
        self.telefono = telefono
        self.correo = correo
    def mostrar_info_cliente(self) -> str:
        return f"NIT: {self.nit} | Nombre: {self.nombre} | Dirección: {self.direccion}"


class Proveedor:
    def __init__(self, nit: str, nombre: str, direccion: str, telefono: str, correo: str, empresa: str):
        self.nit = nit
        self.nombre = nombre
        self.direccion = direccion
        self.telefono = telefono
        self.correo = correo
        self.empresa = empresa
    def mostrar_info_proveedor(self) -> str:
        return f"NIT: {self.nit} | Proveedor: {self.nombre} | Empresa: {self.empresa}"


class Empleado:
    def __init__(self, id_empleado: str, nombre: str, direccion: str, telefono: str, correo: str, puesto: str):
        self.id_empleado = id_empleado
        self.nombre = nombre
        self.direccion = direccion
        self.telefono = telefono
        self.correo = correo
        self.puesto = puesto
    def __str__(self):
        return f"Empleado({self.id_empleado}) {self.nombre} | {self.puesto}"


class Venta:
    def __init__(self, id_venta: str, fecha_venta: str, id_empleado: str, nit_cliente: str, total: float):
        self.id_venta = id_venta
        self.fecha_venta = fecha_venta
        self.id_empleado = id_empleado
        self.nit_cliente = nit_cliente
        self.total = float(total)
    def __str__(self):
        return f"Venta {self.id_venta} | Fecha: {self.fecha_venta} | Empleado: {self.id_empleado} | Cliente: {self.nit_cliente} | Total: {self.total:.2f}"


class Compra:
    def __init__(self, id_compra: str, fecha_ingreso: str, id_empleado: str, nit_proveedor: str, total: float):
        self.id_compra = id_compra
        self.fecha_ingreso = fecha_ingreso
        self.id_empleado = id_empleado
        self.nit_proveedor = nit_proveedor
        self.total = float(total)
    def __str__(self):
        return f"Compra {self.id_compra} | Fecha: {self.fecha_ingreso} | Empleado: {self.id_empleado} | Proveedor: {self.nit_proveedor} | Total: {self.total:.2f}"


class DetalleCompra:
    def __init__(self, id_detalle_compra: str, id_compra: str, cantidad: int, id_producto: str, subtotal: float, fecha_caducidad: str):
        self.id_detalle_compra = id_detalle_compra
        self.id_compra = id_compra
        self.cantidad = int(cantidad)
        self.id_producto = id_producto
        self.subtotal = float(subtotal)
        self.fecha_caducidad = fecha_caducidad
    def mostrar_info_det_compra(self) -> str:
        return f"DetalleCompra {self.id_detalle_compra} | Producto: {self.id_producto} | Cant: {self.cantidad} | Subtotal: {self.subtotal:.2f} | Caduca: {self.fecha_caducidad}"


class DetalleVenta:
    def __init__(self, id_detalle_venta: str, id_venta: str, cantidad: int, id_producto: str, subtotal: float, stock: int):
        self.id_detalle_venta = id_detalle_venta
        self.id_venta = id_venta
        self.cantidad = int(cantidad)
        self.id_producto = id_producto
        self.subtotal = float(subtotal)
        self.stock = int(stock)  # stock resultante después de la venta
    def mostrar_info_det_venta(self) -> str:
        return f"DetalleVenta {self.id_detalle_venta} | Producto: {self.id_producto} | Cant: {self.cantidad} | Subtotal: {self.subtotal:.2f}"


class MovimientoInventario:
    def __init__(self, id_mov: str, fecha: str, tipo: str, id_ref: str, id_producto: str,
                 entrada: int, salida: int, stock_resultante: int,
                 costo_unitario: float = 0.0, precio_unitario: float = 0.0):
        self.id_mov = id_mov
        self.fecha = fecha
        self.tipo = tipo  # "COMPRA" o "VENTA"
        self.id_ref = id_ref
        self.id_producto = id_producto
        self.entrada = int(entrada)
        self.salida = int(salida)
        self.stock_resultante = int(stock_resultante)
        self.costo_unitario = float(costo_unitario)
        self.precio_unitario = float(precio_unitario)
    def __str__(self):
        return (f"Kardex({self.id_mov}) {self.fecha} {self.tipo} ref={self.id_ref} "
                f"prod={self.id_producto} E={self.entrada} S={self.salida} "
                f"Stock={self.stock_resultante} CU={self.costo_unitario:.2f} PU={self.precio_unitario:.2f}")


class CategoriasTXT:
    ARCHIVO = "categorias.txt"
    def __init__(self):
        self.categorias: Dict[str, Categoria] = {}
    def cargar(self):
        try:
            self.categorias.clear()
            with open(self.ARCHIVO, "r", encoding="utf-8") as f:
                for linea in f:
                    linea = linea.strip()
                    if not linea: continue
                    try:
                        idc, nombre = linea.split(":")
                    except ValueError:
                        print(f"Aviso: línea inválida en {self.ARCHIVO}: {linea!r}")
                        continue
                    self.categorias[idc] = Categoria(idc, nombre)
        except FileNotFoundError:
            print(f"No existe {self.ARCHIVO}, se creará al guardar.")
    def guardar(self):
        with open(self.ARCHIVO, "w", encoding="utf-8") as f:
            for idc, c in self.categorias.items():
                f.write(f"{_s(idc)}:{_s(c.nombre)}\n")


class ProductosTXT:
    ARCHIVO = "producto.txt"
    def __init__(self):
        self.productos: Dict[str, Producto] = {}
    def cargar(self):
        try:
            self.productos.clear()
            with open(self.ARCHIVO, "r", encoding="utf-8") as f:
                for linea in f:
                    linea = linea.strip()
                    if not linea: continue
                    partes = linea.split(":")
                    if len(partes) != 7:
                        print(f"Aviso: línea inválida en {self.ARCHIVO}: {linea!r}")
                        continue
                    idp, nombre, precio, idc, tc, tv, stock = partes
                    try:
                        p = Producto(idp, nombre, float(precio), idc, int(tc), int(tv), int(stock))
                    except ValueError:
                        print(f"Aviso: conversión numérica falló en {self.ARCHIVO}: {linea!r}")
                        continue
                    self.productos[idp] = p
        except FileNotFoundError:
            print(f"No existe {self.ARCHIVO}, se creará al guardar.")
    def guardar(self):
        with open(self.ARCHIVO, "w", encoding="utf-8") as f:
            for idp, p in self.productos.items():
                f.write(f"{_s(p.id_producto)}:{_s(p.nombre)}:{p.precio}:{_s(p.id_categoria)}:{p.total_compras}:{p.total_ventas}:{p.stock}\n")


class ClientesTXT:
    ARCHIVO = "clientes.txt"
    def __init__(self):
        self.clientes: Dict[str, Cliente] = {}
    def cargar(self):
        try:
            self.clientes.clear()
            with open(self.ARCHIVO, "r", encoding="utf-8") as f:
                for linea in f:
                    linea = linea.strip()
                    if not linea: continue
                    partes = linea.split(":")
                    if len(partes) != 5:
                        print(f"Aviso: línea inválida en {self.ARCHIVO}: {linea!r}")
                        continue
                    nit, nombre, direccion, telefono, correo = partes
                    self.clientes[nit] = Cliente(nit, nombre, direccion, telefono, correo)
        except FileNotFoundError:
            print(f"No existe {self.ARCHIVO}, se creará al guardar.")
    def guardar(self):
        with open(self.ARCHIVO, "w", encoding="utf-8") as f:
            for nit, c in self.clientes.items():
                f.write(f"{_s(nit)}:{_s(c.nombre)}:{_s(c.direccion)}:{_s(c.telefono)}:{_s(c.correo)}\n")


class ProveedoresTXT:
    ARCHIVO = "proveedores.txt"
    def __init__(self):
        self.proveedores: Dict[str, Proveedor] = {}
    def cargar(self):
        try:
            self.proveedores.clear()
            with open(self.ARCHIVO, "r", encoding="utf-8") as f:
                for linea in f:
                    linea = linea.strip()
                    if not linea: continue
                    partes = linea.split(":")
                    if len(partes) != 6:
                        print(f"Aviso: línea inválida en {self.ARCHIVO}: {linea!r}")
                        continue
                    nit, nombre, direccion, telefono, correo, empresa = partes
                    self.proveedores[nit] = Proveedor(nit, nombre, direccion, telefono, correo, empresa)
        except FileNotFoundError:
            print(f"No existe {self.ARCHIVO}, se creará al guardar.")
    def guardar(self):
        with open(self.ARCHIVO, "w", encoding="utf-8") as f:
            for nit, p in self.proveedores.items():
                f.write(f"{_s(nit)}:{_s(p.nombre)}:{_s(p.direccion)}:{_s(p.telefono)}:{_s(p.correo)}:{_s(p.empresa)}\n")


class EmpleadosTXT:
    ARCHIVO = "empleados.txt"
    def __init__(self):
        self.empleados: Dict[str, Empleado] = {}
    def cargar(self):
        try:
            self.empleados.clear()
            with open(self.ARCHIVO, "r", encoding="utf-8") as f:
                for linea in f:
                    linea = linea.strip()
                    if not linea: continue
                    partes = linea.split(":")
                    if len(partes) != 6:
                        print(f"Aviso: línea inválida en {self.ARCHIVO}: {linea!r}")
                        continue
                    ide, nombre, direccion, telefono, correo, puesto = partes
                    self.empleados[ide] = Empleado(ide, nombre, direccion, telefono, correo, puesto)
        except FileNotFoundError:
            print(f"No existe {self.ARCHIVO}, se creará al guardar.")
    def guardar(self):
        with open(self.ARCHIVO, "w", encoding="utf-8") as f:
            for ide, e in self.empleados.items():
                f.write(f"{_s(ide)}:{_s(e.nombre)}:{_s(e.direccion)}:{_s(e.telefono)}:{_s(e.correo)}:{_s(e.puesto)}\n")


class DetalleComprasTXT:
    ARCHIVO = "detalle_compras.txt"
    def __init__(self):
        self.detalles: Dict[str, DetalleCompra] = {}
    def cargar(self):
        try:
            self.detalles.clear()
            with open(self.ARCHIVO, "r", encoding="utf-8") as f:
                for linea in f:
                    linea = linea.strip()
                    if not linea: continue
                    partes = linea.split(":")
                    if len(partes) != 6:
                        print(f"Aviso: línea inválida en {self.ARCHIVO}: {linea!r}")
                        continue
                    idd, idc, idp, cant, subt, fec = partes
                    try:
                        self.detalles[idd] = DetalleCompra(idd, idc, int(cant), idp, float(subt), fec)
                    except ValueError:
                        print(f"Aviso: conversión numérica falló en {self.ARCHIVO}: {linea!r}")
        except FileNotFoundError:
            print(f"No existe {self.ARCHIVO}, se creará al guardar.")
    def guardar(self):
        with open(self.ARCHIVO, "w", encoding="utf-8") as f:
            for idd, d in self.detalles.items():
                f.write(f"{_s(d.id_detalle_compra)}:{_s(d.id_compra)}:{_s(d.id_producto)}:{d.cantidad}:{d.subtotal}:{_s(d.fecha_caducidad)}\n")
    def de_compra(self, id_compra: str) -> List[DetalleCompra]:
        return [d for d in self.detalles.values() if d.id_compra == id_compra]


class ComprasTXT:
    ARCHIVO = "compras.txt"
    def __init__(self):
        self.compras: Dict[str, Compra] = {}
    def cargar(self):
        try:
            self.compras.clear()
            with open(self.ARCHIVO, "r", encoding="utf-8") as f:
                for linea in f:
                    linea = linea.strip()
                    if not linea: continue
                    partes = linea.split(":")
                    if len(partes) != 5:
                        print(f"Aviso: línea inválida en {self.ARCHIVO}: {linea!r}")
                        continue
                    idc, fecha, id_emp, nit_prov, total = partes
                    try:
                        self.compras[idc] = Compra(idc, fecha, id_emp, nit_prov, float(total))
                    except ValueError:
                        print(f"Aviso: conversión numérica falló en {self.ARCHIVO}: {linea!r}")
        except FileNotFoundError:
            print(f"No existe {self.ARCHIVO}, se creará al guardar.")
    def guardar(self):
        with open(self.ARCHIVO, "w", encoding="utf-8") as f:
            for idc, c in self.compras.items():
                f.write(f"{_s(c.id_compra)}:{_s(c.fecha_ingreso)}:{_s(c.id_empleado)}:{_s(c.nit_proveedor)}:{c.total}\n")


class DetalleVentasTXT:
    ARCHIVO = "detalle_ventas.txt"
    def __init__(self):
        self.detalles: Dict[str, DetalleVenta] = {}
    def cargar(self):
        try:
            self.detalles.clear()
            with open(self.ARCHIVO, "r", encoding="utf-8") as f:
                for linea in f:
                    linea = linea.strip()
                    if not linea: continue
                    partes = linea.split(":")
                    if len(partes) != 6:
                        print(f"Aviso: línea inválida en {self.ARCHIVO}: {linea!r}")
                        continue
                    idd, idv, idp, cant, subt, stock = partes
                    try:
                        self.detalles[idd] = DetalleVenta(idd, idv, int(cant), idp, float(subt), int(stock))
                    except ValueError:
                        print(f"Aviso: conversión numérica falló en {self.ARCHIVO}: {linea!r}")
        except FileNotFoundError:
            print(f"No existe {self.ARCHIVO}, se creará al guardar.")
    def guardar(self):
        with open(self.ARCHIVO, "w", encoding="utf-8") as f:
            for idd, d in self.detalles.items():
                f.write(f"{_s(d.id_detalle_venta)}:{_s(d.id_venta)}:{_s(d.id_producto)}:{d.cantidad}:{d.subtotal}:{d.stock}\n")
    def de_venta(self, id_venta: str) -> List[DetalleVenta]:
        return [d for d in self.detalles.values() if d.id_venta == id_venta]


class VentasTXT:
    ARCHIVO = "ventas.txt"
    def __init__(self):
        self.ventas: Dict[str, Venta] = {}
    def cargar(self):
        try:
            self.ventas.clear()
            with open(self.ARCHIVO, "r", encoding="utf-8") as f:
                for linea in f:
                    linea = linea.strip()
                    if not linea: continue
                    partes = linea.split(":")
                    if len(partes) != 5:
                        print(f"Aviso: línea inválida en {self.ARCHIVO}: {linea!r}")
                        continue
                    idv, fecha, id_emp, nit_cli, total = partes
                    try:
                        self.ventas[idv] = Venta(idv, fecha, id_emp, nit_cli, float(total))
                    except ValueError:
                        print(f"Aviso: conversión numérica falló en {self.ARCHIVO}: {linea!r}")
        except FileNotFoundError:
            print(f"No existe {self.ARCHIVO}, se creará al guardar.")
    def guardar(self):
        with open(self.ARCHIVO, "w", encoding="utf-8") as f:
            for idv, v in self.ventas.items():
                f.write(f"{_s(v.id_venta)}:{_s(v.fecha_venta)}:{_s(v.id_empleado)}:{_s(v.nit_cliente)}:{v.total}\n")


class KardexTXT:
    ARCHIVO = "kardex.txt"
    def __init__(self):
        self.movimientos: Dict[str, MovimientoInventario] = {}
    def cargar(self):
        try:
            self.movimientos.clear()
            with open(self.ARCHIVO, "r", encoding="utf-8") as f:
                for linea in f:
                    linea = linea.strip()
                    if not linea:
                        continue
                    partes = linea.split(":")
                    if len(partes) != 10:
                        print(f"Aviso: línea inválida en {self.ARCHIVO}: {linea!r}")
                        continue
                    (idm, fecha, tipo, idref, idp, ent, sal, stock, cu, pu) = partes
                    try:
                        mov = MovimientoInventario(idm, fecha, tipo, idref, idp, int(ent), int(sal), int(stock), float(cu), float(pu))
                        self.movimientos[idm] = mov
                    except ValueError:
                        print(f"Aviso: conversión numérica falló en {self.ARCHIVO}: {linea!r}")
        except FileNotFoundError:
            print(f"No existe {self.ARCHIVO}, se creará al guardar.")
    def guardar(self):
        with open(self.ARCHIVO, "w", encoding="utf-8") as f:
            for idm, m in self.movimientos.items():
                f.write(f"{_s(m.id_mov)}:{_s(m.fecha)}:{_s(m.tipo)}:{_s(m.id_ref)}:{_s(m.id_producto)}:{m.entrada}:{m.salida}:{m.stock_resultante}:{m.costo_unitario}:{m.precio_unitario}\n")
    # utilidades
    def de_producto(self, id_producto: str) -> List[MovimientoInventario]:
        return [m for m in self.movimientos.values() if m.id_producto == id_producto]


class RegistrarCategorias:
    def __init__(self, repo: CategoriasTXT):
        self.repo = repo
    def ejecutar(self):
        while True:
            idc = input("Ingrese ID de la Categoría: ").strip()
            if not idc:
                print("Error: El ID no puede estar vacío.\n"); continue
            if idc in self.repo.categorias:
                print(f"Error: El ID '{idc}' ya está registrado.\n"); continue
            break
        while True:
            nombre = input("Ingrese nombre de la Categoría: ").strip()
            if not nombre:
                print("Error: El nombre no puede estar vacío.\n"); continue
            break
        self.repo.categorias[idc] = Categoria(idc, nombre); self.repo.guardar()
        print(f"\nCategoría '{nombre}' registrada y guardada con éxito.\n")


class ListarCategorias:
    def __init__(self, repo: CategoriasTXT):
        self.repo = repo
    def ejecutar(self):
        if not self.repo.categorias:
            print("No hay categorías registradas."); return
        print("\nCategorías registradas:")
        # orden alfabético por nombre usando QuickSort
        cats = quicksort(list(self.repo.categorias.values()), key=lambda c: c.nombre.lower())
        for c in cats: print(c)


class ActualizarCategoria:
    def __init__(self, repo: CategoriasTXT):
        self.repo = repo
    def ejecutar(self):
        if not self.repo.categorias:
            print("No hay categorías registradas.\n"); return
        idc = input("Ingrese ID de la Categoría a actualizar: ").strip()
        if not idc or idc not in self.repo.categorias:
            print("ID inválido o no existe.\n"); return
        cat = self.repo.categorias[idc]
        print(f"Actual: {cat}")
        nuevo_nombre = input(f"Nuevo nombre [{cat.nombre}]: ").strip() or cat.nombre
        cat.nombre = nuevo_nombre; self.repo.guardar()
        print("\nCategoría actualizada y guardada.")
        print(cat, "\n")


class EliminarCategoria:
    def __init__(self, cat_repo: CategoriasTXT, prod_repo: ProductosTXT):
        self.cat_repo = cat_repo; self.prod_repo = prod_repo
    def ejecutar(self):
        if not self.cat_repo.categorias:
            print("No hay categorías registradas.\n"); return
        idc = input("Ingrese ID de la Categoría a eliminar: ").strip()
        if not idc or idc not in self.cat_repo.categorias:
            print("ID inválido o no existe.\n"); return
        usados = [p.id_producto for p in self.prod_repo.productos.values() if p.id_categoria == idc]
        if usados:
            print(f"\nNo se puede eliminar. La categoría '{idc}' está en uso por {len(usados)} producto(s).")
            print("Ejemplos:", ", ".join(usados[:5]))
            print("Sugerencia: reasigne los productos a otra categoría o elimínelos primero.\n")
            return
        print(f"\nInformación: {self.cat_repo.categorias[idc]}")
        conf = input("¿Seguro que desea eliminarla? (S/N): ").strip().upper()
        if conf != "S": print("Operación cancelada.\n"); return
        eliminada = self.cat_repo.categorias.pop(idc); self.cat_repo.guardar()
        print("\nCategoría eliminada y cambios guardados:")
        print(eliminada, "\n")


class RegistrarProducto:
    def __init__(self, repo: ProductosTXT, categorias: Dict[str, Categoria]):
        self.repo = repo; self.categorias = categorias
    def ejecutar(self):
        while True:
            idp = input("Ingrese código del Producto: ").strip()
            if not idp: print("Error: El código no puede estar vacío.\n"); continue
            if idp in self.repo.productos: print(f"Error: El código '{idp}' ya está registrado.\n"); continue
            break
        while True:
            nombre = input("Ingrese nombre del Producto: ").strip()
            if not nombre: print("Error: El nombre no puede estar vacío.\n"); continue
            break
        while True:
            txt = input("Ingrese precio Q(0.0): ").strip()
            try:
                precio = float(txt)
                if precio <= 0: print("Error: El precio debe ser mayor que 0.\n"); continue
                break
            except ValueError:
                print("Error: Debe ingresar un número válido.\n")
        if not self.categorias:
            print("No hay categorías registradas. Agregue una primero.\n"); return
        categorias_lista = list(self.categorias.values())
        while True:
            print("\nCategorías disponibles:")
            for i, cat in enumerate(categorias_lista, 1):
                print(f"{i}. {cat}")
            opcion = input("Seleccione el número de la Categoría: ").strip()
            if not opcion.isdigit() or not (1 <= int(opcion) <= len(categorias_lista)):
                print("Error: opción inválida.\n"); continue
            idc = categorias_lista[int(opcion) - 1].id_categoria; break
        while True:
            txt = input("Ingrese stock inicial: ").strip()
            try:
                stock = int(txt)
                if stock < 0: print("Error: El stock no puede ser negativo.\n"); continue
                break
            except ValueError:
                print("Error: Debe ingresar un entero válido.\n")
        self.repo.productos[idp] = Producto(idp, nombre, precio, idc, stock=stock)
        self.repo.guardar()
        print("\nProducto registrado y guardado con éxito")
        print(self.repo.productos[idp].mostrar_info_producto(), "\n")


class ActualizarProducto:
    def __init__(self, repo: ProductosTXT, categorias: Dict[str, Categoria]):
        self.repo = repo; self.categorias = categorias
    def ejecutar(self):
        if not self.repo.productos:
            print("No hay productos registrados.\n"); return
        codigo = input("Ingrese código del Producto a actualizar: ").strip()
        if not codigo:
            print("Error: El código no puede estar vacío.\n")
            return
        if codigo not in self.repo.productos:
            print(f"Error: No existe un producto con código '{codigo}'.\n")
            return
        p = self.repo.productos[codigo]
        print("\nInformación actual:"); print(p.mostrar_info_producto())
        nuevo_nombre = input(f"Nuevo nombre [{p.nombre}]: ").strip() or p.nombre
        while True:
            txt = input(f"Nuevo precio Q.[{p.precio}]: ").strip()
            if txt == "": nuevo_precio = p.precio; break
            try:
                nuevo_precio = float(txt)
                if nuevo_precio <= 0: print("Debe ser > 0.\n"); continue
                break
            except ValueError:
                print("Número inválido.\n")
        categorias_lista = list(self.categorias.values())
        if categorias_lista:
            print("\nCategorías disponibles:")
            for i, cat in enumerate(categorias_lista, 1):
                print(f"{i}. {cat}")
            op = input(f"Seleccione nueva Categoría (Enter mantiene '{p.id_categoria}'): ").strip()
            if op == "":
                nuevo_idc = p.id_categoria
            elif op.isdigit() and 1 <= int(op) <= len(categorias_lista):
                nuevo_idc = categorias_lista[int(op) - 1].id_categoria
            else:
                print("Opción inválida, se mantiene."); nuevo_idc = p.id_categoria
        else:
            nuevo_idc = p.id_categoria
        while True:
            txt = input(f"Nuevo stock [{p.stock}]: ").strip()
            if txt == "": nuevo_stock = p.stock; break
            try:
                nuevo_stock = int(txt)
                if nuevo_stock < 0: print("No puede ser negativo.\n"); continue
                break
            except ValueError:
                print("Entero inválido.\n")
        p.nombre, p.precio, p.id_categoria, p.stock = nuevo_nombre, nuevo_precio, nuevo_idc, nuevo_stock
        self.repo.guardar()
        print("\nProducto actualizado y guardado.")
        print(p.mostrar_info_producto(), "\n")


class EliminarProducto:
    def __init__(self, repo: ProductosTXT, detv_repo: 'DetalleVentasTXT', detc_repo: 'DetalleComprasTXT', kardex_repo: 'KardexTXT'):
        self.repo = repo; self.detv_repo = detv_repo; self.detc_repo = detc_repo; self.kardex_repo = kardex_repo
    def ejecutar(self):
        if not self.repo.productos: print("No hay productos."); return
        codigo = input("Código a eliminar: ").strip()
        if codigo not in self.repo.productos: print("No existe."); return
        usados_v = [d.id_detalle_venta for d in self.detv_repo.detalles.values() if d.id_producto == codigo]
        usados_c = [d.id_detalle_compra for d in self.detc_repo.detalles.values() if d.id_producto == codigo]
        usados_k = [m.id_mov for m in self.kardex_repo.movimientos.values() if m.id_producto == codigo]
        if usados_v or usados_c or usados_k:
            print(f"No se puede eliminar. Usado en {len(usados_v)} det. venta, {len(usados_c)} det. compra y {len(usados_k)} mov. kárdex.")
            return
        print(self.repo.productos[codigo].mostrar_info_producto())
        if input("¿Eliminar? (S/N): ").strip().upper()!="S": print("Cancelado."); return
        elim = self.repo.productos.pop(codigo); self.repo.guardar()
        print("\nProducto eliminado.\n", elim.mostrar_info_producto(), "\n")


class ListarProductos:
    def __init__(self, repo: ProductosTXT): self.repo = repo
    def ejecutar(self):
        if not self.repo.productos: print("No hay productos."); return
        print("\nProductos (ordenados por nombre):")
        productos = quicksort(list(self.repo.productos.values()), key=lambda p: p.nombre.lower())
        for p in productos: print(p.mostrar_info_producto())


class RegistrarCliente:
    def __init__(self, repo: ClientesTXT): self.repo = repo
    def ejecutar(self):
        while True:
            nit = input("NIT: ").strip()
            if not nit: print("Obligatorio.\n"); continue
            if nit in self.repo.clientes: print("Ya existe.\n"); continue
            break
        nombre = input("Nombre: ").strip()
        direccion = input("Dirección: ").strip()
        while True:
            tel = input("Teléfono: ").strip()
            if not tel.isdigit(): print("Sólo números.\n"); continue
            break
        while True:
            correo = input("Correo: ").strip()
            if "@" not in correo or "." not in correo: print("Correo inválido.\n"); continue
            break
        self.repo.clientes[nit] = Cliente(nit, nombre, direccion, tel, correo); self.repo.guardar()
        print("\nCliente registrado.\n", self.repo.clientes[nit].mostrar_info_cliente(), "\n")


class ActualizarCliente:
    def __init__(self, repo: ClientesTXT): self.repo = repo
    def ejecutar(self):
        if not self.repo.clientes: print("No hay clientes."); return
        nit = input("NIT a actualizar: ").strip()
        if nit not in self.repo.clientes: print("No existe."); return
        c = self.repo.clientes[nit]; print(c.mostrar_info_cliente())
        nuevo_nombre = input(f"Nuevo nombre [{c.nombre}]: ").strip() or c.nombre
        nueva_dir = input(f"Nueva dirección [{c.direccion}]: ").strip() or c.direccion
        while True:
            txt = input(f"Nuevo teléfono [{c.telefono}]: ").strip()
            if not txt: nuevo_tel = c.telefono; break
            if not txt.isdigit(): print("Sólo números.\n"); continue
            nuevo_tel = txt; break
        while True:
            txt = input(f"Nuevo correo [{c.correo}]: ").strip()
            if not txt: nuevo_correo = c.correo; break
            if "@" not in txt or "." not in txt: print("Correo inválido.\n"); continue
            nuevo_correo = txt; break
        c.nombre, c.direccion, c.telefono, c.correo = nuevo_nombre, nueva_dir, nuevo_tel, nuevo_correo
        self.repo.guardar()
        print("\nCliente actualizado.\n", c.mostrar_info_cliente(), "\n")


class EliminarCliente:
    def __init__(self, repo: ClientesTXT, ventas_repo: VentasTXT):
        self.repo = repo; self.ventas_repo = ventas_repo
    def ejecutar(self):
        if not self.repo.clientes: print("No hay clientes."); return
        nit = input("NIT a eliminar: ").strip()
        if nit not in self.repo.clientes: print("No existe."); return
        usadas = [v.id_venta for v in self.ventas_repo.ventas.values() if v.nit_cliente == nit]
        if usadas:
            print(f"No se puede eliminar. El cliente está en {len(usadas)} venta(s): {', '.join(usadas[:5])}")
            return
        print(self.repo.clientes[nit].mostrar_info_cliente())
        if input("¿Eliminar? (S/N): ").strip().upper()!="S": print("Cancelado."); return
        elim = self.repo.clientes.pop(nit); self.repo.guardar()
        print("\nCliente eliminado.\n", elim.mostrar_info_cliente(), "\n")


class ListarClientes:
    def __init__(self, repo: ClientesTXT): self.repo = repo
    def ejecutar(self, ordenar_por: str = "nombre"):
        if not self.repo.clientes: print("No hay clientes."); return
        clientes = list(self.repo.clientes.values())
        if ordenar_por == "nombre":
            clientes = quicksort(clientes, key=lambda c: c.nombre.lower())
        elif ordenar_por == "nit":
            clientes = quicksort(clientes, key=lambda c: c.nit)
        print("\nClientes:")
        for c in clientes: print(c.mostrar_info_cliente())


class BuscarCliente:
    def __init__(self, repo: ClientesTXT): self.repo = repo
    def por_nit(self):
        nit = input("NIT a buscar: ").strip()
        res = self.repo.clientes.get(nit)
        if res: print(res.mostrar_info_cliente())
        else: print("No encontrado.")
    def por_nombre(self):
        nombre = input("Nombre exacto a buscar: ").strip().lower()
        resultados = busqueda_secuencial(list(self.repo.clientes.values()), lambda c: c.nombre.lower() == nombre)
        if resultados:
            for c in resultados: print(c.mostrar_info_cliente())
        else:
            print("Sin coincidencias.")


class RegistrarProveedor:
    def __init__(self, repo: ProveedoresTXT): self.repo = repo
    def ejecutar(self):
        while True:
            nit = input("NIT Proveedor: ").strip()
            if not nit: print("Obligatorio.\n"); continue
            if nit in self.repo.proveedores: print("Ya existe.\n"); continue
            break
        nombre = input("Nombre: ").strip()
        empresa = input("Empresa: ").strip()
        direccion = input("Dirección: ").strip()
        while True:
            tel = input("Teléfono: ").strip()
            if not tel.isdigit(): print("Sólo números.\n"); continue
            break
        while True:
            correo = input("Correo: ").strip()
            if "@" not in correo or "." not in correo: print("Correo inválido.\n"); continue
            break
        self.repo.proveedores[nit] = Proveedor(nit, nombre, direccion, tel, correo, empresa); self.repo.guardar()
        print("\nProveedor registrado.\n", self.repo.proveedores[nit].mostrar_info_proveedor(), "\n")


class ActualizarProveedor:
    def __init__(self, repo: ProveedoresTXT): self.repo = repo
    def ejecutar(self):
        if not self.repo.proveedores: print("No hay proveedores."); return
        nit = input("NIT a actualizar: ").strip()
        if nit not in self.repo.proveedores: print("No existe."); return
        p = self.repo.proveedores[nit]; print(p.mostrar_info_proveedor())
        nombre = input(f"Nuevo nombre [{p.nombre}]: ").strip() or p.nombre
        empresa = input(f"Nueva empresa [{p.empresa}]: ").strip() or p.empresa
        direccion = input(f"Nueva dirección [{p.direccion}]: ").strip() or p.direccion
        while True:
            txt = input(f"Nuevo teléfono [{p.telefono}]: ").strip()
            if not txt: tel = p.telefono; break
            if not txt.isdigit(): print("Sólo números.\n"); continue
            tel = txt; break
        while True:
            txt = input(f"Nuevo correo [{p.correo}]: ").strip()
            if not txt: correo = p.correo; break
            if "@" not in txt or "." not in txt: print("Correo inválido.\n"); continue
            correo = txt; break
        p.nombre, p.empresa, p.direccion, p.telefono, p.correo = nombre, empresa, direccion, tel, correo
        self.repo.guardar()
        print("\nProveedor actualizado.\n", p.mostrar_info_proveedor(), "\n")


class EliminarProveedor:
    def __init__(self, repo: ProveedoresTXT, compras_repo: ComprasTXT):
        self.repo = repo; self.compras_repo = compras_repo
    def ejecutar(self):
        if not self.repo.proveedores: print("No hay proveedores."); return
        nit = input("NIT a eliminar: ").strip()
        if nit not in self.repo.proveedores: print("No existe."); return
        usadas = [c.id_compra for c in self.compras_repo.compras.values() if c.nit_proveedor == nit]
        if usadas:
            print(f"No se puede eliminar. En {len(usadas)} compra(s): {', '.join(usadas[:5])}")
            return
        print(self.repo.proveedores[nit].mostrar_info_proveedor())
        if input("¿Eliminar? (S/N): ").strip().upper()!="S": print("Cancelado."); return
        elim = self.repo.proveedores.pop(nit); self.repo.guardar()
        print("\nProveedor eliminado.\n", elim.mostrar_info_proveedor(), "\n")


class ListarProveedores:
    def __init__(self, repo: ProveedoresTXT): self.repo = repo
    def ejecutar(self, ordenar_por: str = "nombre"):
        if not self.repo.proveedores: print("No hay proveedores."); return
        proveedores = list(self.repo.proveedores.values())
        if ordenar_por == "nombre":
            proveedores = quicksort(proveedores, key=lambda p: p.nombre.lower())
        elif ordenar_por == "nit":
            proveedores = quicksort(proveedores, key=lambda p: p.nit)
        print("\nProveedores:")
        for p in proveedores: print(p.mostrar_info_proveedor())


class BuscarProveedor:
    def __init__(self, repo: ProveedoresTXT): self.repo = repo
    def por_nit(self):
        nit = input("NIT Proveedor: ").strip()
        res = self.repo.proveedores.get(nit)
        if res: print(res.mostrar_info_proveedor())
        else: print("No encontrado.")
    def por_nombre(self):
        nombre = input("Nombre exacto proveedor: ").strip().lower()
        resultados = busqueda_secuencial(list(self.repo.proveedores.values()), lambda p: p.nombre.lower() == nombre)
        if resultados:
            for p in resultados: print(p.mostrar_info_proveedor())
        else:
            print("Sin coincidencias.")


class RegistrarEmpleado:
    def __init__(self, repo: EmpleadosTXT): self.repo = repo
    def ejecutar(self):
        while True:
            ide = input("ID Empleado: ").strip()
            if not ide: print("Obligatorio.\n"); continue
            if ide in self.repo.empleados: print("Ya existe.\n"); continue
            break
        nombre = input("Nombre: ").strip()
        direccion = input("Dirección: ").strip()
        while True:
            tel = input("Teléfono: ").strip()
            if not tel.isdigit(): print("Sólo números.\n"); continue
            break
        correo = input("Correo: ").strip()
        puesto = input("Puesto: ").strip()
        self.repo.empleados[ide] = Empleado(ide, nombre, direccion, tel, correo, puesto); self.repo.guardar()
        print("\nEmpleado registrado.\n", self.repo.empleados[ide], "\n")


class ActualizarEmpleado:
    def __init__(self, repo: EmpleadosTXT): self.repo = repo
    def ejecutar(self):
        if not self.repo.empleados: print("No hay empleados."); return
        ide = input("ID a actualizar: ").strip()
        if ide not in self.repo.empleados: print("No existe."); return
        e = self.repo.empleados[ide]; print(e)
        nombre = input(f"Nuevo nombre [{e.nombre}]: ").strip() or e.nombre
        direccion = input(f"Nueva dirección [{e.direccion}]: ").strip() or e.direccion
        while True:
            txt = input(f"Nuevo teléfono [{e.telefono}]: ").strip()
            if not txt: tel = e.telefono; break
            if not txt.isdigit(): print("Sólo números.\n"); continue
            tel = txt; break
        correo = input(f"Nuevo correo [{e.correo}]: ").strip() or e.correo
        puesto = input(f"Nuevo puesto [{e.puesto}]: ").strip() or e.puesto
        e.nombre, e.direccion, e.telefono, e.correo, e.puesto = nombre, direccion, tel, correo, puesto
        self.repo.guardar()
        print("\nEmpleado actualizado.\n", e, "\n")


class EliminarEmpleado:
    def __init__(self, repo: EmpleadosTXT, ventas_repo: VentasTXT, compras_repo: ComprasTXT):
        self.repo = repo; self.ventas_repo = ventas_repo; self.compras_repo = compras_repo
    def ejecutar(self):
        if not self.repo.empleados: print("No hay empleados."); return
        ide = input("ID a eliminar: ").strip()
        if ide not in self.repo.empleados: print("No existe."); return
        usados_v = [v.id_venta for v in self.ventas_repo.ventas.values() if v.id_empleado == ide]
        usados_c = [c.id_compra for c in self.compras_repo.compras.values() if c.id_empleado == ide]
        if usados_v or usados_c:
            print(f"No se puede eliminar. Usado en {len(usados_v)} venta(s) y {len(usados_c)} compra(s).")
            return
        print(self.repo.empleados[ide])
        if input("¿Eliminar? (S/N): ").strip().upper()!="S": print("Cancelado."); return
        elim = self.repo.empleados.pop(ide); self.repo.guardar()
        print("\nEmpleado eliminado.\n", elim, "\n")


class ListarEmpleados:
    def __init__(self, repo: EmpleadosTXT): self.repo = repo
    def ejecutar(self, ordenar_por: str = "nombre"):
        if not self.repo.empleados: print("No hay empleados."); return
        empleados = list(self.repo.empleados.values())
        if ordenar_por == "nombre":
            empleados = quicksort(empleados, key=lambda e: e.nombre.lower())
        elif ordenar_por == "id":
            empleados = quicksort(empleados, key=lambda e: e.id_empleado)
        print("\nEmpleados:")
        for e in empleados: print(e)


class BuscarEmpleado:
    def __init__(self, repo: EmpleadosTXT): self.repo = repo
    def por_id(self):
        ide = input("ID Empleado: ").strip()
        res = self.repo.empleados.get(ide)
        if res: print(res)
        else: print("No encontrado.")
    def por_nombre(self):
        nombre = input("Nombre exacto: ").strip().lower()
        resultados = busqueda_secuencial(list(self.repo.empleados.values()), lambda e: e.nombre.lower() == nombre)
        if resultados:
            for e in resultados: print(e)
        else:
            print("Sin coincidencias.")


class RegistrarVenta:
    def __init__(self, ventas_repo: VentasTXT, clientes_repo: ClientesTXT, empleados_repo: EmpleadosTXT):
        self.ventas_repo = ventas_repo; self.clientes_repo = clientes_repo; self.empleados_repo = empleados_repo
    def ejecutar(self):
        while True:
            idv = input("ID Venta: ").strip()
            if not idv: print("Obligatorio.\n"); continue
            if idv in self.ventas_repo.ventas: print("Ya existe.\n"); continue
            break
        fecha = input("Fecha (Dia-Mes-Año): ").strip()
        ide = input("ID Empleado: ").strip()
        if ide not in self.empleados_repo.empleados: print("Empleado no existe."); return
        nit = input("NIT Cliente: ").strip()
        if nit not in self.clientes_repo.clientes: print("Cliente no existe."); return
        self.ventas_repo.ventas[idv] = Venta(idv, fecha, ide, nit, 0.0)
        self.ventas_repo.guardar()
        print("\nVenta registrada (sin detalle). Agregue detalles para sumar total.\n", self.ventas_repo.ventas[idv], "\n")


class ListarVentas:
    def __init__(self, repo: VentasTXT): self.repo = repo
    def ejecutar(self):
        if not self.repo.ventas: print("No hay ventas."); return
        print("\nVentas:"); [print(v) for v in quicksort(list(self.repo.ventas.values()), key=lambda v: v.id_venta)]


class RegistrarCompra:
    def __init__(self, compras_repo: ComprasTXT, proveedores_repo: ProveedoresTXT, empleados_repo: EmpleadosTXT):
        self.compras_repo = compras_repo; self.proveedores_repo = proveedores_repo; self.empleados_repo = empleados_repo
    def ejecutar(self):
        while True:
            idc = input("ID Compra: ").strip()
            if not idc: print("Obligatorio.\n"); continue
            if idc in self.compras_repo.compras: print("Ya existe.\n"); continue
            break
        fecha = input("Fecha (Dia-Mes-Año): ").strip()
        ide = input("ID Empleado: ").strip()
        if ide not in self.empleados_repo.empleados: print("Empleado no existe."); return
        nitp = input("NIT Proveedor: ").strip()
        if nitp not in self.proveedores_repo.proveedores: print("Proveedor no existe."); return
        self.compras_repo.compras[idc] = Compra(idc, fecha, ide, nitp, 0.0)
        self.compras_repo.guardar()
        print("\nCompra registrada (sin detalle). Agregue detalles para sumar total.\n", self.compras_repo.compras[idc], "\n")


class ListarCompras:
    def __init__(self, repo: ComprasTXT): self.repo = repo
    def ejecutar(self):
        if not self.repo.compras: print("No hay compras."); return
        print("\nCompras:"); [print(c) for c in quicksort(list(self.repo.compras.values()), key=lambda c: c.id_compra)]


class RegistrarDetalleVenta:
    def __init__(self, det_repo: DetalleVentasTXT, ventas_repo: VentasTXT, productos_repo: ProductosTXT, kardex_repo: KardexTXT):
        self.det_repo = det_repo; self.ventas_repo = ventas_repo; self.productos_repo = productos_repo; self.kardex_repo = kardex_repo
    def ejecutar(self):
        while True:
            idd = input("ID Detalle Venta: ").strip()
            if not idd: print("Obligatorio.\n"); continue
            if idd in self.det_repo.detalles: print("Ya existe.\n"); continue
            break
        idv = input("ID Venta: ").strip()
        if idv not in self.ventas_repo.ventas: print("Venta no existe."); return
        idp = input("ID Producto: ").strip()
        if idp not in self.productos_repo.productos: print("Producto no existe."); return
        while True:
            txt = input("Cantidad: ").strip()
            try:
                cantidad = int(txt)
                if cantidad <= 0: print("Debe ser > 0.\n"); continue
                break
            except: print("Entero inválido.\n")
        prod = self.productos_repo.productos[idp]
        if prod.stock < cantidad:
            print(f"Stock insuficiente. Disponible: {prod.stock}")
            return
        subtotal = cantidad * prod.precio
        nuevo_stock = prod.stock - cantidad
        # actualizar producto
        prod.stock = nuevo_stock
        prod.total_ventas += cantidad
        self.productos_repo.guardar()
        # guardar detalle
        self.det_repo.detalles[idd] = DetalleVenta(idd, idv, cantidad, idp, subtotal, nuevo_stock)
        self.det_repo.guardar()
        # recalcular total de venta
        total = sum(d.subtotal for d in self.det_repo.de_venta(idv))
        self.ventas_repo.ventas[idv].total = total
        self.ventas_repo.guardar()
        # [NUEVO] registrar KÁRDEX
        venta = self.ventas_repo.ventas[idv]
        id_mov = f"KV-{idd}"
        self.kardex_repo.movimientos[id_mov] = MovimientoInventario(
            id_mov=id_mov, fecha=venta.fecha_venta, tipo="VENTA", id_ref=idv, id_producto=idp,
            entrada=0, salida=cantidad, stock_resultante=nuevo_stock,
            costo_unitario=0.0, precio_unitario=prod.precio
        )
        self.kardex_repo.guardar()
        print("\nDetalle de venta registrado.")
        print(self.det_repo.detalles[idd].mostrar_info_det_venta())
        print("Nuevo total de la venta:", f"{total:.2f}", "\n")


class ListarDetalleVentaPorVenta:
    def __init__(self, det_repo: DetalleVentasTXT, ventas_repo: VentasTXT):
        self.det_repo = det_repo; self.ventas_repo = ventas_repo
    def ejecutar(self):
        idv = input("ID Venta: ").strip()
        if idv not in self.ventas_repo.ventas: print("Venta no existe."); return
        detalles = self.det_repo.de_venta(idv)
        if not detalles: print("Sin detalles."); return
        print(f"\nDetalles de Venta {idv}:")
        for d in detalles: print(d.mostrar_info_det_venta())
        print("Total:", f"{self.ventas_repo.ventas[idv].total:.2f}")


class RegistrarDetalleCompra:
    def __init__(self, det_repo: DetalleComprasTXT, compras_repo: ComprasTXT, productos_repo: ProductosTXT, kardex_repo: KardexTXT):
        self.det_repo = det_repo; self.compras_repo = compras_repo; self.productos_repo = productos_repo; self.kardex_repo = kardex_repo
    def ejecutar(self):
        while True:
            idd = input("ID Detalle Compra: ").strip()
            if not idd: print("Obligatorio.\n"); continue
            if idd in self.det_repo.detalles: print("Ya existe.\n"); continue
            break
        idc = input("ID Compra: ").strip()
        if idc not in self.compras_repo.compras: print("Compra no existe."); return
        idp = input("ID Producto: ").strip()
        if idp not in self.productos_repo.productos: print("Producto no existe."); return
        while True:
            txt = input("Cantidad: ").strip()
            try:
                cantidad = int(txt)
                if cantidad <= 0: print("Debe ser > 0.\n"); continue
                break
            except: print("Entero inválido.\n")
        while True:
            txt = input("Costo unitario: ").strip()
            try:
                costo = float(txt)
                if costo < 0: print("No negativo.\n"); continue
                break
            except: print("Número inválido.\n")
        subtotal = cantidad * costo
        fecha_caducidad = input("Fecha de caducidad (dia-me-Año) (opcional): ").strip()
        # actualizar producto
        prod = self.productos_repo.productos[idp]
        prod.stock += cantidad
        prod.total_compras += cantidad
        self.productos_repo.guardar()
        nuevo_stock = prod.stock
        # guardar detalle
        self.det_repo.detalles[idd] = DetalleCompra(idd, idc, cantidad, idp, subtotal, fecha_caducidad)
        self.det_repo.guardar()
        # recalcular total de compra
        total = sum(d.subtotal for d in self.det_repo.de_compra(idc))
        self.compras_repo.compras[idc].total = total
        self.compras_repo.guardar()
        # [NUEVO] registrar KÁRDEX
        compra = self.compras_repo.compras[idc]
        id_mov = f"KC-{idd}"
        self.kardex_repo.movimientos[id_mov] = MovimientoInventario(
            id_mov=id_mov, fecha=compra.fecha_ingreso, tipo="COMPRA", id_ref=idc, id_producto=idp,
            entrada=cantidad, salida=0, stock_resultante=nuevo_stock,
            costo_unitario=costo, precio_unitario=0.0
        )
        self.kardex_repo.guardar()
        print("\nDetalle de compra registrado.")
        print(self.det_repo.detalles[idd].mostrar_info_det_compra())
        print("Nuevo total de la compra:", f"{total:.2f}", "\n")


class ListarDetalleCompraPorCompra:
    def __init__(self, det_repo: DetalleComprasTXT, compras_repo: ComprasTXT):
        self.det_repo = det_repo; self.compras_repo = compras_repo
    def ejecutar(self):
        idc = input("ID Compra: ").strip()
        if idc not in self.compras_repo.compras: print("Compra no existe."); return
        detalles = self.det_repo.de_compra(idc)
        if not detalles: print("Sin detalles."); return
        print(f"\nDetalles de Compra {idc}:")
        for d in detalles: print(d.mostrar_info_det_compra())
        print("Total:", f"{self.compras_repo.compras[idc].total:.2f}")


class VerKardexProducto:
    def __init__(self, kardex_repo: KardexTXT, productos_repo: ProductosTXT):
        self.kardex_repo = kardex_repo; self.productos_repo = productos_repo
    def ejecutar(self):
        idp = input("ID Producto: ").strip()
        if idp not in self.productos_repo.productos:
            print("Producto no existe."); return
        movimientos = self.kardex_repo.de_producto(idp)
        if not movimientos:
            print("Sin movimientos para este producto."); return
        print(f"\nKÁRDEX de producto {idp}:")
        # ordenar por id_mov para mantener consistencia
        for m in quicksort(movimientos, key=lambda x: x.id_mov):
            print(m)


class ListarKardex:
    def __init__(self, kardex_repo: KardexTXT): self.kardex_repo = kardex_repo
    def ejecutar(self):
        if not self.kardex_repo.movimientos:
            print("Sin movimientos en kárdex."); return
        print("\nTodos los movimientos de KÁRDEX:")
        for m in quicksort(list(self.kardex_repo.movimientos.values()), key=lambda x: x.id_mov):
            print(m)

def _pausa():
    input("\nPresione Enter para continuar...")

class Menus:
    def __init__(
        self,
        cat_repo, prod_repo,
        cli_repo, prov_repo, emp_repo,
        ven_repo, com_repo,
        detv_repo, detc_repo,
        kardex_repo
    ):
        self.cat_repo = cat_repo
        self.prod_repo = prod_repo
        self.cli_repo = cli_repo
        self.prov_repo = prov_repo
        self.emp_repo = emp_repo
        self.ven_repo = ven_repo
        self.com_repo = com_repo
        self.detv_repo = detv_repo
        self.detc_repo = detc_repo
        self.kardex_repo = kardex_repo

    def _leer_op(self, prompt, opciones_validas):
        op = input(prompt).strip()
        if op not in opciones_validas:
            print("Opción inválida.")
            return None
        return op

    def principal(self):
        while True:
            print("\n===== MENÚ PRINCIPAL =====")
            print("1. (Categorías / Productos)")
            print("2. (Clientes / Proveedores / Empleados)")
            print("3. Compras")
            print("4. Ventas")
            print("5. Detalles (Ventas / Compras)")
            print("6. Búsquedas")
            print("7. Kárdex")
            print("0. Salir")

            op = self._leer_op("Opción: ", {"0","1","2","3","4","5","6","7"})
            if op is None: continue

            if op == "1": self.menu_prod_cat()
            elif op == "2": self.menu_personas()
            elif op == "3": self.menu_compras()
            elif op == "4": self.menu_ventas()
            elif op == "5": self.menu_detalles()
            elif op == "6": self.menu_busquedas()
            elif op == "7": self.menu_kardex()
            elif op == "0":
                print("¡Hasta luego!")
                break

    def menu_prod_cat(self):
        while True:
            print("\n--- Productos / Categorías ---")
            print("1. Productos")
            print("2. Categorías")
            print("0. Volver")
            op = self._leer_op("Opción: ", {"0","1","2"})
            if op is None: continue
            if op == "1": self.menu_productos()
            elif op == "2": self.menu_categorias()
            elif op == "0": return

    def menu_productos(self):
        while True:
            print("\n[Productos]")
            print("1. Registrar producto")
            print("2. Listar productos")
            print("3. Actualizar producto")
            print("4. Eliminar producto (bloquea si tiene detalles/kárdex)")
            print("0. Volver")
            op = self._leer_op("Opción: ", {"0","1","2","3","4"})
            if op is None: continue

            if op == "1":
                RegistrarProducto(self.prod_repo, self.cat_repo.categorias).ejecutar(); _pausa()
            elif op == "2":
                ListarProductos(self.prod_repo).ejecutar(); _pausa()
            elif op == "3":
                ActualizarProducto(self.prod_repo, self.cat_repo.categorias).ejecutar(); _pausa()
            elif op == "4":
                EliminarProducto(self.prod_repo, self.detv_repo, self.detc_repo, self.kardex_repo).ejecutar(); _pausa()
            elif op == "0":
                return

    def menu_categorias(self):
        while True:
            print("\n[Categorías]")
            print("1. Registrar categoría")
            print("2. Listar categorías")
            print("3. Actualizar categoría")
            print("4. Eliminar categoría")
            print("0. Volver")
            op = self._leer_op("Opción: ", {"0","1","2","3","4"})
            if op is None: continue

            if op == "1":
                RegistrarCategorias(self.cat_repo).ejecutar(); _pausa()
            elif op == "2":
                ListarCategorias(self.cat_repo).ejecutar(); _pausa()
            elif op == "3":
                ActualizarCategoria(self.cat_repo).ejecutar(); _pausa()
            elif op == "4":
                EliminarCategoria(self.cat_repo, self.prod_repo).ejecutar(); _pausa()
            elif op == "0":
                return

    def menu_personas(self):
        while True:
            print("\n--- Personas ---")
            print("1. Clientes")
            print("2. Proveedores")
            print("3. Empleados")
            print("0. Volver")
            op = self._leer_op("Opción: ", {"0","1","2","3"})
            if op is None: continue
            if op == "1": self.menu_clientes()
            elif op == "2": self.menu_proveedores()
            elif op == "3": self.menu_empleados()
            elif op == "0": return

    def menu_clientes(self):
        while True:
            print("\n[Clientes]")
            print("1. Registrar cliente")
            print("2. Listar clientes (por nombre)")
            print("3. Actualizar cliente")
            print("4. Eliminar cliente (bloquea si tiene ventas)")
            print("5. Listar clientes (por NIT)")
            print("0. Volver")
            op = self._leer_op("Opción: ", {"0","1","2","3","4","5"})
            if op is None: continue

            if op == "1":
                RegistrarCliente(self.cli_repo).ejecutar(); _pausa()
            elif op == "2":
                ListarClientes(self.cli_repo).ejecutar("nombre"); _pausa()
            elif op == "3":
                ActualizarCliente(self.cli_repo).ejecutar(); _pausa()
            elif op == "4":
                EliminarCliente(self.cli_repo, self.ven_repo).ejecutar(); _pausa()
            elif op == "5":
                ListarClientes(self.cli_repo).ejecutar("nit"); _pausa()
            elif op == "0":
                return

    def menu_proveedores(self):
        while True:
            print("\n[Proveedores]")
            print("1. Registrar proveedor")
            print("2. Listar proveedores (por nombre)")
            print("3. Actualizar proveedor")
            print("4. Eliminar proveedor (bloquea si tiene compras)")
            print("5. Listar proveedores (por NIT)")
            print("0. Volver")
            op = self._leer_op("Opción: ", {"0","1","2","3","4","5"})
            if op is None: continue

            if op == "1":
                RegistrarProveedor(self.prov_repo).ejecutar(); _pausa()
            elif op == "2":
                ListarProveedores(self.prov_repo).ejecutar("nombre"); _pausa()
            elif op == "3":
                ActualizarProveedor(self.prov_repo).ejecutar(); _pausa()
            elif op == "4":
                EliminarProveedor(self.prov_repo, self.com_repo).ejecutar(); _pausa()
            elif op == "5":
                ListarProveedores(self.prov_repo).ejecutar("nit"); _pausa()
            elif op == "0":
                return

    def menu_empleados(self):
        while True:
            print("\n[Empleados]")
            print("1. Registrar empleado")
            print("2. Listar empleados (por nombre)")
            print("3. Actualizar empleado")
            print("4. Eliminar empleado (bloquea si tiene ventas/compras)")
            print("5. Listar empleados (por ID)")
            print("0. Volver")
            op = self._leer_op("Opción: ", {"0","1","2","3","4","5"})
            if op is None: continue

            if op == "1":
                RegistrarEmpleado(self.emp_repo).ejecutar(); _pausa()
            elif op == "2":
                ListarEmpleados(self.emp_repo).ejecutar("nombre"); _pausa()
            elif op == "3":
                ActualizarEmpleado(self.emp_repo).ejecutar(); _pausa()
            elif op == "4":
                EliminarEmpleado(self.emp_repo, self.ven_repo, self.com_repo).ejecutar(); _pausa()
            elif op == "5":
                ListarEmpleados(self.emp_repo).ejecutar("id"); _pausa()
            elif op == "0":
                return


    def menu_ventas(self):
        while True:
            print("\n[Ventas]")
            print("1. Registrar venta (encabezado)")
            print("2. Listar ventas")
            print("0. Volver")
            op = self._leer_op("Opción: ", {"0","1","2"})
            if op is None: continue

            if op == "1":
                RegistrarVenta(self.ven_repo, self.cli_repo, self.emp_repo).ejecutar(); _pausa()
            elif op == "2":
                ListarVentas(self.ven_repo).ejecutar(); _pausa()
            elif op == "0":
                return

    def menu_compras(self):
        while True:
            print("\n[Compras]")
            print("1. Registrar compra (encabezado)")
            print("2. Listar compras")
            print("0. Volver")
            op = self._leer_op("Opción: ", {"0","1","2"})
            if op is None: continue

            if op == "1":
                RegistrarCompra(self.com_repo, self.prov_repo, self.emp_repo).ejecutar(); _pausa()
            elif op == "2":
                ListarCompras(self.com_repo).ejecutar(); _pausa()
            elif op == "0":
                return

    def menu_detalles(self):
        while True:
            print("\n[Detalles de Ventas/Compras]")
            print("1. Registrar DETALLE de VENTA (ajusta stock + kárdex)")
            print("2. Listar DETALLES de una VENTA")
            print("3. Registrar DETALLE de COMPRA (ajusta stock + kárdex)")
            print("4. Listar DETALLES de una COMPRA")
            print("0. Volver")
            op = self._leer_op("Opción: ", {"0","1","2","3","4"})
            if op is None: continue

            if op == "1":
                RegistrarDetalleVenta(self.detv_repo, self.ven_repo, self.prod_repo, self.kardex_repo).ejecutar(); _pausa()
            elif op == "2":
                ListarDetalleVentaPorVenta(self.detv_repo, self.ven_repo).ejecutar(); _pausa()
            elif op == "3":
                RegistrarDetalleCompra(self.detc_repo, self.com_repo, self.prod_repo, self.kardex_repo).ejecutar(); _pausa()
            elif op == "4":
                ListarDetalleCompraPorCompra(self.detc_repo, self.com_repo).ejecutar(); _pausa()
            elif op == "0":
                return

    def menu_busquedas(self):
        while True:
            print("\n[Búsquedas]")
            print("1. Buscar cliente (NIT)")
            print("2. Buscar cliente (Nombre)")
            print("3. Buscar proveedor (NIT)")
            print("4. Buscar proveedor (Nombre)")
            print("5. Buscar empleado (ID)")
            print("6. Buscar empleado (Nombre)")
            print("0. Volver")
            op = self._leer_op("Opción: ", {"0","1","2","3","4","5","6"})
            if op is None: continue

            if op == "1": BuscarCliente(self.cli_repo).por_nit(); _pausa()
            elif op == "2": BuscarCliente(self.cli_repo).por_nombre(); _pausa()
            elif op == "3": BuscarProveedor(self.prov_repo).por_nit(); _pausa()
            elif op == "4": BuscarProveedor(self.prov_repo).por_nombre(); _pausa()
            elif op == "5": BuscarEmpleado(self.emp_repo).por_id(); _pausa()
            elif op == "6": BuscarEmpleado(self.emp_repo).por_nombre(); _pausa()
            elif op == "0": return

    def menu_kardex(self):
        while True:
            print("\n[Kárdex]")
            print("1. Ver KÁRDEX de un producto")
            print("2. Listar TODOS los movimientos de KÁRDEX")
            print("0. Volver")
            op = self._leer_op("Opción: ", {"0","1","2"})
            if op is None: continue

            if op == "1": VerKardexProducto(self.kardex_repo, self.prod_repo).ejecutar(); _pausa()
            elif op == "2": ListarKardex(self.kardex_repo).ejecutar(); _pausa()
            elif op == "0": return


def main():

    cat_repo = CategoriasTXT();      cat_repo.cargar()
    prod_repo = ProductosTXT();      prod_repo.cargar()
    cli_repo  = ClientesTXT();       cli_repo.cargar()
    prov_repo = ProveedoresTXT();    prov_repo.cargar()
    emp_repo  = EmpleadosTXT();      emp_repo.cargar()
    ven_repo  = VentasTXT();         ven_repo.cargar()
    com_repo  = ComprasTXT();        com_repo.cargar()
    detv_repo = DetalleVentasTXT();  detv_repo.cargar()
    detc_repo = DetalleComprasTXT(); detc_repo.cargar()
    kardex_repo = KardexTXT();       kardex_repo.cargar()

    Menus(
        cat_repo, prod_repo,
        cli_repo, prov_repo, emp_repo,
        ven_repo, com_repo,
        detv_repo, detc_repo,
        kardex_repo
    ).principal()

if __name__ == "__main__":
    main()
