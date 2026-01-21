"""
Post-Quantum Cryptography Module (Quantum-Resistant)

This module demonstrates NIST-approved Post-Quantum Cryptography algorithms:
- ML-KEM (Kyber) - Key Encapsulation Mechanism (FIPS 203)
- ML-DSA (Dilithium) - Digital Signature Algorithm (FIPS 204)

Security Level: RESISTANT to quantum computer attacks
"""

import oqs
import time


class QuantumSafeKEM:
    """
    Wrapper for ML-KEM (Kyber) - NIST FIPS 203

    Kyber is a lattice-based key encapsulation mechanism.
    It's resistant to attacks by both classical and quantum computers.
    """

    def __init__(self, security_level="Kyber512"):
        """
        Initialize ML-KEM with specified security level.

        Args:
            security_level:
                - "Kyber512" (~128-bit security, AES-128 equivalent)
                - "Kyber768" (~192-bit security, AES-192 equivalent) [NIST Level 3]
                - "Kyber1024" (~256-bit security, AES-256 equivalent)
        """
        self.algorithm_name = security_level
        self.kem = None
        self.public_key = None
        self.secret_key = None
        self.security_levels = {
            "Kyber512": 128,
            "Kyber768": 192,
            "Kyber1024": 256
        }

    def generate_keypair(self):
        """Generate Kyber key pair."""
        start_time = time.time()

        self.kem = oqs.KeyEncapsulation(self.algorithm_name)
        self.public_key = self.kem.generate_keypair()
        self.secret_key = self.kem.export_secret_key()

        generation_time = time.time() - start_time
        return generation_time

    def get_public_key_size(self):
        """Get the size of the public key in bytes."""
        return len(self.public_key) if self.public_key else 0

    def get_secret_key_size(self):
        """Get the size of the secret key in bytes."""
        return len(self.secret_key) if self.secret_key else 0

    def encapsulate(self):
        """
        Encapsulate (generate shared secret and ciphertext).

        This is used for key exchange in quantum-safe communication.

        Returns:
            Tuple of (ciphertext, shared_secret, encapsulation_time)
        """
        start_time = time.time()

        ciphertext, shared_secret = self.kem.encap_secret(self.public_key)

        encapsulation_time = time.time() - start_time
        return ciphertext, shared_secret, encapsulation_time

    def decapsulate(self, ciphertext):
        """
        Decapsulate (recover shared secret from ciphertext).

        Args:
            ciphertext: The encapsulated ciphertext

        Returns:
            Tuple of (shared_secret, decapsulation_time)
        """
        start_time = time.time()

        shared_secret = self.kem.decap_secret(ciphertext)

        decapsulation_time = time.time() - start_time
        return shared_secret, decapsulation_time

    def get_ciphertext_size(self):
        """Get the size of ciphertext in bytes."""
        return self.kem.details['length_ciphertext']

    def get_shared_secret_size(self):
        """Get the size of shared secret in bytes."""
        return self.kem.details['length_shared_secret']

    def get_security_info(self):
        """Get security information about this Kyber configuration."""
        return {
            "algorithm": "ML-KEM (Kyber)",
            "variant": self.algorithm_name,
            "security_bits": self.security_levels.get(self.algorithm_name, "Unknown"),
            "quantum_safe": True,
            "nist_standard": "FIPS 203 (August 2024)",
            "based_on": "Module Learning With Errors (MLWE)",
            "security_category": "Lattice-based cryptography",
            "resistant_to": "Classical & Quantum attacks"
        }


class QuantumSafeDSA:
    """
    Wrapper for ML-DSA (Dilithium) - NIST FIPS 204

    Dilithium is a lattice-based digital signature algorithm.
    It's resistant to attacks by both classical and quantum computers.
    """

    def __init__(self, security_level="Dilithium2"):
        """
        Initialize ML-DSA with specified security level.

        Args:
            security_level:
                - "Dilithium2" (~128-bit security, NIST Level 2)
                - "Dilithium3" (~192-bit security, NIST Level 3)
                - "Dilithium5" (~256-bit security, NIST Level 5)
        """
        self.algorithm_name = security_level
        self.sig = None
        self.public_key = None
        self.secret_key = None
        self.security_levels = {
            "Dilithium2": 128,
            "Dilithium3": 192,
            "Dilithium5": 256
        }

    def generate_keypair(self):
        """Generate Dilithium key pair."""
        start_time = time.time()

        self.sig = oqs.Signature(self.algorithm_name)
        self.public_key = self.sig.generate_keypair()
        self.secret_key = self.sig.export_secret_key()

        generation_time = time.time() - start_time
        return generation_time

    def get_public_key_size(self):
        """Get the size of the public key in bytes."""
        return len(self.public_key) if self.public_key else 0

    def get_secret_key_size(self):
        """Get the size of the secret key in bytes."""
        return len(self.secret_key) if self.secret_key else 0

    def sign(self, message):
        """
        Sign a message using Dilithium.

        Args:
            message: String or bytes to sign

        Returns:
            Tuple of (signature, signing_time)
        """
        if isinstance(message, str):
            message = message.encode('utf-8')

        start_time = time.time()

        signature = self.sig.sign(message)

        signing_time = time.time() - start_time
        return signature, signing_time

    def verify(self, message, signature):
        """
        Verify a signature using Dilithium.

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
            is_valid = self.sig.verify(message, signature, self.public_key)
            verification_time = time.time() - start_time
            return is_valid, verification_time
        except Exception:
            verification_time = time.time() - start_time
            return False, verification_time

    def get_signature_size(self):
        """Get the maximum signature size in bytes."""
        return self.sig.details['length_signature']

    def get_security_info(self):
        """Get security information about this Dilithium configuration."""
        return {
            "algorithm": "ML-DSA (Dilithium)",
            "variant": self.algorithm_name,
            "security_bits": self.security_levels.get(self.algorithm_name, "Unknown"),
            "quantum_safe": True,
            "nist_standard": "FIPS 204 (August 2024)",
            "based_on": "Module Learning With Errors (MLWE)",
            "security_category": "Lattice-based cryptography",
            "resistant_to": "Classical & Quantum attacks"
        }


if __name__ == "__main__":
    # Test ML-KEM (Kyber)
    print("Testing ML-KEM (Kyber) - NIST FIPS 203")
    print("=" * 50)

    kem = QuantumSafeKEM("Kyber768")
    gen_time = kem.generate_keypair()

    print(f"Key generation time: {gen_time:.4f} seconds")
    print(f"Public key size: {kem.get_public_key_size()} bytes")
    print(f"Secret key size: {kem.get_secret_key_size()} bytes")

    # Test encapsulation
    ciphertext, shared_secret_sender, enc_time = kem.encapsulate()
    print(f"\nEncapsulation time: {enc_time:.6f} seconds")
    print(f"Ciphertext size: {len(ciphertext)} bytes")
    print(f"Shared secret size: {len(shared_secret_sender)} bytes")

    # Test decapsulation
    shared_secret_receiver, dec_time = kem.decapsulate(ciphertext)
    print(f"Decapsulation time: {dec_time:.6f} seconds")
    print(f"Shared secrets match: {shared_secret_sender == shared_secret_receiver}")

    print("\nSecurity Info:")
    info = kem.get_security_info()
    for key, value in info.items():
        print(f"  {key}: {value}")

    print("\n" + "=" * 50)
    print("Testing ML-DSA (Dilithium) - NIST FIPS 204")
    print("=" * 50)

    dsa = QuantumSafeDSA("Dilithium3")
    gen_time = dsa.generate_keypair()

    print(f"Key generation time: {gen_time:.4f} seconds")
    print(f"Public key size: {dsa.get_public_key_size()} bytes")
    print(f"Secret key size: {dsa.get_secret_key_size()} bytes")

    # Test signing
    message = "Hello, Quantum-Safe World!"
    signature, sign_time = dsa.sign(message)
    print(f"\nSigning time: {sign_time:.6f} seconds")
    print(f"Signature size: {len(signature)} bytes")

    # Test verification
    is_valid, verify_time = dsa.verify(message, signature)
    print(f"Verification time: {verify_time:.6f} seconds")
    print(f"Signature valid: {is_valid}")

    print("\nSecurity Info:")
    info = dsa.get_security_info()
    for key, value in info.items():
        print(f"  {key}: {value}")
