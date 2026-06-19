from PIL import Image
import numpy as np

def aplicar_filtro_suavizado(ruta_entrada, ruta_salida):
    try:
        # 1. Abrimos la imagen original y la convertimos en matriz numérica RGB
        imagen_original = Image.open(ruta_entrada).convert('RGB')
        matriz = np.array(imagen_original, dtype=float)
        alto, ancho, canales = matriz.shape
        
        # Creamos una matriz vacía (en negro) del mismo tamaño para el resultado
        matriz_suavizada = np.zeros((alto, ancho, canales), dtype=np.uint8)
        
        print("Aplicando filtro de suavizado (Ventana 3x3)... Por favor espera.")
        
        # 2. Recorremos la imagen evitando los bordes extremos (rango de 1 a tamaño-1)
        # Esto se hace porque los píxeles del borde no tienen un bloque completo de 3x3 a su alrededor
        for y in range(1, alto - 1):
            for x in range(1, ancho - 1):
                for c in range(canales):
                    
                    # Extraemos la ventana vecina de 3x3 píxeles alrededor de (x, y)
                    ventana = matriz[y-1:y+2, x-1:x+2, c]
                    
                    # Calculamos el promedio matemático de los 9 píxeles de la ventana
                    promedio = np.mean(ventana)
                    
                    # Asignamos el valor promedio al píxel central en la nueva imagen
                    matriz_suavizada[y, x, c] = int(promedio)
                    
        # 3. Convertimos la matriz de vuelta a imagen y guardamos el resultado
        imagen_filtrada = Image.fromarray(matriz_suavizada)
        imagen_filtrada.save(ruta_salida)
        print(f"¡Filtro aplicado con éxito! Imagen guardada como: {ruta_salida}")
        
    except FileNotFoundError:
        print("Error: No se encontró el archivo 'texturas.jpg' en esta carpeta. Asegúrate de tener la foto ahí.")

# --- EJECUCIÓN DIRECTA DEL PROGRAMA ---
# Usaremos tu misma imagen 'texturas.jpg' para generar la versión suavizada
aplicar_filtro_suavizado("texturas.jpg", "antes_despues_suavizado.jpg")