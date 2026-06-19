from PIL import Image
import numpy as np

def clasificar_superficies(ruta_entrada, ruta_salida):
    try:
        # 1. Abrir la imagen y convertirla a una matriz numérica RGB
        imagen_original = Image.open(ruta_entrada).convert('RGB')
        matriz_pixeles = np.array(imagen_original, dtype=float)
        alto, ancho, canales = matriz_pixeles.shape
        
        # Matriz vacía para pintar nuestro "mapa de texturas"
        matriz_resultado = np.zeros((alto, ancho, 3), dtype=np.uint8)
        
        # 2. DEFINIR NUESTROS PATRONES DE REFERENCIA (Vectores RGB promedio)
        patrones = {
            'cesped':  np.array([45.0, 115.0, 45.0]),    # Verde opaco (pasto)
            'tierra':  np.array([120.0, 85.0, 55.0]),    # Marrón/café
            'cemento': np.array([180.0, 180.0, 180.0]),  # Gris claro
            'asfalto': np.array([60.0, 60.0, 65.0])      # Gris muy oscuro
        }
        
        # 3. COLORES DE MÁSCARA PARA EL INFORME (Pintado sólido)
        colores_mapa = {
            'cesped':  [0, 255, 0],     # Verde brillante
            'tierra':  [139, 69, 19],    # Café chocolate
            'cemento': [211, 211, 211],  # Gris claro
            'asfalto': [50, 50, 50]      # Gris oscuro
        }

        print("Procesando imagen píxel por píxel... Por favor espera.")

        # 4. RECORRER LA MATRIZ PÍXEL POR PÍXEL
        for y in range(alto):
            for x in range(ancho):
                rgb_actual = matriz_pixeles[y, x]
                nombre_mejor_textura = None
                distancia_minima = float('inf')
                
                # Comparación matemática usando Distancia Euclidiana directa en el píxel
                for nombre_textura, rgb_patron in patrones.items():
                    distancia = np.linalg.norm(rgb_actual - rgb_patron)
                    if distancia < distancia_minima:
                        distancia_minima = distancia
                        nombre_mejor_textura = nombre_textura
                
                # Pintar el píxel con el color asignado
                matriz_resultado[y, x] = colores_mapa[nombre_mejor_textura]

        # 5. Convertir la matriz de vuelta a imagen y guardarla
        imagen_classified = Image.fromarray(matriz_resultado)
        imagen_classified.save(ruta_salida)
        print(f"¡Proceso completado con éxito! Mapa guardado como: {ruta_salida}")
        
    except FileNotFoundError:
        print("Error: No se encontró el archivo 'texturas.jpg' en esta carpeta. Recuerda arrastrar una foto con ese nombre.")

# --- EJECUCIÓN DIRECTA DEL PROGRAMA ---
clasificar_superficies("texturas.jpg", "antes_despues_clasificacion.jpg")