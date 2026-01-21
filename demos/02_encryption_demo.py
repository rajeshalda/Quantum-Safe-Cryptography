"""
Demo 2: Encryption Comparison

This demo shows how encryption works with:
- Traditional RSA encryption (quantum-vulnerable)
- ML-KEM/Kyber key encapsulation (quantum-safe)

Note: Kyber uses "Key Encapsulation Mechanism" (KEM) instead of direct encryption.
This is actually MORE secure and efficient!
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils.traditional_crypto import TraditionalRSA
from utils.quantum_safe_crypto import QuantumSafeKEM
from rich.console import Console
from rich.panel import Panel
from rich.syntax import Syntax
from rich.table import Table
from rich import box
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.backends import default_backend
import os as os_module


def symmetric_encrypt(message, key):
    """Encrypt message using AES-256 with the shared key."""
    # Use first 32 bytes of shared secret as AES-256 key
    aes_key = key[:32]
    iv = os_module.urandom(16)

    cipher = Cipher(algorithms.AES(aes_key), modes.CFB(iv), backend=default_backend())
    encryptor = cipher.encryptor()

    if isinstance(message, str):
        message = message.encode('utf-8')

    ciphertext = encryptor.update(message) + encryptor.finalize()
    return iv + ciphertext


def symmetric_decrypt(ciphertext, key):
    """Decrypt message using AES-256 with the shared key."""
    # Use first 32 bytes of shared secret as AES-256 key
    aes_key = key[:32]
    iv = ciphertext[:16]
    actual_ciphertext = ciphertext[16:]

    cipher = Cipher(algorithms.AES(aes_key), modes.CFB(iv), backend=default_backend())
    decryptor = cipher.decryptor()

    plaintext = decryptor.update(actual_ciphertext) + decryptor.finalize()
    return plaintext.decode('utf-8')


def main():
    console = Console()

    # Header
    console.print(Panel.fit(
        "[bold cyan]Encryption Demo: Traditional RSA vs Quantum-Safe Kyber[/bold cyan]\n"
        "[yellow]Learn how both systems protect your data[/yellow]",
        border_style="cyan"
    ))

    # The message we'll encrypt
    message = "Secret Message: The quantum computers are coming in 2030!"

    console.print(f"\n[bold]Original Message:[/bold]")
    console.print(Panel(message, border_style="yellow"))

    # ========================================
    # Part 1: Traditional RSA Encryption
    # ========================================
    console.print("\n" + "="*70)
    console.print("[bold red]Method 1: Traditional RSA Encryption (Quantum-Vulnerable)[/bold red]")
    console.print("="*70 + "\n")

    console.print("[yellow]Step 1:[/yellow] Generating RSA key pair...")
    rsa = TraditionalRSA(key_size=2048)
    rsa_gen_time = rsa.generate_keypair()
    console.print(f"  ✓ Generated in {rsa_gen_time:.4f} seconds")
    console.print(f"  Public key: {rsa.get_public_key_size()} bytes")

    console.print("\n[yellow]Step 2:[/yellow] Encrypting message with RSA public key...")
    rsa_ciphertext, rsa_enc_time = rsa.encrypt(message)
    console.print(f"  ✓ Encrypted in {rsa_enc_time:.6f} seconds")
    console.print(f"  Ciphertext size: {len(rsa_ciphertext)} bytes")

    console.print("\n[yellow]Step 3:[/yellow] Decrypting with RSA private key...")
    rsa_decrypted, rsa_dec_time = rsa.decrypt(rsa_ciphertext)
    console.print(f"  ✓ Decrypted in {rsa_dec_time:.6f} seconds")
    console.print(f"  Message recovered: [green]{rsa_decrypted == message}[/green]")

    # Show ciphertext preview
    console.print("\n[dim]RSA Ciphertext (first 64 bytes):[/dim]")
    console.print(f"[dim]{rsa_ciphertext[:64].hex()}...[/dim]")

    # ========================================
    # Part 2: Quantum-Safe Kyber KEM
    # ========================================
    console.print("\n" + "="*70)
    console.print("[bold green]Method 2: Kyber Key Encapsulation (Quantum-Safe)[/bold green]")
    console.print("="*70 + "\n")

    console.print("[cyan]How Kyber works differently:[/cyan]")
    console.print("  1. Kyber generates a [bold]shared secret[/bold] instead of encrypting directly")
    console.print("  2. This shared secret is used with AES for actual data encryption")
    console.print("  3. This 'hybrid' approach is MORE secure and efficient!\n")

    console.print("[yellow]Step 1:[/yellow] Generating Kyber key pair...")
    kyber = QuantumSafeKEM("Kyber768")
    kyber_gen_time = kyber.generate_keypair()
    console.print(f"  ✓ Generated in {kyber_gen_time:.4f} seconds")
    console.print(f"  Public key: {kyber.get_public_key_size()} bytes")

    console.print("\n[yellow]Step 2:[/yellow] Encapsulating shared secret with Kyber...")
    kem_ciphertext, shared_secret_sender, kyber_enc_time = kyber.encapsulate()
    console.print(f"  ✓ Encapsulated in {kyber_enc_time:.6f} seconds")
    console.print(f"  KEM ciphertext size: {len(kem_ciphertext)} bytes")
    console.print(f"  Shared secret size: {len(shared_secret_sender)} bytes")

    console.print("\n[yellow]Step 3:[/yellow] Encrypting message with AES using shared secret...")
    aes_ciphertext = symmetric_encrypt(message, shared_secret_sender)
    console.print(f"  ✓ Message encrypted with AES-256")
    console.print(f"  AES ciphertext size: {len(aes_ciphertext)} bytes")

    console.print("\n[yellow]Step 4:[/yellow] Receiver decapsulates to get shared secret...")
    shared_secret_receiver, kyber_dec_time = kyber.decapsulate(kem_ciphertext)
    console.print(f"  ✓ Decapsulated in {kyber_dec_time:.6f} seconds")
    console.print(f"  Shared secrets match: [green]{shared_secret_sender == shared_secret_receiver}[/green]")

    console.print("\n[yellow]Step 5:[/yellow] Decrypting message with AES...")
    kyber_decrypted = symmetric_decrypt(aes_ciphertext, shared_secret_receiver)
    console.print(f"  ✓ Message decrypted with AES-256")
    console.print(f"  Message recovered: [green]{kyber_decrypted == message}[/green]")

    # Show ciphertext preview
    console.print("\n[dim]KEM Ciphertext (first 64 bytes):[/dim]")
    console.print(f"[dim]{kem_ciphertext[:64].hex()}...[/dim]")

    # ========================================
    # Comparison Table
    # ========================================
    console.print("\n" + "="*70)
    console.print("[bold]Performance Comparison[/bold]")
    console.print("="*70 + "\n")

    comparison_table = Table(box=box.ROUNDED)
    comparison_table.add_column("Metric", style="cyan")
    comparison_table.add_column("RSA-2048", style="red")
    comparison_table.add_column("Kyber-768 + AES", style="green")
    comparison_table.add_column("Winner", style="yellow")

    # Key generation
    winner = "Kyber" if kyber_gen_time < rsa_gen_time else "RSA"
    comparison_table.add_row(
        "Key Generation",
        f"{rsa_gen_time:.6f}s",
        f"{kyber_gen_time:.6f}s",
        f"✓ {winner}"
    )

    # Encryption
    winner = "Kyber" if kyber_enc_time < rsa_enc_time else "RSA"
    comparison_table.add_row(
        "Encryption Time",
        f"{rsa_enc_time:.6f}s",
        f"{kyber_enc_time:.6f}s",
        f"✓ {winner}"
    )

    # Decryption
    winner = "Kyber" if kyber_dec_time < rsa_dec_time else "RSA"
    comparison_table.add_row(
        "Decryption Time",
        f"{rsa_dec_time:.6f}s",
        f"{kyber_dec_time:.6f}s",
        f"✓ {winner}"
    )

    # Ciphertext size
    winner = "Kyber" if len(kem_ciphertext) < len(rsa_ciphertext) else "RSA"
    comparison_table.add_row(
        "Ciphertext Size",
        f"{len(rsa_ciphertext)} bytes",
        f"{len(kem_ciphertext)} bytes",
        f"✓ {winner}"
    )

    # Quantum safe
    comparison_table.add_row(
        "Quantum Safe?",
        "❌ NO",
        "✅ YES",
        "✓ Kyber"
    )

    # Security level
    comparison_table.add_row(
        "Security Level",
        "112-bit (broken by quantum)",
        "192-bit (quantum-resistant)",
        "✓ Kyber"
    )

    console.print(comparison_table)

    # Key insights
    console.print("\n")
    console.print(Panel(
        "[bold yellow]Key Insights:[/bold yellow]\n\n"
        "1. [cyan]Kyber uses hybrid encryption:[/cyan] KEM for key exchange + AES for data\n"
        "   This is the [bold]modern best practice[/bold]!\n\n"
        "2. [cyan]Kyber is often faster[/cyan] than RSA for key operations\n\n"
        "3. [cyan]Kyber provides stronger security[/cyan] against both classical and quantum attacks\n\n"
        "4. [red]RSA will be broken by quantum computers using Shor's algorithm[/red]\n\n"
        "5. [green]Major tech companies (Google, Cloudflare) already use Kyber[/green]",
        title="[bold green]Why Kyber is the Future[/bold green]",
        border_style="green"
    ))

    # Real-world usage
    console.print("\n[bold]Real-World Usage:[/bold]\n")
    usage_table = Table(box=box.SIMPLE)
    usage_table.add_column("Use Case", style="cyan")
    usage_table.add_column("Traditional", style="red")
    usage_table.add_column("Quantum-Safe", style="green")

    usage_table.add_row(
        "TLS/HTTPS",
        "RSA/ECDHE",
        "Kyber + X25519 (hybrid)"
    )
    usage_table.add_row(
        "VPN Tunnels",
        "RSA/DH",
        "Kyber"
    )
    usage_table.add_row(
        "Secure Messaging",
        "RSA/ECDH",
        "Kyber + Signal Protocol"
    )
    usage_table.add_row(
        "Email Encryption",
        "RSA (PGP/S/MIME)",
        "Kyber (future PGP)"
    )

    console.print(usage_table)

    console.print("\n[bold green]✓ Demo Complete![/bold green]")
    console.print("[dim]Next: Run 03_signature_demo.py to see digital signatures[/dim]\n")


if __name__ == "__main__":
    main()
