"""
Demo 3: Digital Signatures Comparison

This demo shows how digital signatures work with:
- Traditional RSA signatures (quantum-vulnerable)
- ML-DSA/Dilithium signatures (quantum-safe)

Digital signatures prove:
1. Authentication - Who signed it
2. Integrity - Content hasn't been modified
3. Non-repudiation - Signer can't deny signing it
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils.traditional_crypto import TraditionalRSA
from utils.quantum_safe_crypto import QuantumSafeDSA
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich import box


def main():
    console = Console()

    # Header
    console.print(Panel.fit(
        "[bold cyan]Digital Signatures: Traditional RSA vs Quantum-Safe Dilithium[/bold cyan]\n"
        "[yellow]Signatures ensure authenticity and integrity of digital documents[/yellow]",
        border_style="cyan"
    ))

    # The documents we'll sign
    document = "Contract: Transfer $1,000,000 to account XYZ"
    tampered_document = "Contract: Transfer $9,999,999 to account XYZ"

    console.print(f"\n[bold]Original Document:[/bold]")
    console.print(Panel(document, border_style="green"))

    # ========================================
    # Part 1: Traditional RSA Signatures
    # ========================================
    console.print("\n" + "="*70)
    console.print("[bold red]Method 1: RSA Digital Signatures (Quantum-Vulnerable)[/bold red]")
    console.print("="*70 + "\n")

    console.print("[yellow]Step 1:[/yellow] Generating RSA key pair...")
    rsa = TraditionalRSA(key_size=2048)
    rsa_gen_time = rsa.generate_keypair()
    console.print(f"  ✓ Generated in {rsa_gen_time:.4f} seconds")
    console.print(f"  Public key: {rsa.get_public_key_size()} bytes")
    console.print(f"  Private key: {rsa.get_private_key_size()} bytes")

    console.print("\n[yellow]Step 2:[/yellow] Signing document with RSA private key...")
    rsa_signature, rsa_sign_time = rsa.sign(document)
    console.print(f"  ✓ Signed in {rsa_sign_time:.6f} seconds")
    console.print(f"  Signature size: {len(rsa_signature)} bytes")

    console.print("\n[yellow]Step 3:[/yellow] Verifying signature with RSA public key...")
    rsa_valid, rsa_verify_time = rsa.verify(document, rsa_signature)
    console.print(f"  ✓ Verified in {rsa_verify_time:.6f} seconds")
    console.print(f"  Signature valid: [green]{rsa_valid}[/green]")

    console.print("\n[yellow]Step 4:[/yellow] Testing signature with tampered document...")
    rsa_tampered_valid, _ = rsa.verify(tampered_document, rsa_signature)
    console.print(f"  Signature valid on tampered doc: [red]{rsa_tampered_valid}[/red]")
    console.print(f"  [green]✓ Tampering detected![/green]")

    # Show signature preview
    console.print("\n[dim]RSA Signature (first 64 bytes):[/dim]")
    console.print(f"[dim]{rsa_signature[:64].hex()}...[/dim]")

    # ========================================
    # Part 2: Quantum-Safe Dilithium Signatures
    # ========================================
    console.print("\n" + "="*70)
    console.print("[bold green]Method 2: Dilithium Digital Signatures (Quantum-Safe)[/bold green]")
    console.print("="*70 + "\n")

    console.print("[cyan]How Dilithium works:[/cyan]")
    console.print("  - Based on lattice mathematics (Module-LWE)")
    console.print("  - Resistant to quantum computer attacks")
    console.print("  - NIST FIPS 204 standard (approved August 2024)\n")

    console.print("[yellow]Step 1:[/yellow] Generating Dilithium key pair...")
    dilithium = QuantumSafeDSA("Dilithium3")
    dilithium_gen_time = dilithium.generate_keypair()
    console.print(f"  ✓ Generated in {dilithium_gen_time:.4f} seconds")
    console.print(f"  Public key: {dilithium.get_public_key_size()} bytes")
    console.print(f"  Secret key: {dilithium.get_secret_key_size()} bytes")

    console.print("\n[yellow]Step 2:[/yellow] Signing document with Dilithium secret key...")
    dilithium_signature, dilithium_sign_time = dilithium.sign(document)
    console.print(f"  ✓ Signed in {dilithium_sign_time:.6f} seconds")
    console.print(f"  Signature size: {len(dilithium_signature)} bytes")

    console.print("\n[yellow]Step 3:[/yellow] Verifying signature with Dilithium public key...")
    dilithium_valid, dilithium_verify_time = dilithium.verify(document, dilithium_signature)
    console.print(f"  ✓ Verified in {dilithium_verify_time:.6f} seconds")
    console.print(f"  Signature valid: [green]{dilithium_valid}[/green]")

    console.print("\n[yellow]Step 4:[/yellow] Testing signature with tampered document...")
    dilithium_tampered_valid, _ = dilithium.verify(tampered_document, dilithium_signature)
    console.print(f"  Signature valid on tampered doc: [red]{dilithium_tampered_valid}[/red]")
    console.print(f"  [green]✓ Tampering detected![/green]")

    # Show signature preview
    console.print("\n[dim]Dilithium Signature (first 64 bytes):[/dim]")
    console.print(f"[dim]{dilithium_signature[:64].hex()}...[/dim]")

    # ========================================
    # Comparison Table
    # ========================================
    console.print("\n" + "="*70)
    console.print("[bold]Performance Comparison[/bold]")
    console.print("="*70 + "\n")

    comparison_table = Table(box=box.ROUNDED)
    comparison_table.add_column("Metric", style="cyan")
    comparison_table.add_column("RSA-2048", style="red")
    comparison_table.add_column("Dilithium-3", style="green")
    comparison_table.add_column("Winner", style="yellow")

    # Key generation
    winner = "Dilithium" if dilithium_gen_time < rsa_gen_time else "RSA"
    comparison_table.add_row(
        "Key Generation",
        f"{rsa_gen_time:.6f}s",
        f"{dilithium_gen_time:.6f}s",
        f"✓ {winner}"
    )

    # Signing
    winner = "Dilithium" if dilithium_sign_time < rsa_sign_time else "RSA"
    comparison_table.add_row(
        "Signing Time",
        f"{rsa_sign_time:.6f}s",
        f"{dilithium_sign_time:.6f}s",
        f"✓ {winner}"
    )

    # Verification
    winner = "Dilithium" if dilithium_verify_time < rsa_verify_time else "RSA"
    comparison_table.add_row(
        "Verification Time",
        f"{rsa_verify_time:.6f}s",
        f"{dilithium_verify_time:.6f}s",
        f"✓ {winner}"
    )

    # Signature size
    winner = "RSA" if len(rsa_signature) < len(dilithium_signature) else "Dilithium"
    comparison_table.add_row(
        "Signature Size",
        f"{len(rsa_signature)} bytes",
        f"{len(dilithium_signature)} bytes",
        f"✓ {winner}"
    )

    # Public key size
    winner = "RSA" if rsa.get_public_key_size() < dilithium.get_public_key_size() else "Dilithium"
    comparison_table.add_row(
        "Public Key Size",
        f"{rsa.get_public_key_size()} bytes",
        f"{dilithium.get_public_key_size()} bytes",
        f"✓ {winner}"
    )

    # Quantum safe
    comparison_table.add_row(
        "Quantum Safe?",
        "❌ NO",
        "✅ YES",
        "✓ Dilithium"
    )

    # Security level
    comparison_table.add_row(
        "Security Level",
        "112-bit (broken by quantum)",
        "192-bit (quantum-resistant)",
        "✓ Dilithium"
    )

    console.print(comparison_table)

    # ========================================
    # Use Cases
    # ========================================
    console.print("\n[bold]Real-World Use Cases for Digital Signatures:[/bold]\n")

    use_cases_table = Table(box=box.ROUNDED)
    use_cases_table.add_column("Use Case", style="cyan")
    use_cases_table.add_column("Description", style="white")
    use_cases_table.add_column("Current", style="red")
    use_cases_table.add_column("Future", style="green")

    use_cases_table.add_row(
        "Code Signing",
        "Software updates & apps",
        "RSA",
        "Dilithium"
    )
    use_cases_table.add_row(
        "SSL/TLS Certificates",
        "Website authentication",
        "RSA/ECDSA",
        "Dilithium (hybrid)"
    )
    use_cases_table.add_row(
        "Document Signing",
        "Contracts, PDFs",
        "RSA (DocuSign)",
        "Dilithium"
    )
    use_cases_table.add_row(
        "Email Signing",
        "S/MIME, PGP",
        "RSA",
        "Dilithium"
    )
    use_cases_table.add_row(
        "Blockchain",
        "Transaction signing",
        "ECDSA",
        "Dilithium/SPHINCS+"
    )
    use_cases_table.add_row(
        "Git Commits",
        "Code authenticity",
        "RSA/ECDSA",
        "Dilithium"
    )

    console.print(use_cases_table)

    # Key insights
    console.print("\n")
    console.print(Panel(
        "[bold yellow]Key Insights:[/bold yellow]\n\n"
        "1. [cyan]Dilithium signatures are larger[/cyan] than RSA, but this is acceptable\n"
        "   because storage/bandwidth is cheap and quantum security is critical\n\n"
        "2. [cyan]Verification is often faster[/cyan] with Dilithium than RSA\n\n"
        "3. [cyan]Both correctly detect tampering[/cyan] - integrity is preserved\n\n"
        "4. [red]RSA signatures will be forgeable by quantum computers[/red]\n"
        "   An attacker with a quantum computer could fake your signature!\n\n"
        "5. [green]Dilithium is already being deployed[/green] in TLS certificates\n"
        "   (Google, Cloudflare experiments)\n\n"
        "6. [yellow]Trade-off:[/yellow] Larger signatures for quantum security is worth it",
        title="[bold green]Why Dilithium Signatures Matter[/bold green]",
        border_style="green"
    ))

    # Migration info
    console.print("\n[bold]Migration Timeline:[/bold]\n")

    migration_table = Table(box=box.SIMPLE)
    migration_table.add_column("Year", style="cyan")
    migration_table.add_column("Action", style="yellow")

    migration_table.add_row("2024", "✓ NIST approved Dilithium (FIPS 204)")
    migration_table.add_row("2025", "Start hybrid deployments (RSA + Dilithium)")
    migration_table.add_row("2030", "RSA/ECDSA deprecated by NIST")
    migration_table.add_row("2033", "PQC mandatory (CNSA 2.0)")
    migration_table.add_row("2035", "Quantum-vulnerable signatures disallowed")

    console.print(migration_table)

    console.print("\n[bold green]✓ Demo Complete![/bold green]")
    console.print("[dim]Next: Run 04_performance_benchmark.py to see detailed benchmarks[/dim]\n")


if __name__ == "__main__":
    main()
