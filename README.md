# Quantum-Safe Cryptography Demo

A comprehensive educational demonstration comparing traditional cryptography (vulnerable to quantum attacks) with NIST-approved Post-Quantum Cryptography (PQC) algorithms.

## Why This Matters

**The Quantum Threat is Real:**
- Quantum computers will break RSA, ECDSA, and current encryption by 2030
- "Harvest now, decrypt later" attacks are already happening
- NIST set 2030 as the deadline to deprecate quantum-vulnerable algorithms
- Federal systems must complete PQC migration by 2035

**NIST-Approved Standards (August 2024):**
- **FIPS 203 (ML-KEM)** - Based on CRYSTALS-Kyber - Key Encapsulation
- **FIPS 204 (ML-DSA)** - Based on CRYSTALS-Dilithium - Digital Signatures
- **FIPS 205 (SLH-DSA)** - Based on SPHINCS+ - Alternative Signatures

## Project Structure

```
Quantum-Safe-Cryptography/
├── demos/
│   ├── 01_key_comparison.py          # Compare RSA vs ML-KEM key sizes
│   ├── 02_encryption_demo.py         # Encrypt/decrypt with both methods
│   ├── 03_signature_demo.py          # Digital signatures comparison
│   ├── 04_performance_benchmark.py   # Speed and size comparisons
│   └── 05_quantum_threat_demo.py     # Visualize the quantum threat
├── utils/
│   ├── traditional_crypto.py         # RSA implementation wrapper
│   └── quantum_safe_crypto.py        # PQC implementation wrapper
├── requirements.txt                   # Dependencies
└── README.md                          # This file
```

## Installation

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Setup

1. Clone or download this repository

2. Install dependencies:
```bash
pip install -r requirements.txt
```

**Note for Windows users:** If you encounter issues installing `liboqs-python`, you may need to install Microsoft Visual C++ Build Tools.

**Alternative for macOS:**
```bash
brew install liboqs
pip install -r requirements.txt
```

## Usage

Run the demos in order to understand the concepts:

### 1. Key Size Comparison
```bash
python demos/01_key_comparison.py
```
Visualizes the dramatic difference in key sizes between traditional and quantum-safe algorithms.

### 2. Encryption Demo
```bash
python demos/02_encryption_demo.py
```
Demonstrates encryption and decryption using both RSA and ML-KEM (Kyber).

### 3. Digital Signatures
```bash
python demos/03_signature_demo.py
```
Shows how digital signatures work with RSA vs ML-DSA (Dilithium).

### 4. Performance Benchmark
```bash
python demos/04_performance_benchmark.py
```
Compares speed and efficiency of traditional vs quantum-safe algorithms.

### 5. Quantum Threat Visualization
```bash
python demos/05_quantum_threat_demo.py
```
Educational visualization of how quantum computers threaten current encryption.

## What You'll Learn

1. **Why current encryption is vulnerable** to quantum computers
2. **How Post-Quantum Cryptography works** differently
3. **Real-world differences** in key sizes, performance, and security
4. **Migration strategies** for moving to quantum-safe systems
5. **NIST-approved algorithms** and when to use them

## Key Concepts

### Traditional Cryptography (Quantum-Vulnerable)
- **RSA**: Based on factoring large numbers
- **ECC**: Based on elliptic curve discrete logarithm
- **Vulnerable to**: Shor's algorithm on quantum computers

### Post-Quantum Cryptography (Quantum-Resistant)
- **ML-KEM (Kyber)**: Lattice-based key encapsulation
- **ML-DSA (Dilithium)**: Lattice-based signatures
- **Resistant to**: Both classical and quantum attacks

## Migration Timeline

| Year | Action |
|------|--------|
| 2024 | NIST released PQC standards - **START NOW** |
| 2025 | CNSA 2.0 prefers PQC |
| 2030 | RSA/ECDSA deprecated (NIST deadline) |
| 2033 | CNSA 2.0 mandates PQC |
| 2035 | Quantum-vulnerable algorithms disallowed |

## Resources

- [NIST Post-Quantum Cryptography](https://csrc.nist.gov/projects/post-quantum-cryptography)
- [NIST PQC Standards (2024)](https://www.nist.gov/news-events/news/2024/08/nist-releases-first-3-finalized-post-quantum-encryption-standards)
- [Open Quantum Safe Project](https://openquantumsafe.org/)
- [CRYSTALS - Kyber and Dilithium](https://pq-crystals.org/)

## Contributing

This is an educational project. Feel free to:
- Add more demo scenarios
- Improve visualizations
- Add support for additional PQC algorithms
- Enhance documentation

## License

This project is created for educational purposes.

## Disclaimer

This demonstration is for educational purposes only. For production systems requiring quantum-safe cryptography, please consult with security professionals and use thoroughly audited implementations.

---

**Created:** December 2025
**NIST Standards:** FIPS 203, 204, 205 (August 2024)
