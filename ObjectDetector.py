from PIL import Image
from collections import deque
import numpy as np
import random

class ObjectDetector:
    matrix:  np.ndarray
    object_quantity: int
    
    def __init__(self, file_name: str) -> None:
        self.matrix = self.get_matrix(file_name)
        self.object_quantity = 0       

    """Carga una imagen y la convierte en una matriz binaria (0 o 255)."""
    @staticmethod
    def get_matrix(file_name: str) -> np.array:
        file_path: str = f"imgs/{file_name}"
        img: Image.Image = Image.open(file_path).convert('L')

        arr: np.array = np.array(img)
        arr = (arr < 128).astype(np.uint8) * 255  # delete all gray, setting pixel either 0 or 255
        return arr

    """Recorre la matriz y detecta todos los objetos usando flood fill."""
    def detect_objects(self) -> None:
        pixel: int
        for row in range(len(self.matrix)):
            for col in range(len(self.matrix[row])):
                pixel = self.matrix[row][col]
                if (pixel != 0):
                    continue

                self.flood_fill(row, col)
                self.object_quantity += 1

    """Implementa el algoritmo de relleno por inundación para marcar un objeto detectado."""
    def flood_fill(self, row: int, col: int) -> None:
        # Mark as visited converting pixel to white
        color: int = int(random.randint(0, 255))
        self.matrix[row][col] = color

        rows: int; cols: int
        rows, cols = self.matrix.shape
        stack: deque = deque([(row, col)])

        offsets: list[tuple[int, int]] = [(-1,-1), (-1,0), (-1,1), (0,-1), (0,1), (1,-1), (1,0), (1,1)]
          
        while stack:
            r: int; c: int
            r, c = stack.pop()

            for dr, dc in offsets:
                nr: int; nc: int
                nr, nc = r + dr, c + dc

                if 0 <= nr < rows and 0 <= nc < cols and self.matrix[nr][nc] == 0:
                    self.matrix[nr][nc] = color  # mark as visited
                    stack.append((nr, nc))
    
    """Convierte la matriz procesada nuevamente en una imagen y la guarda."""
    def save_matrix_as_image(self, output_file: str) -> None:
        img: Image.Image = Image.fromarray(self.matrix.astype(np.uint8))
        img.save(output_file)
