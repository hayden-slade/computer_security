#!/usr/bin/env python3
# Homework2_DES.py
# Hayden Slade

# Construct the matrices for permutations
IP = [
    58, 50, 42, 34, 26, 18, 10, 2,
    60, 52, 44, 36, 28, 20, 12, 4,
    62, 54, 46, 38, 30, 22, 14, 6,
    64, 56, 48, 40, 32, 24, 16, 8,
    57, 49, 41, 33, 25, 17, 9, 1,
    59, 51, 43, 35, 27, 19, 11, 3,
    61, 53, 45, 37, 29, 21, 13, 5,
    63, 55, 47, 39, 31, 23, 15, 7,
]

IP_INV = [
    40, 8, 48, 16, 56, 24, 64, 32,
    39, 7, 47, 15, 55, 23, 63, 31,
    38, 6, 46, 14, 54, 22, 62, 30,
    37, 5, 45, 13, 53, 21, 61, 29,
    36, 4, 44, 12, 52, 20, 60, 28,
    35, 3, 43, 11, 51, 19, 59, 27,
    34, 2, 42, 10, 50, 18, 58, 26,
    33, 1, 41, 9, 49, 17, 57, 25,
]

E = [
    32, 1, 2, 3, 4, 5,
    4, 5, 6, 7, 8, 9,
    8, 9, 10, 11, 12, 13,
    12, 13, 14, 15, 16, 17,
    16, 17, 18, 19, 20, 21,
    20, 21, 22, 23, 24, 25,
    24, 25, 26, 27, 28, 29,
    28, 29, 30, 31, 32, 1,
]

P = [
    16, 7, 20, 21, 29, 12, 28, 17,
    1, 15, 23, 26, 5, 18, 31, 10,
    2, 8, 24, 14, 32, 27, 3, 9,
    19, 13, 30, 6, 22, 11, 4, 25,
]

PC1 = [
    57, 49, 41, 33, 25, 17, 9,
    1, 58, 50, 42, 34, 26, 18,
    10, 2, 59, 51, 43, 35, 27,
    19, 11, 3, 60, 52, 44, 36,
    63, 55, 47, 39, 31, 23, 15,
    7, 62, 54, 46, 38, 30, 22,
    14, 6, 61, 53, 45, 37, 29,
    21, 13, 5, 28, 20, 12, 4,
]

PC2 = [
    14, 17, 11, 24, 1, 5,
    3, 28, 15, 6, 21, 10,
    23, 19, 12, 4, 26, 8,
    16, 7, 27, 20, 13, 2,
    41, 52, 31, 37, 47, 55,
    30, 40, 51, 45, 33, 48,
    44, 49, 39, 56, 34, 53,
    46, 42, 50, 36, 29, 32,
]

# Initialize the shift array with round shift values
SHIFTS = [1, 1, 2, 2, 2, 2, 2, 2, 1, 2, 2, 2, 2, 2, 2, 1]

# Initialize the S Boxes for the f function
SBOXES = [
    [
        [14,4,13,1,2,15,11,8,3,10,6,12,5,9,0,7],
        [0,15,7,4,14,2,13,1,10,6,12,11,9,5,3,8],
        [4,1,14,8,13,6,2,11,15,12,9,7,3,10,5,0],
        [15,12,8,2,4,9,1,7,5,11,3,14,10,0,6,13],
    ],
    [
        [15,1,8,14,6,11,3,4,9,7,2,13,12,0,5,10],
        [3,13,4,7,15,2,8,14,12,0,1,10,6,9,11,5],
        [0,14,7,11,10,4,13,1,5,8,12,6,9,3,2,15],
        [13,8,10,1,3,15,4,2,11,6,7,12,0,5,14,9],
    ],
    [
        [10,0,9,14,6,3,15,5,1,13,12,7,11,4,2,8],
        [13,7,0,9,3,4,6,10,2,8,5,14,12,11,15,1],
        [13,6,4,9,8,15,3,0,11,1,2,12,5,10,14,7],
        [1,10,13,0,6,9,8,7,4,15,14,3,11,5,2,12],
    ],
    [
        [7,13,14,3,0,6,9,10,1,2,8,5,11,12,4,15],
        [13,8,11,5,6,15,0,3,4,7,2,12,1,10,14,9],
        [10,6,9,0,12,11,7,13,15,1,3,14,5,2,8,4],
        [3,15,0,6,10,1,13,8,9,4,5,11,12,7,2,14],
    ],
    [
        [2,12,4,1,7,10,11,6,8,5,3,15,13,0,14,9],
        [14,11,2,12,4,7,13,1,5,0,15,10,3,9,8,6],
        [4,2,1,11,10,13,7,8,15,9,12,5,6,3,0,14],
        [11,8,12,7,1,14,2,13,6,15,0,9,10,4,5,3],
    ],
    [
        [12,1,10,15,9,2,6,8,0,13,3,4,14,7,5,11],
        [10,15,4,2,7,12,9,5,6,1,13,14,0,11,3,8],
        [9,14,15,5,2,8,12,3,7,0,4,10,1,13,11,6],
        [4,3,2,12,9,5,15,10,11,14,1,7,6,0,8,13],
    ],
    [
        [4,11,2,14,15,0,8,13,3,12,9,7,5,10,6,1],
        [13,0,11,7,4,9,1,10,14,3,5,12,2,15,8,6],
        [1,4,11,13,12,3,7,14,10,15,6,8,0,5,9,2],
        [6,11,13,8,1,4,10,7,9,5,0,15,14,2,3,12],
    ],
    [
        [13,2,8,4,6,15,11,1,10,9,3,14,5,0,12,7],
        [1,15,13,8,10,3,7,4,12,5,6,11,0,14,9,2],
        [7,11,4,1,9,12,14,2,0,6,10,13,15,3,5,8],
        [2,1,14,7,4,10,8,13,15,12,9,0,3,5,6,11],
    ],
]

# Helper functions

def permute(bits, table):
    return ''.join(bits[i - 1] for i in table)

def left_shift(bits, n):
    return bits[n:] + bits[:n]

def xor(a, b):
    return ''.join('1' if x != y else '0' for x, y in zip(a, b))

def ascii_to_bits(s):
    return ''.join(format(ord(c), '08b') for c in s)

def bits_to_ascii(bits):
    return ''.join(chr(int(bits[i:i+8], 2)) for i in range(0, len(bits), 8))

def sbox_substitution(bits48):
    out = ''
    for i in range(8):
        block = bits48[6*i:6*(i+1)]
        row = int(block[0] + block[5], 2)
        col = int(block[1:5], 2)
        val = SBOXES[i][row][col]
        out += format(val, '04b')
    return out

def f_function(R, K):
    # E expansion
    expanded = permute(R, E)
    # XOR with round key
    xored = xor(expanded, K)
    # S‑boxes
    sboxed = sbox_substitution(xored)
    # P permutation
    f_out = permute(sboxed, P)
    return f_out, expanded, xored, sboxed

def des_key_schedule(key):
    # Drop every 8th bit + permute (PC‑1)
    key56 = permute(key, PC1)
    C = key56[:28]
    D = key56[28:]
    round_keys = []
    for r, shift in enumerate(SHIFTS, start=1):
        C = left_shift(C, shift)
        D = left_shift(D, shift)
        Ki = permute(C + D, PC2)  # 48‑bit subkey
        round_keys.append(Ki)
        #print(f'K{r:02d} = {Ki}')
    return round_keys

def des_decrypt_block(cipher, key):
    #print("Generate Round Keys:")
    round_keys = des_key_schedule(key)
    # Reverse keys for decryption
    round_keys_rev = list(reversed(round_keys))

    # Initial permutation
    ip = permute(cipher, IP)
    L = ip[:32]
    R = ip[32:]
    #print("\nInitial L0 and R0:")
    #print(f'L0 = {L}')
    #print(f'R0 = {R}\n')

    #print("Apply the Round Keys:")
    for i in range(16):
        Ki = round_keys_rev[i]
        f_out, expanded, xored, sboxed = f_function(R, Ki)

        new_L = R
        new_R = xor(L, f_out)

        #print(f'Round {i+1}:')
        #print(f'  E(R{i})   = {expanded}')
        #print(f'  E(R{i})^K = {xored}')
        #print(f'  S‑box out = {sboxed}')
        #print(f'  f(R{i},K) = {f_out}')
        #print(f'  L{i+1}    = {new_L}')
        #print(f'  R{i+1}    = {new_R}')

        L, R = new_L, new_R

    # Combine as R16L16 and apply inverse IP
    plain_bits = permute(R + L, IP_INV)
    return plain_bits

if __name__ == '__main__':
    # Ciphertext from problem 6
    cipher_bits = '1100101011101101101000100110010101011111101101110011100001110011'

    # Key from problem 6
    key_ascii = 'LOVECSND'
    key_bits = ascii_to_bits(key_ascii)

    plaintext_bits = des_decrypt_block(cipher_bits, key_bits)
    #print("\nOutput:")
    print('Plaintext bits  =', plaintext_bits)
    plaintext_ascii = bits_to_ascii(plaintext_bits)
    print('Plaintext ASCII =', plaintext_ascii)
