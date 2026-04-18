import os
import sys
from pathlib import Path

def cleanup_directory(directory):
    """Elimina archivos temporales de un directorio."""
    deleted_count = 0
    error_count = 0
    total_size = 0
    
    # Verificar si el directorio existe
    if not os.path.exists(directory):
        print(f"ERROR|{directory}|Directory not found|0|0")
        return
    
    # Recorrer todos los archivos recursivamente
    for root, dirs, files in os.walk(directory):
        for filename in files:
            filepath = os.path.join(root, filename)
            try:
                # Obtener tamaño del archivo
                file_size = os.path.getsize(filepath)
                total_size += file_size
                
                # Eliminar archivo
                os.remove(filepath)
                deleted_count += 1
                
            except (PermissionError, OSError, FileNotFoundError) as e:
                error_count += 1
    
    # Convertir tamaño a MB
    size_mb = round(total_size / (1024 * 1024), 2)
    
    print(f"SUCCESS|{directory}|{deleted_count}|{error_count}|{size_mb}")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("ERROR|No directory provided|Usage: python cleanup.py <directory>|0|0")
        sys.exit(1)
    
    directory = sys.argv[1]
    cleanup_directory(directory)
