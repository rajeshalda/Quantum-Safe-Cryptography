"""
Educational Demo - Works on All Platforms

This demo works even if liboqs-python fails to install.
It demonstrates the concepts and shows RSA examples.

NO EXTERNAL PQC LIBRARIES REQUIRED
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils.traditional_crypto import TraditionalRSA
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.tree import Tree
from rich import box
import time


def main():
    console = Console()

    # Header
    console.print(Panel.fit(
        "[bold cyan]Quantum-Safe Cryptography Educational Demo[/bold cyan]\n"
        "[yellow]Understanding the Quantum Threat and Post-Quantum Solutions[/yellow]\n"
        "[dim](Works on all platforms - no liboqs required)[/dim]",
        border_style="cyan"
    ))

    time.sleep(1)

    # ========================================
    # Part 1: The Current System (RSA)
    # ========================================
    console.print("\n" + "="*70)
    console.print("[bold red]Part 1: Current Encryption - RSA (Soon to be BROKEN)[/bold red]")
    console.print("="*70 + "\n")

    console.print("[yellow]Let's see how RSA works today...[/yellow]\n")

    rsa = TraditionalRSA(key_size=2048)
    console.print("[cyan]Generating RSA-2048 key pair...[/cyan]")
    gen_time = rsa.generate_keypair()

    info_table = Table(title="RSA-2048 Key Information", box=box.ROUNDED)
    info_table.add_column("Property", style="cyan")
    info_table.add_column("Value", style="yellow")

    info_table.add_row("Key Generation Time", f"{gen_time:.4f} seconds")
    info_table.add_row("Public Key Size", f"{rsa.get_public_key_size()} bytes")
    info_table.add_row("Private Key Size", f"{rsa.get_private_key_size()} bytes")
    info_table.add_row("Security Level (Classical)", "112-bit security")
    info_table.add_row("Security Level (Quantum)", "❌ BROKEN by Shor's algorithm")
    info_table.add_row("NIST Status", "🔴 Deprecated by 2030")

    console.print(info_table)

    # Test RSA encryption
    message = "Secret message: Quantum computers are coming!"
    console.print(f"\n[yellow]Testing RSA encryption...[/yellow]")
    console.print(f"Original message: [green]{message}[/green]")

    ciphertext, enc_time = rsa.encrypt(message)
    console.print(f"\n✓ Encrypted in {enc_time*1000000:.2f} microseconds")
    console.print(f"Ciphertext size: {len(ciphertext)} bytes")
    console.print(f"[dim]Ciphertext (hex): {ciphertext[:32].hex()}...[/dim]")

    decrypted, dec_time = rsa.decrypt(ciphertext)
    console.print(f"\n✓ Decrypted in {dec_time*1000000:.2f} microseconds")
    console.print(f"Recovered message: [green]{decrypted}[/green]")
    console.print(f"Successful: [bold green]{message == decrypted}[/bold green]")

    time.sleep(2)

    # ========================================
    # Part 2: The Quantum Threat
    # ========================================
    console.print("\n" + "="*70)
    console.print("[bold red]Part 2: Why Quantum Computers Break RSA[/bold red]")
    console.print("="*70 + "\n")

    threat_tree = Tree("[bold]The Quantum Threat[/bold]")

    rsa_branch = threat_tree.add("[red]How RSA Works Today")
    rsa_branch.add("Based on: Factoring large prime numbers (e.g., 2048-bit)")
    rsa_branch.add("Example: N = p × q (where p, q are secret primes)")
    rsa_branch.add("Classical computer: Would take billions of years to factor")

    quantum_branch = threat_tree.add("[magenta]Quantum Computer Attack")
    quantum_branch.add("Shor's Algorithm: Efficiently factors large numbers")
    quantum_branch.add("Uses quantum superposition & entanglement")
    quantum_branch.add("🔴 Can break RSA-2048 in ~8 hours with 4000 qubits")

    timeline_branch = threat_tree.add("[yellow]Timeline")
    timeline_branch.add("2024: Current quantum computers ~1000 qubits (noisy)")
    timeline_branch.add("2030-2035: Expected cryptographically relevant QC")
    timeline_branch.add("🔴 YOUR DATA TODAY will be decrypted in 10 years!")

    console.print(threat_tree)

    time.sleep(2)

    # ========================================
    # Part 3: The Solution - Post-Quantum Cryptography
    # ========================================
    console.print("\n" + "="*70)
    console.print("[bold green]Part 3: The Solution - Post-Quantum Cryptography[/bold green]")
    console.print("="*70 + "\n")

    console.print("[bold]NIST-Approved Algorithms (August 2024)[/bold]\n")

    pqc_table = Table(title="Post-Quantum Cryptography Standards", box=box.ROUNDED)
    pqc_table.add_column("Algorithm", style="cyan")
    pqc_table.add_column("Purpose", style="yellow")
    pqc_table.add_column("NIST Standard", style="green")
    pqc_table.add_column("Security Basis", style="magenta")
    pqc_table.add_column("Quantum Safe?", style="white")

    pqc_table.add_row(
        "ML-KEM\n(Kyber)",
        "Key Exchange\nEncryption",
        "FIPS 203",
        "Lattice-based\n(Module-LWE)",
        "✅ YES"
    )
    pqc_table.add_row(
        "ML-DSA\n(Dilithium)",
        "Digital\nSignatures",
        "FIPS 204",
        "Lattice-based\n(Module-LWE)",
        "✅ YES"
    )
    pqc_table.add_row(
        "SLH-DSA\n(SPHINCS+)",
        "Digital\nSignatures",
        "FIPS 205",
        "Hash-based\n(Stateless)",
        "✅ YES"
    )

    console.print(pqc_table)

    console.print("\n[bold green]Why These Are Quantum-Safe:[/bold green]\n")
    console.print("• Based on [cyan]different hard math problems[/cyan] (lattices, not factoring)")
    console.print("• [cyan]No known quantum algorithm[/cyan] breaks them efficiently")
    console.print("• Resistant to [cyan]both classical AND quantum[/cyan] attacks")
    console.print("• [cyan]8 years of global cryptanalysis[/cyan] by NIST competition")

    time.sleep(2)

    # ========================================
    # Part 4: Key Size Comparison
    # ========================================
    console.print("\n" + "="*70)
    console.print("[bold]Part 4: Key Size Comparison[/bold]")
    console.print("="*70 + "\n")

    comparison_table = Table(title="RSA vs Kyber Key Sizes (Theoretical)", box=box.ROUNDED)
    comparison_table.add_column("Algorithm", style="cyan")
    comparison_table.add_column("Security Level", style="yellow")
    comparison_table.add_column("Public Key", style="green")
    comparison_table.add_column("Private Key", style="blue")
    comparison_table.add_column("Quantum Safe?", style="red")

    comparison_table.add_row(
        "RSA-2048",
        "112-bit",
        "~450 bytes",
        "~1700 bytes",
        "❌ NO"
    )
    comparison_table.add_row(
        "RSA-3072",
        "128-bit",
        "~550 bytes",
        "~2400 bytes",
        "❌ NO"
    )
    comparison_table.add_section()
    comparison_table.add_row(
        "Kyber-512",
        "128-bit",
        "~800 bytes",
        "~1632 bytes",
        "✅ YES"
    )
    comparison_table.add_row(
        "Kyber-768",
        "192-bit",
        "~1184 bytes",
        "~2400 bytes",
        "✅ YES"
    )
    comparison_table.add_row(
        "Kyber-1024",
        "256-bit",
        "~1568 bytes",
        "~3168 bytes",
        "✅ YES"
    )

    console.print(comparison_table)

    console.print("\n[bold yellow]Key Insight:[/bold yellow]")
    console.print("Kyber keys are comparable in size to RSA, sometimes even smaller!")
    console.print("The myth that 'quantum-safe = huge keys' is FALSE.\n")

    time.sleep(2)

    # ========================================
    # Part 5: Migration Timeline
    # ========================================
    console.print("\n" + "="*70)
    console.print("[bold red]Part 5: URGENT - Migration Timeline[/bold red]")
    console.print("="*70 + "\n")

    timeline_table = Table(title="Post-Quantum Cryptography Migration Deadlines", box=box.ROUNDED)
    timeline_table.add_column("Year", style="cyan", no_wrap=True)
    timeline_table.add_column("Event", style="yellow")
    timeline_table.add_column("Status", style="white")

    timeline_table.add_row("2024", "NIST publishes FIPS 203, 204, 205", "✅ DONE")
    timeline_table.add_row("2025", "CNSA 2.0: PQC preferred", "[bold yellow]← WE ARE HERE[/bold yellow]")
    timeline_table.add_row("2025-2029", "Critical migration period", "[bold red]START NOW![/bold red]")
    timeline_table.add_row("2030", "NIST: RSA/ECDSA DEPRECATED", "🔴 Deadline approaching")
    timeline_table.add_row("2030-2035", "Quantum computers likely available", "⚠️ Data exposed")
    timeline_table.add_row("2033", "CNSA 2.0: PQC MANDATORY", "🔴 Required")
    timeline_table.add_row("2035", "Quantum-vulnerable crypto DISALLOWED", "🔴 Complete migration")

    console.print(timeline_table)

    console.print("\n[bold red]Why This Is Urgent:[/bold red]\n")
    console.print("1. [yellow]Migration takes 5-10 years[/yellow] for large organizations")
    console.print("2. [yellow]'Harvest now, decrypt later'[/yellow] attacks happening TODAY")
    console.print("3. [yellow]Your encrypted data from 2025[/yellow] will be readable in 2030")
    console.print("4. [yellow]Compliance deadlines[/yellow] are non-negotiable\n")

    time.sleep(2)

    # ========================================
    # Part 6: Real-World Impact
    # ========================================
    console.print("\n" + "="*70)
    console.print("[bold]Part 6: 'Harvest Now, Decrypt Later' Attack[/bold]")
    console.print("="*70 + "\n")

    risk_table = Table(title="Data at Risk", box=box.ROUNDED)
    risk_table.add_column("Data Type", style="cyan")
    risk_table.add_column("Sensitivity Period", style="yellow")
    risk_table.add_column("Risk Level", style="white")
    risk_table.add_column("Action Required", style="green")

    risk_table.add_row(
        "Government Secrets",
        "10-50 years",
        "🔴 CRITICAL",
        "Migrate NOW"
    )
    risk_table.add_row(
        "Military Communications",
        "20-30 years",
        "🔴 CRITICAL",
        "Migrate NOW"
    )
    risk_table.add_row(
        "Medical Records",
        "Lifetime",
        "🔴 CRITICAL",
        "Migrate NOW"
    )
    risk_table.add_row(
        "Financial Data",
        "5-10 years",
        "🟠 HIGH",
        "Plan migration"
    )
    risk_table.add_row(
        "Trade Secrets",
        "5-15 years",
        "🟠 HIGH",
        "Plan migration"
    )

    console.print(risk_table)

    console.print("\n[bold red]The Attack Scenario:[/bold red]")
    console.print("1. [yellow]TODAY:[/yellow] Adversaries intercept and store your encrypted traffic")
    console.print("2. [yellow]2030-2035:[/yellow] Quantum computers become available")
    console.print("3. [yellow]RESULT:[/yellow] All stored data is decrypted retroactively")
    console.print("4. [red]IMPACT:[/red] Secrets from 2025 are exposed in 2030!\n")

    time.sleep(2)

    # ========================================
    # Part 7: What To Do Next
    # ========================================
    console.print("\n" + "="*70)
    console.print("[bold green]Part 7: Action Plan - What To Do NOW[/bold green]")
    console.print("="*70 + "\n")

    action_tree = Tree("[bold]Quantum-Safe Migration Roadmap[/bold]")

    step1 = action_tree.add("[cyan]1. ASSESS (1-3 months)")
    step1.add("Inventory all cryptographic systems")
    step1.add("Identify RSA/ECC usage (TLS, VPN, signatures)")
    step1.add("Assess vendor PQC support")
    step1.add("Prioritize by risk level")

    step2 = action_tree.add("[cyan]2. PLAN (3-6 months)")
    step2.add("Create migration timeline")
    step2.add("Budget allocation")
    step2.add("Staff training on PQC")
    step2.add("Choose hybrid vs pure PQC approach")

    step3 = action_tree.add("[cyan]3. PILOT (6-12 months)")
    step3.add("Deploy PQC in test environment")
    step3.add("Test Kyber for key exchange")
    step3.add("Test Dilithium for signatures")
    step3.add("Performance validation")

    step4 = action_tree.add("[cyan]4. DEPLOY (1-3 years)")
    step4.add("Roll out to low-risk systems first")
    step4.add("Hybrid mode (PQC + traditional)")
    step4.add("Monitor and optimize")
    step4.add("Gradual expansion")

    step5 = action_tree.add("[cyan]5. COMPLETE (by 2030)")
    step5.add("100% quantum-safe deployment")
    step5.add("Deprecate RSA/ECDSA")
    step5.add("Compliance validation")
    step5.add("Ongoing monitoring")

    console.print(action_tree)

    time.sleep(2)

    # ========================================
    # Final Summary
    # ========================================
    console.print("\n" + "="*70)
    console.print("[bold]SUMMARY[/bold]")
    console.print("="*70 + "\n")

    console.print(Panel(
        "[bold red]THE THREAT:[/bold red]\n"
        "• RSA & ECC will be broken by quantum computers (2030-2035)\n"
        "• Adversaries are storing encrypted data NOW to decrypt later\n"
        "• Your secrets from TODAY will be exposed in 10 years\n\n"
        "[bold yellow]THE SOLUTION:[/bold yellow]\n"
        "• ML-KEM (Kyber) - Quantum-safe key exchange [NIST FIPS 203]\n"
        "• ML-DSA (Dilithium) - Quantum-safe signatures [NIST FIPS 204]\n"
        "• Proven secure through 8 years of global analysis\n\n"
        "[bold green]THE TIMELINE:[/bold green]\n"
        "• 2025: START NOW\n"
        "• 2030: RSA deprecated (5 years left!)\n"
        "• 2035: Migration complete (10 years left)\n\n"
        "[bold cyan]NEXT STEPS:[/bold cyan]\n"
        "1. Audit your crypto systems\n"
        "2. Create migration plan\n"
        "3. Start pilot deployments\n"
        "4. Complete by 2030",
        title="[bold white on red] ⚠️  URGENT: ACT NOW  ⚠️ [/bold white on red]",
        border_style="red"
    ))

    console.print("\n[bold green]✓ Educational Demo Complete![/bold green]\n")

    console.print("[bold cyan]Resources to Learn More:[/bold cyan]")
    console.print("• NIST PQC: https://csrc.nist.gov/projects/post-quantum-cryptography")
    console.print("• CRYSTALS: https://pq-crystals.org/")
    console.print("• Open Quantum Safe: https://openquantumsafe.org/\n")

    console.print("[bold yellow]To see actual PQC implementation:[/bold yellow]")
    console.print("• Use Linux or WSL where liboqs-python installs properly")
    console.print("• Check WINDOWS_SETUP.md for installation help")
    console.print("• Explore the code in utils/ to understand implementation\n")


if __name__ == "__main__":
    main()
