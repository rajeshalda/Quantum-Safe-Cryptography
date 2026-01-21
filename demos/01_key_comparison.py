"""
Demo 1: Key Size Comparison

This demo visually compares the key sizes between:
- Traditional RSA (quantum-vulnerable)
- ML-KEM/Kyber (quantum-safe)

You'll see that quantum-safe algorithms often have SMALLER keys
than traditional RSA for equivalent security levels!
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils.traditional_crypto import TraditionalRSA
from utils.quantum_safe_crypto import QuantumSafeKEM
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich import box


def create_visual_bar(size_bytes, max_size, width=50):
    """Create a visual bar representation of size."""
    filled = int((size_bytes / max_size) * width)
    bar = "█" * filled + "░" * (width - filled)
    return bar


def main():
    console = Console()

    # Header
    console.print(Panel.fit(
        "[bold cyan]Key Size Comparison: Traditional vs Quantum-Safe[/bold cyan]\n"
        "[yellow]Why this matters:[/yellow] Smaller keys = faster transmission, less storage",
        border_style="cyan"
    ))

    console.print("\n[bold]Generating cryptographic keys...[/bold]\n")

    # Generate RSA keys
    console.print("[yellow]1. Traditional RSA (Quantum-Vulnerable)[/yellow]")
    rsa_2048 = TraditionalRSA(key_size=2048)
    rsa_2048.generate_keypair()

    rsa_3072 = TraditionalRSA(key_size=3072)
    rsa_3072.generate_keypair()

    # Generate Kyber keys
    console.print("[green]2. ML-KEM/Kyber (Quantum-Safe)[/green]")
    kyber_512 = QuantumSafeKEM("Kyber512")
    kyber_512.generate_keypair()

    kyber_768 = QuantumSafeKEM("Kyber768")
    kyber_768.generate_keypair()

    kyber_1024 = QuantumSafeKEM("Kyber1024")
    kyber_1024.generate_keypair()

    # Create comparison table
    table = Table(title="\n[bold]Public Key Size Comparison[/bold]", box=box.ROUNDED)

    table.add_column("Algorithm", style="cyan", no_wrap=True)
    table.add_column("Security Level", style="yellow")
    table.add_column("Public Key Size", style="green")
    table.add_column("Quantum Safe?", style="magenta")
    table.add_column("Visual Size", style="white")

    # Find max size for visual scaling
    all_sizes = [
        rsa_2048.get_public_key_size(),
        rsa_3072.get_public_key_size(),
        kyber_512.get_public_key_size(),
        kyber_768.get_public_key_size(),
        kyber_1024.get_public_key_size()
    ]
    max_size = max(all_sizes)

    # Add RSA rows
    table.add_row(
        "RSA-2048",
        "112-bit",
        f"{rsa_2048.get_public_key_size()} bytes",
        "❌ NO",
        create_visual_bar(rsa_2048.get_public_key_size(), max_size)
    )
    table.add_row(
        "RSA-3072",
        "128-bit",
        f"{rsa_3072.get_public_key_size()} bytes",
        "❌ NO",
        create_visual_bar(rsa_3072.get_public_key_size(), max_size)
    )

    table.add_section()

    # Add Kyber rows
    table.add_row(
        "Kyber-512",
        "128-bit",
        f"{kyber_512.get_public_key_size()} bytes",
        "✅ YES",
        create_visual_bar(kyber_512.get_public_key_size(), max_size)
    )
    table.add_row(
        "Kyber-768",
        "192-bit",
        f"{kyber_768.get_public_key_size()} bytes",
        "✅ YES",
        create_visual_bar(kyber_768.get_public_key_size(), max_size)
    )
    table.add_row(
        "Kyber-1024",
        "256-bit",
        f"{kyber_1024.get_public_key_size()} bytes",
        "✅ YES",
        create_visual_bar(kyber_1024.get_public_key_size(), max_size)
    )

    console.print(table)

    # Private Key Comparison
    table2 = Table(title="\n[bold]Private/Secret Key Size Comparison[/bold]", box=box.ROUNDED)

    table2.add_column("Algorithm", style="cyan", no_wrap=True)
    table2.add_column("Security Level", style="yellow")
    table2.add_column("Private Key Size", style="green")
    table2.add_column("Visual Size", style="white")

    # Find max size for visual scaling
    all_private_sizes = [
        rsa_2048.get_private_key_size(),
        rsa_3072.get_private_key_size(),
        kyber_512.get_secret_key_size(),
        kyber_768.get_secret_key_size(),
        kyber_1024.get_secret_key_size()
    ]
    max_private_size = max(all_private_sizes)

    # Add RSA rows
    table2.add_row(
        "RSA-2048",
        "112-bit",
        f"{rsa_2048.get_private_key_size()} bytes",
        create_visual_bar(rsa_2048.get_private_key_size(), max_private_size)
    )
    table2.add_row(
        "RSA-3072",
        "128-bit",
        f"{rsa_3072.get_private_key_size()} bytes",
        create_visual_bar(rsa_3072.get_private_key_size(), max_private_size)
    )

    table2.add_section()

    # Add Kyber rows
    table2.add_row(
        "Kyber-512",
        "128-bit",
        f"{kyber_512.get_secret_key_size()} bytes",
        create_visual_bar(kyber_512.get_secret_key_size(), max_private_size)
    )
    table2.add_row(
        "Kyber-768",
        "192-bit",
        f"{kyber_768.get_secret_key_size()} bytes",
        create_visual_bar(kyber_768.get_secret_key_size(), max_private_size)
    )
    table2.add_row(
        "Kyber-1024",
        "256-bit",
        f"{kyber_1024.get_secret_key_size()} bytes",
        create_visual_bar(kyber_1024.get_secret_key_size(), max_private_size)
    )

    console.print(table2)

    # Key insights
    console.print("\n" + "="*70)
    console.print(Panel(
        "[bold yellow]Key Insights:[/bold yellow]\n\n"
        "1. [cyan]Kyber-512[/cyan] provides [bold]128-bit security[/bold] (same as RSA-3072) "
        "with [green]much smaller keys[/green]\n\n"
        "2. [cyan]Kyber-768[/cyan] provides [bold]192-bit security[/bold] - "
        "[red]NIST Level 3 recommended[/red]\n\n"
        "3. Quantum-safe doesn't mean bigger keys - it means [green]smarter math[/green]!\n\n"
        "4. [red]RSA will be deprecated by 2030[/red] - "
        "Start planning migration now",
        title="[bold green]Why Switch to Quantum-Safe?[/bold green]",
        border_style="green"
    ))

    # Security comparison
    console.print("\n[bold]Security Information:[/bold]\n")

    rsa_info = rsa_3072.get_security_info()
    kyber_info = kyber_768.get_security_info()

    security_table = Table(box=box.SIMPLE)
    security_table.add_column("Property", style="cyan")
    security_table.add_column("RSA-3072", style="red")
    security_table.add_column("Kyber-768", style="green")

    security_table.add_row("Quantum Safe", "❌ NO", "✅ YES")
    security_table.add_row("Based On", rsa_info['based_on'], kyber_info['based_on'])
    security_table.add_row("Vulnerable To", rsa_info['vulnerable_to'], kyber_info['resistant_to'])
    security_table.add_row("NIST Status", rsa_info['deprecated_by'], kyber_info['nist_standard'])
    security_table.add_row("Security Bits", str(rsa_info['security_bits']), str(kyber_info['security_bits']))

    console.print(security_table)

    console.print("\n[bold green]✓ Demo Complete![/bold green]")
    console.print("[dim]Next: Run 02_encryption_demo.py to see encryption in action[/dim]\n")


if __name__ == "__main__":
    main()
