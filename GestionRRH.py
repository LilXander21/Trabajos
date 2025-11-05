"""
Sistema de Gestión de Recursos
"""

# Aseguramos que la salida estándar use UTF-8 para evitar errores de codificación
# en consolas Windows que usan cp1252 por defecto (previene UnicodeEncodeError
# al imprimir caracteres como emojis, BOMs u otros símbolos Unicode).
import sys
try:
    # Python 3.7+ tiene reconfigure
    sys.stdout.reconfigure(encoding='utf-8')
except AttributeError:
    # Fallback para versiones anteriores
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

class Recurso:
 
  
    # Contador compartido por todas las instancias 
    contador_recursos = 0

    def __init__(self, id, nombre, valor):
        self.id = id
        self.nombre = nombre
        self.valor = valor
        # se crea un recurso sumamos 1 al contador
        Recurso.contador_recursos += 1

    def mostrar_info(self):
        """Retorna la info básica"""
        return f"ID: {self.id}, Nombre: {self.nombre}, Valor: ${self.valor:,.2f}"

    def actualizar_valor(self, nuevo_valor):
       
        if nuevo_valor < 0:
            print("Error: El valor no puede ser negativo")
            return
        self.valor = nuevo_valor
        print(f"Valor actualizado a ${nuevo_valor:,.2f}")

    @staticmethod
    def calcular_depreciacion(valor, años, tasa=0.1):
     
        if años < 0:
            return valor
        return valor * (1 - tasa) ** años

    @staticmethod
    def obtener_total_recursos():
    
        return Recurso.contador_recursos


class Equipo(Recurso):


    def __init__(self, id, nombre, valor, marca):
     
        super().__init__(id, nombre, valor)
        self.marca = marca  

    def mostrar_info(self):
     
        return f"{super().mostrar_info()}, Marca: {self.marca}"

    def realizar_mantenimiento(self):
    
        return f"Mantenimiento realizado en {self.nombre} ({self.marca})"


class Vehiculo(Recurso):
    """
    Se cambia el tipo "modelo" en lugar de "marca", pero se repite el proceso
    """
    
    def __init__(self, id, nombre, valor, modelo):
        super().__init__(id, nombre, valor)
        self.modelo = modelo

    def mostrar_info(self):
        
        return f"{super().mostrar_info()}, Modelo: {self.modelo}"

    def registrar_kilometraje(self, km):
        
        return f"Kilometraje registrado para {self.nombre}: {km} km"


class Propiedad(Recurso):
    """
    Agrega el atributo 'ubicacion' que es crucial para propiedades.
    """
    
    def __init__(self, id, nombre, valor, ubicacion):
        super().__init__(id, nombre, valor)
        self.ubicacion = ubicacion

    def mostrar_info(self):
    
        return f"{super().mostrar_info()}, Ubicación: {self.ubicacion}"

    def calcular_impuesto(self, tasa=0.02):
       
        return self.valor * tasa


class Inventario:

    def __init__(self):
        # Lista vacía que irá llenándose con recursos
        self.lista_recursos = []

    def agregar_recurso(self, recurso):
        """Agrega un nuevo recurso a la lista"""
        if not isinstance(recurso, Recurso):
            print("Error: Solo se pueden agregar objetos de tipo Recurso")
            return
        self.lista_recursos.append(recurso)
        print(f"✓ Recurso '{recurso.nombre}' agregado exitosamente")

    def eliminar_recurso(self, id):
        """Elimina un recurso buscándolo por ID"""
        longitud_inicial = len(self.lista_recursos)
      
        self.lista_recursos = [r for r in self.lista_recursos if r.id != id]
        
        # Verificamos si se eliminó algo
        if len(self.lista_recursos) < longitud_inicial:
            print(f"✓ Recurso con ID {id} eliminado exitosamente")
        else:
            print(f"✗ No se encontró recurso con ID {id}")

    def buscar_recurso(self, id):
        """Busca y retorna un recurso específico por su ID"""
        for recurso in self.lista_recursos:
            if recurso.id == id:
                return recurso
        return None  # Si no lo encuentra

    def listar_recursos(self):

        if not self.lista_recursos:
            print("El inventario está vacío")
            return
        
        print("\n--- Lista de Recursos ---")
        for recurso in self.lista_recursos:
            print(f"  • {recurso.mostrar_info()}")

    def calcular_valor_total(self):
        
        return sum(recurso.valor for recurso in self.lista_recursos)

    def mostrar_resumen(self):
        """Muestra un reporte completo con estadísticas del inventario"""
        print("\n" + "="*60)
        print("           RESUMEN DEL INVENTARIO")
        print("="*60)
        print(f" Total de recursos: {len(self.lista_recursos)}")
        print(f" Valor total: ${self.calcular_valor_total():,.2f}")
        
        equipos = sum(1 for r in self.lista_recursos if isinstance(r, Equipo))
        vehiculos = sum(1 for r in self.lista_recursos if isinstance(r, Vehiculo))
        propiedades = sum(1 for r in self.lista_recursos if isinstance(r, Propiedad))
        
        print(f"\n Equipos: {equipos}")
        print(f"Vehículos: {vehiculos}")
        print(f"Propiedades: {propiedades}")
        
        self.listar_recursos()
        print("="*60)

    def filtrar_por_tipo(self, tipo_clase):
        """
        Retorna solo los recursos de un tipo específico.
        """
        return [r for r in self.lista_recursos if isinstance(r, tipo_clase)]


# ============================================================================
# Aquí demostramos todos los conceptos: herencia, polimorfismo, composición y métodos estáticos
# ============================================================================

if __name__ == "__main__":
    print("\n" + "="*60)
    print("   SISTEMA DE GESTIÓN DE RECURSOS EMPRESARIALES")
    print("="*60)
    
    # Creamos instancias de cada tipo de recurso
    print("\n1️ CREANDO RECURSOS...")
    equipo1 = Equipo(1, "Laptop Dell XPS", 1500, "Dell")
    equipo2 = Equipo(2, "Impresora HP", 500, "HP")
    vehiculo1 = Vehiculo(3, "Camioneta de Reparto", 25000, "Toyota Hilux 2023")
    vehiculo2 = Vehiculo(4, "Auto Ejecutivo", 18000, "Honda Accord 2022")
    propiedad1 = Propiedad(5, "Oficina Central", 500000, "Av. Principal #123, Centro")
    propiedad2 = Propiedad(6, "Bodega Norte", 200000, "Zona Industrial, Sector B")
    
    # Creamos el inventario y agregamos todos los recursos

    print("\n2️ AGREGANDO RECURSOS AL INVENTARIO...")
    inventario = Inventario()
    inventario.agregar_recurso(equipo1)
    inventario.agregar_recurso(equipo2)
    inventario.agregar_recurso(vehiculo1)
    inventario.agregar_recurso(vehiculo2)
    inventario.agregar_recurso(propiedad1)
    inventario.agregar_recurso(propiedad2)
    
    # Mostramos el resumen 
    print("\n3️ RESUMEN DEL INVENTARIO:")
    inventario.mostrar_resumen()
    
    # Aquí demostramos que cada clase tiene sus métodos específicos
    print("\n4️ DEMOSTRANDO MÉTODOS ESPECÍFICOS DE CADA CLASE:")
    print(f"  • {equipo1.realizar_mantenimiento()}")
    print(f"  • {vehiculo1.registrar_kilometraje(45000)}")
    print(f"  • Impuesto de {propiedad1.nombre}: ${propiedad1.calcular_impuesto():,.2f}")
    
   
    print("\n5️ CALCULANDO DEPRECIACIÓN (Método Estático):")
    valor_original = 25000
    años = 3
    valor_depreciado = Recurso.calcular_depreciacion(valor_original, años)
    print(f"  • Valor original: ${valor_original:,.2f}")
    print(f"  • Después de {años} años: ${valor_depreciado:,.2f}")
    print(f"  • Depreciación: ${valor_original - valor_depreciado:,.2f}")
    
 
    print("\n6️ CONTADOR DE RECURSOS (Atributo Estático):")
    print(f"  • Total de recursos creados en el sistema: {Recurso.obtener_total_recursos()}")
  
    print("\n7️ ACTUALIZANDO VALOR DE UN RECURSO:")
    print(f"  • Valor actual de '{equipo1.nombre}': ${equipo1.valor:,.2f}")
    equipo1.actualizar_valor(1200)
    
 
    print("\n8️ ELIMINANDO UN RECURSO:")
    inventario.eliminar_recurso(2)
    
    
    print("\n9️ BUSCANDO UN RECURSO ESPECÍFICO:")
    recurso_encontrado = inventario.buscar_recurso(3)
    if recurso_encontrado:
        print(f"  ✓ Encontrado: {recurso_encontrado.mostrar_info()}")
    
    
    print("\n10 FILTRANDO RECURSOS POR TIPO:")
    vehiculos = inventario.filtrar_por_tipo(Vehiculo)
    print(f"  • Se encontraron {len(vehiculos)} vehículos:")
    for v in vehiculos:
        print(f"    - {v.nombre}")
    
    # Mostramos el resumen final después de todas las operaciones
    print("\n" + "="*60)
    print("           RESUMEN FINAL")
    print("="*60)
    inventario.mostrar_resumen()

    print("\nSistema funcionando correctamente")
    print("="*60)