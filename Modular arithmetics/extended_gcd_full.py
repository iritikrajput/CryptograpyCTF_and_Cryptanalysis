def extended_gcd_verbose(a, b):
    """
    Extended Euclidean Algorithm with verbose output.
    Returns (g, u, v) where g = gcd(a, b) and a*u + b*v = g.
    """
    steps = []
    orig_a, orig_b = a, b

    # Euclidean algorithm (collect steps)
    while b != 0:
        q = a // b
        r = a % b
        steps.append((a, b, q, r))
        a, b = b, r

    g = a  # gcd
    print(f"gcd({orig_a},{orig_b}) = {g}")
    print("\n--- Euclidean algorithm steps ---")
    for A, B, Q, R in steps:
        print(f"{A} = {Q} * {B} + {R}")
    print()

    # Back-substitute for coefficients
    def extended_gcd(a, b):
        if b == 0:
            return (a, 1, 0)
        else:
            g, u1, v1 = extended_gcd(b, a % b)
            u = v1
            v = u1 - (a // b) * v1
            return (g, u, v)

    g, u, v = extended_gcd(orig_a, orig_b)
    print(f"Solution: {orig_a}*({u}) + {orig_b}*({v}) = {g}\n")
    return g, u, v


def modular_inverse(a, m):
    """
    Compute modular inverse of a mod m.
    """
    g, u, v = extended_gcd_verbose(a, m)
    if g != 1:
        print("No modular inverse exists since gcd != 1.")
        return None
    else:
        inv = u % m
        print(f"Modular inverse of {a} mod {m} is {inv}")
        return inv


# Example usage:
if __name__ == "__main__":
    p = 26513
    q = 32321

    # Compute u, v
    g, u, v = extended_gcd_verbose(p, q)
    print("u =", u, "v =", v)
    print("Smaller of u or v:", min(u, v))

    # Modular inverse example (p^-1 mod q)
    modular_inverse(p, q)
