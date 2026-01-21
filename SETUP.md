# Quick Setup Guide

## Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- Internet connection for package installation

## Installation Steps

### 1. Install Dependencies

Open a terminal/command prompt in this directory and run:

```bash
pip install -r requirements.txt
```

### 2. Verify Installation

Test the utility modules:

```bash
# Test traditional cryptography
python utils/traditional_crypto.py

# Test quantum-safe cryptography
python utils/quantum_safe_crypto.py
```

If both run without errors, you're ready!

### 3. Run the Demos

#### Option A: Run All Demos in Sequence
```bash
python run_all_demos.py
```

#### Option B: Run Individual Demos
```bash
# Demo 1: Key size comparison
python demos/01_key_comparison.py

# Demo 2: Encryption comparison
python demos/02_encryption_demo.py

# Demo 3: Digital signatures
python demos/03_signature_demo.py

# Demo 4: Performance benchmarks
python demos/04_performance_benchmark.py

# Demo 5: Quantum threat visualization
python demos/05_quantum_threat_demo.py
```

## Troubleshooting

### Issue: `liboqs-python` installation fails

**Windows:**
1. Install Microsoft Visual C++ Build Tools
2. Or use pre-built wheels: `pip install --upgrade pip wheel`
3. Retry: `pip install liboqs-python`

**macOS:**
```bash
brew install liboqs
pip install liboqs-python
```

**Linux (Ubuntu/Debian):**
```bash
sudo apt-get install cmake ninja-build
pip install liboqs-python
```

### Issue: `ModuleNotFoundError`

Make sure you're in the project root directory and try:
```bash
pip install --upgrade -r requirements.txt
```

### Issue: Import errors in demos

The demos use `sys.path.append()` to find the utils module. Make sure you run them from the project root:
```bash
# Correct
python demos/01_key_comparison.py

# Wrong (don't cd into demos/)
cd demos
python 01_key_comparison.py  # This will fail
```

## What Each Demo Shows

1. **01_key_comparison.py** - Visual comparison of RSA vs Kyber key sizes
2. **02_encryption_demo.py** - How encryption works with both methods
3. **03_signature_demo.py** - Digital signatures and tampering detection
4. **04_performance_benchmark.py** - Speed and performance analysis
5. **05_quantum_threat_demo.py** - Educational visualization of quantum threat

## Expected Output

All demos use the `rich` library for beautiful terminal output with:
- Color-coded text
- Tables and panels
- Progress bars
- Visual comparisons

## Performance Note

The benchmark demo (04) runs 100+ iterations and may take 1-2 minutes to complete. This is normal.

## Learning Path

Recommended order:
1. Read README.md
2. Run 01_key_comparison.py
3. Run 02_encryption_demo.py
4. Run 03_signature_demo.py
5. Run 05_quantum_threat_demo.py (understand the "why")
6. Run 04_performance_benchmark.py (see the numbers)
7. Explore the code in utils/

## Need Help?

- Check the main README.md for more information
- Review NIST documentation: https://csrc.nist.gov/projects/post-quantum-cryptography
- Open Quantum Safe: https://openquantumsafe.org/

## Ready to Present?

Use `python run_all_demos.py` for a complete walkthrough suitable for:
- Team presentations
- Educational sessions
- Management briefings
- Technical demos

---

**Happy learning about quantum-safe cryptography!**
