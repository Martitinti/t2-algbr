from pathlib import Path
from PIL import Image

# Carpeta actual donde se ejecuta el script
carpeta_actual = Path.cwd()

# Carpeta de salida
carpeta_salida = carpeta_actual / "imagenes_bn"
carpeta_salida.mkdir(exist_ok=True)

# Extensiones de imagen permitidas
extensiones = [".jpg", ".jpeg", ".png", ".bmp", ".webp"]

for archivo in carpeta_actual.iterdir():
    if archivo.suffix.lower() in extensiones:
        try:
            imagen = Image.open(archivo)

            # Convertir a blanco y negro / escala de grises
            imagen_bn = imagen.convert("L")

            # Guardar imagen convertida
            salida = carpeta_salida / archivo.name
            imagen_bn.save(salida)

            print(f"Convertida: {archivo.name}")

        except Exception as e:
            print(f"Error con {archivo.name}: {e}")

print("Proceso terminado.")