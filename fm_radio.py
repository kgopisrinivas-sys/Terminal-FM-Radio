import subprocess
import requests
import sys
import threading
import keyboard
import os
from rich.console import Console
from rich.panel import Panel

# Initialize Rich Console
console = Console()

class RadioPlayer:
    """Handles audio playback and lifecycle management."""
    def __init__(self):
        self.process = None

    def play(self, station):
        # Display elegant UI panel
        panel = Panel(
            f"[bold cyan]Now Playing:[/bold cyan] {station['name']}\n"
            "[yellow]Press ESC to stop and exit[/yellow]",
            title="[bold magenta]♫ Terminal FM Radio ♫[/bold magenta]",
            border_style="bold magenta"
        )
        console.print(panel)
        
        # Start playback using ffplay
        self.process = subprocess.Popen(["ffplay", "-nodisp", "-autoexit", station['url']], 
                                        stdout=subprocess.DEVNULL, 
                                        stderr=subprocess.DEVNULL)
        
        # Monitor for exit key
        threading.Thread(target=self._monitor_keys, daemon=True).start()
        self.process.wait()

    def _monitor_keys(self):
        keyboard.wait('esc')
        console.print("\n[bold red]Stopping Radio... Goodbye![/bold red]")
        if self.process:
            self.process.terminate()
            os._exit(0)

def search_stations(query):
    """Search for radio stations by name (city, station name, or frequency)."""
    url = "https://de1.api.radio-browser.info/json/stations/search"
    params = {
        "name": query,
        "limit": 20,
        "hidebroken": True
    }
    try:
        response = requests.get(url, params=params)
        response.raise_for_status()
        data = response.json()
        return data if isinstance(data, list) else []
    except Exception as e:
        console.print(f"[bold red]API Error:[/bold red] {e}")
        return []

def main():
    console.print(Panel("[bold magenta]Welcome to Terminal FM Radio AI[/bold magenta]", border_style="bold magenta"))
    
    # User input for search
    query = console.input("[bold green]Enter City, Station Name, or Frequency: [/bold green]")
    
    console.print(f"[bold yellow]Searching for '{query}'...[/bold yellow]")
    stations = search_stations(query)
    
    if not stations:
        console.print("[bold red]No valid stations found. Please try a different query.[/bold red]")
        return

    # List results
    for idx, s in enumerate(stations):
        console.print(f"[bold cyan]{idx + 1}[/bold cyan]. {s['name']}")
    
    try:
        choice = int(console.input("[bold green]Select station index:[/bold green] ")) - 1
        if 0 <= choice < len(stations):
            player = RadioPlayer()
            player.play(stations[choice])
        else:
            console.print("[bold red]Invalid selection.[/bold red]")
    except ValueError:
        console.print("[bold red]Please enter a valid number.[/bold red]")

if __name__ == "__main__":
    main()
