"""
Traditional Cryptography Module (Quantum-Vulnerable)

This module demonstrates RSA encryption and digital signatures,
which are vulnerable to quantum computer attacks using Shor's algorithm.

Security Level: BROKEN by quantum computers
"""

from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.backends import default_backend
import time


class TraditionalRSA:
    """
    Wrapper for traditional RSA cryptography.

    RSA Security is based on the difficulty of factoring large numbers.
    Quantum computers using Shor's algorithm can break this efficiently.
    """

    def __init__(self, key_size=2048):
        """
        Initialize RSA with specified key size.

        Args:
            key_size: Size of RSA key in bits (2048, 3072, or 4096)
                     2048 bits = ~112-bit security (deprecated by 2030)
                     3072 bits = ~128-bit security (deprecated by 2030)
        """
        self.key_size = key_size
        self.private_key = None
        self.public_key = None

    def generate_keypair(self):
        """Generate RSA key pair."""
        start_time = time.time()

        self.private_key = rsa.generate_private_key(
            public_exponent=65537,
            key_size=self.key_size,
            backend=default_backend()
        )
        self.public_key = self.private_key.public_key()

        generation_time = time.time() - start_time
        return generation_time

    def get_public_key_size(self):
        """Get the size of the public key in bytes."""
        public_pem = self.public_key.public_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PublicFormat.SubjectPublicKeyInfo
        )
        return len(public_pem)

    def get_private_key_size(self):
        """Get the size of the private key in bytes."""
        private_pem = self.private_key.private_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PrivateFormat.PKCS8,
            encryption_algorithm=serialization.NoEncryption()
        )
        return len(private_pem)

    def encrypt(self, message):
        """
        Encrypt a message using RSA public key.

        Args:
            message: String or bytes to encrypt

        Returns:
            Ciphertext bytes and encryption time
        """
        if isinstance(message, str):
            message = message.encode('utf-8')

        start_time = time.time()

        ciphertext = self.public_key.encrypt(
            message,
            padding.OAEP(
                mgf=padding.MGF1(algorithm=hashes.SHA256()),
                algorithm=hashes.SHA256(),
                label=None
            )
        )

        encryption_time = time.time() - start_time
        return ciphertext, encryption_time

    def decrypt(self, ciphertext):
        """
        Decrypt a message using RSA private key.

        Args:
            ciphertext: Encrypted bytes

        Returns:
            Decrypted message and decryption time
        """
        start_time = time.time()

        plaintext = self.private_key.decrypt(
            ciphertext,
            padding.OAEP(
                mgf=padding.MGF1(algorithm=hashes.SHA256()),
                algorithm=hashes.SHA256(),
                label=None
            )
        )

        decryption_time = time.time() - start_time
        return plaintext.decode('utf-8'), decryption_time

    def sign(self, message):
        """
        Sign a message using RSA private key.

        Args:
            message: String or bytes to sign

        Returns:
            Signature bytes and signing time
        """
        if isinstance(message, str):
            message = message.encode('utf-8')

        start_time = time.time()

        signature = self.private_key.sign(
            message,
            padding.PSS(
                mgf=padding.MGF1(hashes.SHA256()),
                salt_length=padding.PSS.MAX_LENGTH
            ),
            hashes.SHA256()
        )

        signing_time = time.time() - start_time
        return signature, signing_time

    def verify(self, message, signature):
        """
        Verify a signature using RSA public key.

        Args:
            message: Original message (string or bytes)
            signature: Signature bytes

        Returns:
            Tuple of (is_valid, verification_time)
        """
        if isinstance(message, str):
            message = message.encode('utf-8')

        start_time = time.time()

        try:
            self.public_key.verify(
                signature,
                message,
                padding.PSS(
                    mgf=padding.MGF1(hashes.SHA256()),
                    salt_length=padding.PSS.MAX_LENGTH
                ),
                hashes.SHA256()
            )
            verification_time = time.time() - start_time
            return True, verification_time
        except Exception:
            verification_time = time.time() - start_time
            return False, verification_time

    def get_security_info(self):
        """Get security information about this RSA configuration."""
        security_bits = {
            2048: 112,
            3072: 128,
            4096: 152
        }

        return {
            "algorithm": "RSA",
            "key_size_bits": self.key_size,
            "security_bits": security_bits.get(self.key_size, "Unknown"),
            "quantum_safe": False,
            "vulnerable_to": "Shor's Algorithm (Quantum)",
            "deprecated_by": "2030 (NIST)",
            "based_on": "Integer Factorization Problem"
        }


if __name__ == "__main__":
    # Simple test
    print("Testing Traditional RSA Cryptography")
    print("=" * 50)

    rsa_crypto = TraditionalRSA(key_size=2048)
    gen_time = rsa_crypto.generate_keypair()

    print(f"Key generation time: {gen_time:.4f} seconds")
    print(f"Public key size: {rsa_crypto.get_public_key_size()} bytes")
    print(f"Private key size: {rsa_crypto.get_private_key_size()} bytes")

    # Test encryption
    message = "Hello, Quantum World!"
    ciphertext, enc_time = rsa_crypto.encrypt(message)
    print(f"\nEncryption time: {enc_time:.6f} seconds")
    print(f"Ciphertext size: {len(ciphertext)} bytes")

    # Test decryption
    decrypted, dec_time = rsa_crypto.decrypt(ciphertext)
    print(f"Decryption time: {dec_time:.6f} seconds")
    print(f"Decrypted message: {decrypted}")

    # Test signature
    signature, sign_time = rsa_crypto.sign(message)
    print(f"\nSigning time: {sign_time:.6f} seconds")
    print(f"Signature size: {len(signature)} bytes")

    # Test verification
    is_valid, verify_time = rsa_crypto.verify(message, signature)
    print(f"Verification time: {verify_time:.6f} seconds")
    print(f"Signature valid: {is_valid}")

    print("\nSecurity Info:")
    info = rsa_crypto.get_security_info()
    for key, value in info.items():
        print(f"  {key}: {value}")
