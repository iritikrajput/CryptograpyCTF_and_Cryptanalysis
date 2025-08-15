# Fermat's Little Theorem demo

def mod_pow(base, exp, mod):
    """Efficient modular exponentiation (base^exp % mod)"""
    result = 1
    base %= mod
    while exp > 0:
        if exp & 1:  # if exp is odd
            result = (result * base) % mod
        base = (base * base) % mod
        exp >>= 1
    return result

# Example 1: 3^17 mod 17
print("3^17 mod 17 =", mod_pow(3, 17, 17))

# Example 2: 5^17 mod 17
print("5^17 mod 17 =", mod_pow(5, 17, 17))

# Example 3: 7^16 mod 17
print("7^16 mod 17 =", mod_pow(7, 16, 17))

# Example 4: 273246787654^65536 mod 65537
print("273246787654^65536 mod 65537 =", mod_pow(273246787654, 65536, 65537))
