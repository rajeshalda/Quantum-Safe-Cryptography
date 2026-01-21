"""
Quantum-Safe Cryptography Utilities

This package provides wrappers for both traditional (quantum-vulnerable)
and post-quantum (quantum-safe) cryptography algorithms.
"""

from .traditional_crypto import TraditionalRSA

# Try to import PQC modules, but don't fail if liboqs is not available
try:
    from .quantum_safe_crypto import QuantumSafeKEM, QuantumSafeDSA
    __all__ = ['TraditionalRSA', 'QuantumSafeKEM', 'QuantumSafeDSA']
except ImportError as e:
    # liboqs-python not available (common on Windows)
    print(f"Warning: Post-quantum crypto modules not available ({e})")
    print("Educational demo will still work with RSA examples.")
    __all__ = ['TraditionalRSA']
