# Base64 alphabet
alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/"

hex_string = "72bca9b68fc16ac7beeb8f849dca1d8a783e8acf9679bf9269f7bf" 

# 1. Convert hex string to a binary string
binary = ''.join(f"{int(hex_string[i:i+2], 16):08b}" for i in range(0, len(hex_string), 2))

# 2. Pad binary string to multiple of 6 bits
while len(binary) % 6 != 0:
    binary += '0'

# 3. Split into 6-bit groups and map to Base64
base64_chars = []
for i in range(0, len(binary), 6):
    val = int(binary[i:i+6], 2)
    base64_chars.append(alphabet[val])

# 4. Add '=' padding depending on original length
padding = (3 - (len(hex_string)//2) % 3) % 3
base64_chars.extend('=' * padding)

# Join into final Base64 string
result = ''.join(base64_chars)
print(result)
