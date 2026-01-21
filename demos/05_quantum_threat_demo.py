"""
Demo 5: Quantum Threat Visualization

This demo explains and visualizes:
- How quantum computers threaten current encryption
- Shor's algorithm and Grover's algorithm
- "Harvest now, decrypt later" attacks
- Migration timeline and urgency

Educational demonstration of why we need quantum-safe cryptography NOW.
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.tree import Tree
from rich import box
import time


def animate_text(console, text, delay=0.03):
    """Animate text output character by character."""
    for char in text:
        console.print(char, end="")
        time.sleep(delay)
    console.print()


def main():
    console = Console()

    # Header
    console.print(Panel.fit(
        "[bold red]The Quantum Threat: Why We Need to Act NOW[/bold red]\n"
        "[yellow]Understanding the timeline and impact of quantum computing on cryptography[/yellow]",
        border_style="red"
    ))

    time.sleep(1)

    # ========================================
    # Part 1: Current Encryption - How it Works
    # ========================================
    console.print("\n" + "="*70)
    console.print("[bold cyan]Part 1: How Current Encryption Works[/bold cyan]")
    console.print("="*70 + "\n")

    tree = Tree("[bold]Current Cryptography Security[/bold]")

    rsa_branch = tree.add("[red]RSA Encryption")
    rsa_branch.add("[yellow]Based on:[/yellow] Factoring large numbers (e.g., 2048-bit)")
    rsa_branch.add("[yellow]Security:[/yellow] Classical computers need billions of years")
    rsa_branch.add("[red]Quantum threat:[/red] Shor's algorithm breaks it in hours!")

    ecc_branch = tree.add("[red]Elliptic Curve Cryptography (ECC)")
    ecc_branch.add("[yellow]Based on:[/yellow] Discrete logarithm problem")
    ecc_branch.add("[yellow]Security:[/yellow] Very strong against classical computers")
    ecc_branch.add("[red]Quantum threat:[/red] Also broken by Shor's algorithm!")

    aes_branch = tree.add("[yellow]AES Symmetric Encryption")
    aes_branch.add("[yellow]Based on:[/yellow] Substitution-permutation network")
    aes_branch.add("[yellow]Security:[/yellow] Brute force resistant")
    aes_branch.add("[orange1]Quantum threat:[/orange1] Weakened by Grover's algorithm (but still usable)")

    console.print(tree)

    time.sleep(2)

    # ========================================
    # Part 2: Quantum Computing Power
    # ========================================
    console.print("\n" + "="*70)
    console.print("[bold cyan]Part 2: What Makes Quantum Computers So Powerful?[/bold cyan]")
    console.print("="*70 + "\n")

    quantum_table = Table(title="Classical vs Quantum Computing", box=box.ROUNDED)
    quantum_table.add_column("Aspect", style="cyan")
    quantum_table.add_column("Classical Computer", style="yellow")
    quantum_table.add_column("Quantum Computer", style="magenta")

    quantum_table.add_row(
        "Basic Unit",
        "Bit (0 or 1)",
        "Qubit (0, 1, or superposition)"
    )
    quantum_table.add_row(
        "State",
        "One state at a time",
        "Multiple states simultaneously"
    )
    quantum_table.add_row(
        "Processing",
        "Sequential",
        "Parallel (exponential)"
    )
    quantum_table.add_row(
        "RSA-2048 Cracking",
        "~300 trillion years",
        "~8 hours (estimated)"
    )
    quantum_table.add_row(
        "Factoring 2048-bit",
        "Infeasible",
        "~20 million qubits needed"
    )

    console.print(quantum_table)

    console.print("\n[bold yellow]Key Insight:[/bold yellow]")
    console.print("A quantum computer with ~4000 logical qubits can break RSA-2048 in hours.")
    console.print("Current quantum computers have ~1000 qubits (but with high error rates).")
    console.print("[bold red]Expected breakthrough: 2030-2035[/bold red]\n")

    time.sleep(2)

    # ========================================
    # Part 3: Shor's Algorithm
    # ========================================
    console.print("\n" + "="*70)
    console.print("[bold red]Part 3: Shor's Algorithm - The RSA Killer[/bold red]")
    console.print("="*70 + "\n")

    console.print("[bold]How Shor's Algorithm Works:[/bold]\n")

    shor_steps = [
        ("Step 1", "Pick random number a < N (N is the number to factor)"),
        ("Step 2", "Use quantum computer to find period r of function f(x) = a^x mod N"),
        ("Step 3", "Quantum Fourier Transform finds r exponentially faster"),
        ("Step 4", "Use r to compute factors: gcd(a^(r/2) ± 1, N)"),
        ("Step 5", "BOOM! RSA private key recovered")
    ]

    for step, description in shor_steps:
        console.print(f"[cyan]{step}:[/cyan] {description}")
        time.sleep(0.5)

    console.print("\n[bold red]Impact:[/bold red]")
    console.print("  • RSA: [red]BROKEN[/red]")
    console.print("  • DSA: [red]BROKEN[/red]")
    console.print("  • ECDSA: [red]BROKEN[/red]")
    console.print("  • Diffie-Hellman: [red]BROKEN[/red]")
    console.print("  • All public-key crypto based on factoring/discrete log: [red]BROKEN[/red]\n")

    time.sleep(2)

    # ========================================
    # Part 4: Harvest Now, Decrypt Later
    # ========================================
    console.print("\n" + "="*70)
    console.print("[bold red]Part 4: 'Harvest Now, Decrypt Later' Attack[/bold red]")
    console.print("="*70 + "\n")

    console.print("[bold yellow]The Attack Scenario:[/bold yellow]\n")

    timeline_tree = Tree("[bold]HNDL Attack Timeline[/bold]")

    now_branch = timeline_tree.add("[yellow]TODAY (2025)")
    now_branch.add("❌ Adversaries intercept and store encrypted communications")
    now_branch.add("❌ Capture TLS traffic, VPN data, encrypted emails")
    now_branch.add("❌ Store encrypted government secrets, trade secrets, health records")

    future_branch = timeline_tree.add("[red]2030-2035 (When quantum computers arrive)")
    future_branch.add("💥 Decrypt ALL previously captured data")
    future_branch.add("💥 Expose secrets from 5-10 years ago")
    future_branch.add("💥 Long-term sensitive data compromised")

    console.print(timeline_tree)

    console.print("\n[bold red]What's at Risk:[/bold red]\n")

    risk_table = Table(box=box.SIMPLE)
    risk_table.add_column("Data Type", style="cyan")
    risk_table.add_column("Sensitivity Duration", style="yellow")
    risk_table.add_column("Risk Level", style="red")

    risk_table.add_row("Government Secrets", "10-50 years", "🔴 CRITICAL")
    risk_table.add_row("Military Communications", "20-30 years", "🔴 CRITICAL")
    risk_table.add_row("Medical Records", "Lifetime", "🔴 CRITICAL")
    risk_table.add_row("Financial Data", "5-10 years", "🟠 HIGH")
    risk_table.add_row("Trade Secrets", "5-15 years", "🟠 HIGH")
    risk_table.add_row("Personal Communications", "Varies", "🟡 MEDIUM")

    console.print(risk_table)

    console.print("\n[bold yellow]This is happening RIGHT NOW![/bold yellow]")
    console.print("Nation-states and sophisticated adversaries are already harvesting encrypted traffic.\n")

    time.sleep(2)

    # ========================================
    # Part 5: Migration Timeline
    # ========================================
    console.print("\n" + "="*70)
    console.print("[bold green]Part 5: The Migration Timeline - Why Act NOW[/bold green]")
    console.print("="*70 + "\n")

    timeline_table = Table(title="Post-Quantum Cryptography Migration Timeline", box=box.ROUNDED)
    timeline_table.add_column("Year", style="cyan", no_wrap=True)
    timeline_table.add_column("Event", style="yellow")
    timeline_table.add_column("Action Required", style="green")

    timeline_table.add_row(
        "2016",
        "NIST announces PQC competition",
        "Research begins"
    )
    timeline_table.add_row(
        "2022",
        "NIST announces winners",
        "Standardization process"
    )
    timeline_table.add_row(
        "2024",
        "✓ NIST publishes FIPS 203, 204, 205",
        "[bold]Standards available NOW[/bold]"
    )
    timeline_table.add_row(
        "2025",
        "CNSA 2.0 prefers PQC",
        "[bold red]START MIGRATION[/bold red]"
    )
    timeline_table.add_row(
        "2026-2029",
        "Critical migration period",
        "[bold red]DEPLOY QUANTUM-SAFE[/bold red]"
    )
    timeline_table.add_row(
        "2030",
        "🔴 RSA/ECDSA DEPRECATED (NIST)",
        "[bold red]NO MORE RSA![/bold red]"
    )
    timeline_table.add_row(
        "2030-2035",
        "⚠️ Quantum computers likely available",
        "Too late to start migration!"
    )
    timeline_table.add_row(
        "2033",
        "CNSA 2.0 MANDATES PQC",
        "Compliance required"
    )
    timeline_table.add_row(
        "2035",
        "🔴 Quantum-vulnerable crypto DISALLOWED",
        "Migration must be complete"
    )

    console.print(timeline_table)

    console.print("\n[bold yellow]Migration takes 5-10 years for large organizations![/bold yellow]")
    console.print("You need to start NOW to be ready before quantum computers arrive.\n")

    time.sleep(2)

    # ========================================
    # Part 6: The Solution - Post-Quantum Cryptography
    # ========================================
    console.print("\n" + "="*70)
    console.print("[bold green]Part 6: The Solution - Post-Quantum Cryptography[/bold green]")
    console.print("="*70 + "\n")

    pqc_table = Table(title="NIST-Approved PQC Algorithms", box=box.ROUNDED)
    pqc_table.add_column("Algorithm", style="cyan")
    pqc_table.add_column("Purpose", style="yellow")
    pqc_table.add_column("NIST Standard", style="green")
    pqc_table.add_column("Based On", style="magenta")

    pqc_table.add_row(
        "ML-KEM (Kyber)",
        "Key Exchange",
        "FIPS 203",
        "Lattice (Module-LWE)"
    )
    pqc_table.add_row(
        "ML-DSA (Dilithium)",
        "Digital Signatures",
        "FIPS 204",
        "Lattice (Module-LWE)"
    )
    pqc_table.add_row(
        "SLH-DSA (SPHINCS+)",
        "Signatures (stateless)",
        "FIPS 205",
        "Hash-based"
    )
    pqc_table.add_row(
        "FN-DSA (FALCON)",
        "Signatures (compact)",
        "FIPS 206 (soon)",
        "Lattice (NTRU)"
    )

    console.print(pqc_table)

    console.print("\n[bold green]Why These Algorithms are Safe:[/bold green]\n")
    console.print("• [cyan]Based on hard mathematical problems[/cyan] (lattices, hashes)")
    console.print("• [cyan]No known quantum algorithm[/cyan] breaks them efficiently")
    console.print("• [cyan]Resistant to both[/cyan] classical AND quantum attacks")
    console.print("• [cyan]Vetted by global experts[/cyan] through NIST competition")
    console.print("• [cyan]Already being deployed[/cyan] by Google, Cloudflare, AWS\n")

    time.sleep(2)

    # ========================================
    # Final Summary
    # ========================================
    console.print("\n" + "="*70)
    console.print("[bold]SUMMARY: The Quantum Threat is Real and Immediate[/bold]")
    console.print("="*70 + "\n")

    console.print(Panel(
        "[bold red]THE THREAT:[/bold red]\n"
        "• Quantum computers will break RSA/ECC by 2030-2035\n"
        "• Adversaries are harvesting encrypted data RIGHT NOW\n"
        "• Your secrets from TODAY will be exposed in 10 years\n\n"
        "[bold yellow]THE TIMELINE:[/bold yellow]\n"
        "• 2024: NIST standards published ✓\n"
        "• 2025: Start migration NOW\n"
        "• 2030: RSA deprecated\n"
        "• 2035: Migration must be complete\n\n"
        "[bold green]THE SOLUTION:[/bold green]\n"
        "• Use ML-KEM (Kyber) for key exchange\n"
        "• Use ML-DSA (Dilithium) for signatures\n"
        "• Hybrid mode (PQC + traditional) for transition\n"
        "• Start implementation TODAY\n\n"
        "[bold cyan]THE ACTION:[/bold cyan]\n"
        "1. Audit your crypto usage\n"
        "2. Plan migration strategy\n"
        "3. Deploy quantum-safe algorithms\n"
        "4. Test and validate\n"
        "5. Complete migration by 2030",
        title="[bold white on red] URGENT: ACT NOW! [/bold white on red]",
        border_style="red"
    ))

    console.print("\n[bold green]✓ All Demos Complete![/bold green]")
    console.print("\n[bold yellow]Next Steps:[/bold yellow]")
    console.print("1. Review the code in utils/ to understand implementation")
    console.print("2. Experiment with different security levels")
    console.print("3. Integrate PQC into your own projects")
    console.print("4. Share this demo with your team\n")

    console.print("[bold cyan]Resources:[/bold cyan]")
    console.print("• NIST PQC: https://csrc.nist.gov/projects/post-quantum-cryptography")
    console.print("• Open Quantum Safe: https://openquantumsafe.org/")
    console.print("• CRYSTALS: https://pq-crystals.org/\n")


if __name__ == "__main__":
    main()
