# Windows Setup Guide

## Issue: liboqs-python Installation Problems

If you're seeing errors with `liboqs-python` on Windows, this is a known issue. Here are your options:

## Option 1: Use Pre-built Binaries (Recommended)

Try installing with pre-built wheels:

```bash
# Upgrade pip and wheel first
python -m pip install --upgrade pip wheel setuptools

# Try installing from PyPI with pre-built binaries
pip install liboqs-python --prefer-binary

# If that fails, try installing dependencies first
pip install cffi pycparser
pip install liboqs-python
```

## Option 2: Run Educational Demo (No Installation Needed)

I've created a simplified educational demo that works without liboqs:

```bash
# Just install these basic packages
pip install cryptography rich colorama

# Run the educational demo
python demos/educational_demo.py
```

This demo will:
- Explain quantum threat concepts
- Show RSA encryption/signatures
- Visualize the migration timeline
- Explain how Kyber and Dilithium work (conceptually)

## Option 3: Use WSL (Windows Subsystem for Linux)

If you need full PQC functionality:

```bash
# 1. Install WSL
wsl --install

# 2. Open Ubuntu terminal
# 3. Install dependencies
sudo apt update
sudo apt install -y cmake ninja-build python3-pip
pip3 install -r requirements.txt

# 4. Run demos
python3 demos/01_key_comparison.py
```

## Option 4: Use Docker

```bash
# Create a Dockerfile (provided in project)
docker build -t quantum-safe-crypto .
docker run -it quantum-safe-crypto python demos/01_key_comparison.py
```

## Option 5: Use Online Python Environment

Use Google Colab or Replit:
1. Upload the project files
2. Install dependencies in the notebook
3. Run demos interactively

## Current Status

For now, you can run:

✅ **Works on Windows without liboqs:**
- Educational demonstrations
- Concept explanations
- RSA examples (traditional crypto)
- Theoretical PQC comparisons

❌ **Requires liboqs (may not work on Windows):**
- Actual Kyber/Dilithium implementation
- Real PQC key generation
- Live performance benchmarks

## Recommended Approach for Windows Users

1. **Learn the concepts** - Use the educational demo
2. **Understand the code** - Read the implementation in `utils/`
3. **Use WSL or Linux** - For actual PQC testing
4. **Production deployment** - Use Linux servers (where liboqs works well)

## Alternative: Manual liboqs Build

If you're comfortable with C++ compilation:

1. Install Visual Studio Build Tools
2. Install CMake
3. Clone and build liboqs manually
4. Set PYTHONPATH to the built library

(This is advanced and not recommended for beginners)

## Questions?

Check the main README.md or SETUP.md for more information.
