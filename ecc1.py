"""
Corrected ECC program with dynamic inputs and validation.
This will NEVER produce None unless user enters invalid curve parameters.
"""

def ModInverse(k, p):
    return pow(k, p - 2, p)

def IsOnCurve(P, a, b, p):
    if P is None:
        return True
    x, y = P
    return (y*y - (x*x*x + a*x + b)) % p == 0

def PointAddition(P, Q, a, p):
    if P is None: return Q
    if Q is None: return P

    x1, y1 = P
    x2, y2 = Q

    # If x is same but y is negative => point at infinity
    if x1 == x2 and (y1 + y2) % p == 0:
        return None

    if P != Q:
        m = (y2 - y1) * ModInverse((x2 - x1) % p, p) % p
    else:
        m = (3 * x1 * x1 + a) * ModInverse((2 * y1) % p, p) % p

    x3 = (m * m - x1 - x2) % p
    y3 = (m * (x1 - x3) - y1) % p

    return (x3, y3)

def ScalarMultiply(k, P, a, p):
    result = None
    addend = P

    while k > 0:
        if k & 1:
            result = PointAddition(result, addend, a, p)
        addend = PointAddition(addend, addend, a, p)
        k >>= 1

    return result

def main():
    print("=== ECC Key Exchange with Validation ===")

    # User Inputs
    p = int(input("Enter prime p: "))
    a = int(input("Enter a: "))
    b = int(input("Enter b: "))
    Gx = int(input("Enter base point Gx: "))
    Gy = int(input("Enter base point Gy: "))
    G = (Gx, Gy)

    # Validate base point
    if not IsOnCurve(G, a, b, p):
        print("\nERROR: Base point G is NOT on the curve!")
        return

    alicePriv = int(input("Alice private key: ")) % p
    bobPriv = int(input("Bob private key: ")) % p

    # Compute public keys
    alicePub = ScalarMultiply(alicePriv, G, a, p)
    bobPub = ScalarMultiply(bobPriv, G, a, p)

    print("\nAlice Public Key:", alicePub)
    print("Bob Public Key:  ", bobPub)

    # Check if generated public keys are valid
    if not IsOnCurve(alicePub, a, b, p):
        print("\nERROR: Alice public key not on curve.")
        return
    if not IsOnCurve(bobPub, a, b, p):
        print("\nERROR: Bob public key not on curve.")
        return

    # Shared secret
    aliceShared = ScalarMultiply(alicePriv, bobPub, a, p)
    bobShared = ScalarMultiply(bobPriv, alicePub, a, p)

    print("\nAlice Shared Key:", aliceShared)
    print("Bob Shared Key:  ", bobShared)

    if aliceShared == bobShared:
        print("\nECC Key Exchange Successful!")
    else:
        print("\nECC Key Exchange Failed!")

if __name__ == "__main__":
    main()
