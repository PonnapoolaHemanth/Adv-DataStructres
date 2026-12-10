import numpy as np

tensor = np.array([

    [
        [1, 2, 3],
        [4, 5, 6]
    ],

    [
        [7, 8, 9],
        [10, 11, 12]
    ]

])

print(tensor)
print("Tensor Shape:", tensor.shape)
print(f"No: of dimensions: {tensor.ndim}")
print(f"Total no: of elements: {tensor.size}")
print(f"Data type: {tensor.dtype}")