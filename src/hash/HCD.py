import numpy as np
import cv2 as cv


def phash(image, low_freq_dct_size=8):

    image = image.astype(np.float32)
    dct = cv.dct(image)

    dct_low = dct[:low_freq_dct_size, :low_freq_dct_size]

    dct_flat = dct_low.flatten()
    dct_flat = dct_flat[1:] 

    median = np.median(dct_flat)
    hash_bits = dct_flat > median 

    return pack(hash_bits)

def pack(bits):
    hash_value = 0
    for bit in bits:
        hash_value = (hash_value << 1) | int(bit)
    return hash_value

def hamming_distance(hash1, hash2):
    return (hash1 ^ hash2).bit_count()

