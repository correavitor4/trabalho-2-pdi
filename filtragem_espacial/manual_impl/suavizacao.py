import numpy as np

def suavizacao_mediana(image: np.array, kernel_size: int = 3) -> np.array:
    """
    Aplica suavização mediana a uma imagem.

    :param image: Imagem de entrada (2D numpy array).
    :param kernel_size: Tamanho do kernel (deve ser um número ímpar).
    :return: Imagem suavizada.
    """


    if kernel_size % 2 == 0:
        raise ValueError("O tamanho do kernel deve ser um número ímpar.")
    
    border_limit = kernel_size // 2

    image_height, image_width = image.shape

    res = np.zeros_like(image, dtype=image.dtype)

    for i in range(border_limit, image_height - border_limit):
        for j in range(border_limit, image_width - border_limit):
            # Extrai a região do kernel
            kernel_region = image[i - border_limit:i + border_limit + 1, j - border_limit:j + border_limit + 1]
            # Calcula a mediana e atribui ao pixel correspondente
            res[i, j] = np.median(kernel_region)
    # Converte o resultado para o tipo original da imagem
    return res.astype(image.dtype)


