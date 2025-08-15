# hex_convert.py

# Input: hex string (without 0x)
hex_str = input("Enter hex string: ").strip()

# 1. Hex to decimal
decimal_val = int(hex_str, 16)

# 2. Decimal to binary
binary_val = bin(decimal_val)[2:]  # remove the "0b" prefix

print("Hex:     ", hex_str)
print("Decimal: ", decimal_val)
print("Binary:  ", binary_val)
