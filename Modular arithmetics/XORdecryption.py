cipher_hex = "0e0b213f26041e480b26217f27342e175d0e070a3c5b103e2526217f27342e175d0e077e263451150104"
key = b"myXORkey"

cipher = bytes.fromhex(cipher_hex)

# XOR with repeating key
result = bytes([c ^ key[i % len(key)] for i, c in enumerate(cipher)])

# Output results
print("Result (hex):", result.hex())
try:
    print("Result (ascii):", result.decode())
except UnicodeDecodeError:
    print("Result cannot be safely decoded as ASCII.")
