import numpy as np
from scipy import io
import os


def cargar_mat(archivo: str = "tarea5.mat"):
    if not os.path.isfile(archivo):
        raise ValueError(f"No hay ningún archivo {archivo}")
    mat_dict = io.loadmat(archivo)
    mat_array = np.asarray(mat_dict["example"], dtype=np.float64)
    return mat_array


if __name__ == "__main__":
    vol = cargar_mat()
    print(vol.shape)
