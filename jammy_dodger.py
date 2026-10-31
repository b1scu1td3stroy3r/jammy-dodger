import argparse
import sys
from rich.console import Console
from rich.table import Table

console = Console()

# Standard Java Serialization Magic Bytes
JAVA_MAGIC = b"\xac\xed\x00\x05"

def check_file(file_path: str):
    console.print(f"\n[bold green]JammyDodger[/bold green] [dim]Java Deserialisation Analyser v1.0.0[/dim]")
    console.print(f"Inspecting file: [bold cyan]{file_path}[/bold cyan]\n")

    try:
        with open(file_path, "rb") as f:
            header = f.read(4)
            data = f.read()
    except Exception as e:
        console.print(f"[bold red]File Read Error:[/bold red] {e}")
        sys.exit(1)

    table = Table(title="Payload Inspection Results")
    table.add_column("Property", style="cyan", no_wrap=True)
    table.add_column("Status / Value", style="bold")
    table.add_column("Security Context", style="dim")

    if header.startswith(JAVA_MAGIC):
        table.add_row("Magic Header", "[green]VALID (0xACED0005)[/green]", "Standard Java Serialisation Stream")
        table.add_row("Stream Size", f"{len(data) + 4} bytes", "Byte stream length")
        table.add_row("Vulnerability Risk", "[bold red]HIGH[/bold red]", "Vulnerable to arbitrary object injection if readObject() is unvalidated")
    else:
        table.add_row("Magic Header", "[red]INVALID[/red]", f"Found: {header.hex() if header else 'empty'}")

    console.print(table)
    console.print("\n[dim]Analysis complete.[/dim]\n")

def main():
    parser = argparse.ArgumentParser(description="JammyDodger - Java Deserialisation & CTF Exploit Helper")
    parser.add_argument("-f", "--file", required=True, help="Path to serialized file/payload to inspect")
    args = parser.parse_args()

    check_file(args.file)

if __name__ == "__main__":
    main()
