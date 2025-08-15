a = 8479994658316772151941616510097127087554541274812435112009425778595495359700244470400642403747058566807127814165396640215844192327900454116257979487432016769329970767046735091249898678088061634796559556704959846424131820416048436501387617211770124292793308079214153179977624440438616958575058361193975686620046439877308339989295604537867493683872778843921771307305602776398786978353866231661453376056771972069776398999013769588936194859344941268223184197231368887060609212875507518936172060702209557124430477137421847130682601666968691651447236917018634902407704797328509461854842432015009878011354022108661461024768
p = 30531851861994333252675935111487950694414332763909083514133769861350960895076504687261369815735742549428789138300843082086550059082835141454526618160634109969195486322015775943030060449557090064811940139431735209185996454739163555910726493597222646855506445602953689527405362207926990442391705014604777038685880527537489845359101552442292804398472642356609304810680731556542002301547846635101455995732584071355903010856718680732337369128498655255277003643669031694516851390505923416710601212618443109844041514942401969629158975457079026906304328749039997262960301209158175920051890620947063936347307238412281568760161
# This code implements the Tonelli-Shanks algorithm to find a square root of a modulo p.
def legendre_symbol(a, p):
    """Compute the Legendre symbol (a/p) using Euler's criterion."""
    return pow(a, (p - 1) // 2, p)

def tonelli_shanks(a, p):
    """
    Solve r^2 ≡ a (mod p) for prime p.
    Returns one solution r (the other is p - r).
    Raises ValueError if no square root exists.
    """
    # Step 1: Check that a solution exists
    if legendre_symbol(a, p) != 1:
        raise ValueError("No square root exists for this a modulo p")
    if a == 0:
        return 0
    if p == 2:
        return a

    # If p ≡ 3 mod 4, use the simple formula
    if p % 4 == 3:
        return pow(a, (p + 1) // 4, p)

    # Step 2: Factor p - 1 as Q * 2^S with Q odd
    q = p - 1
    s = 0
    while q % 2 == 0:
        q //= 2
        s += 1

    # Step 3: Find a quadratic non-residue z
    z = 2
    while legendre_symbol(z, p) != p - 1:
        z += 1

    # Step 4: Initialize variables
    m = s
    c = pow(z, q, p)
    t = pow(a, q, p)
    r = pow(a, (q + 1) // 2, p)

    # Step 5: Loop until t == 1
    while t != 1:
        # Find the smallest i such that t^(2^i) ≡ 1 mod p
        i = 1
        t2i = pow(t, 2, p)
        while t2i != 1:
            t2i = pow(t2i, 2, p)
            i += 1
            if i == m:
                raise ValueError("Algorithm failed")

        # Compute b = c^(2^(m-i-1)) mod p
        b = pow(c, 1 << (m - i - 1), p)
        r = (r * b) % p
        c = (b * b) % p
        t = (t * c) % p
        m = i

    return r
print("Tonelli-Shanks square root of a modulo p:")
try:
    root = tonelli_shanks(a, p)
    other_root = (-root) % p
    print("Roots:", root, "and", other_root)
    print("Smaller root:", min(root, other_root))
except ValueError as e:
    print("Error:", e)
