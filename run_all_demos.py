"""
Run All Demos - Quick Start Script

This script runs all 5 demos in sequence.
Perfect for presentations or complete walkthroughs.
"""

import subprocess
import sys
import os
from rich.console import Console
from rich.panel import Panel
import time


def run_demo(demo_number, demo_name, demo_file):
    """Run a single demo with nice formatting."""
    console = Console()

    console.print("\n" + "="*70)
    console.print(Panel.fit(
        f"[bold cyan]Demo {demo_number}: {demo_name}[/bold cyan]",
        border_style="cyan"
    ))
    console.print("="*70)

    input("\nPress ENTER to start this demo...")

    try:
        subprocess.run([sys.executable, demo_file], check=True)
    except subprocess.CalledProcessError as e:
        console.print(f"\n[red]Error running demo: {e}[/red]")
        return False
    except KeyboardInterrupt:
        console.print("\n[yellow]Demo interrupted by user[/yellow]")
        return False

    return True


def main():
    console = Console()

    console.print(Panel.fit(
        "[bold green]Quantum-Safe Cryptography - Complete Demo Suite[/bold green]\n"
        "[yellow]This will run all 5 demos in sequence[/yellow]\n"
        "[cyan]You can press Ctrl+C at any time to exit[/cyan]",
        border_style="green"
    ))

    demos = [
        (1, "Key Size Comparison", "demos/01_key_comparison.py"),
        (2, "Encryption Demo", "demos/02_encryption_demo.py"),
        (3, "Digital Signatures", "demos/03_signature_demo.py"),
        (4, "Performance Benchmark", "demos/04_performance_benchmark.py"),
        (5, "Quantum Threat Visualization", "demos/05_quantum_threat_demo.py")
    ]

    console.print(f"\n[bold]Total demos to run: {len(demos)}[/bold]\n")

    for demo_num, demo_name, demo_file in demos:
        success = run_demo(demo_num, demo_name, demo_file)
        if not success:
            console.print("\n[yellow]Demo suite interrupted[/yellow]")
            break

        if demo_num < len(demos):
            console.print("\n[dim]Pausing before next demo...[/dim]")
            time.sleep(2)

    console.print("\n" + "="*70)
    console.print("[bold green]All demos completed![/bold green]")
    console.print("="*70 + "\n")

    console.print("[bold cyan]What you learned:[/bold cyan]")
    console.print("  ✓ RSA and ECC will be broken by quantum computers")
    console.print("  ✓ NIST has approved quantum-safe algorithms (Kyber, Dilithium)")
    console.print("  ✓ Migration deadline is 2030 (NIST) - 2035 (complete)")
    console.print("  ✓ Performance of PQC is competitive with traditional crypto")
    console.print("  ✓ The time to start migration is NOW\n")

    console.print("[bold yellow]Next steps:[/bold yellow]")
    console.print("  1. Install dependencies: pip install -r requirements.txt")
    console.print("  2. Run individual demos: python demos/01_key_comparison.py")
    console.print("  3. Explore the code in utils/ directory")
    console.print("  4. Integrate PQC into your own projects\n")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        console = Console()
        console.print("\n\n[yellow]Demo suite terminated by user[/yellow]\n")
        sys.exit(0)
