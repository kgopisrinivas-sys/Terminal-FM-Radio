import subprocess
import requests
import sys
import threading
import keyboard
import os
import time
from rich.console import Console
from rich.panel import Panel
from rich.layout import Layout
from rich.live import Live

# Initialize Rich Console
console = Console()

class RadioPlayer:
    def __init__(self):
        self.process = None

    def play(self, station):
        # Aesthetic UI Panel - Fix: Use valid colors like 'magenta'
        panel = Panel(
            f"[bold cyan]Now Playing:[/bold cyan] {station['name']}\n"
            "[yellow]Press ESC to stop and exit[/yellow]",
            title="[bold magenta]♫ FM Radio ♫[/bold magenta]",
            border_style="bold magenta"
        )
        console.print(panel)
        
        self.process = subprocess.Popen(["ffplay", "-nodisp", "-autoexit", station['url']], 
                                        stdout=subprocess.DEVNULL, 
                                        stderr=subprocess.DEVNULL)
        
        threading.Thread(target=self._monitor_keys, daemon=True).start()
        self.process.wait()

    def _monitor_keys(self):
        keyboard.wait('esc')
        console.print("\n[bold red]Stopping Radio... Goodbye![/bold red]")
        if self.process:
            self.process.terminate()
            os._exit(0)

def get_countries():
    url = "https://de1.api.radio-browser.info/json/countries"
    return requests.get(url, params={"hidebroken": True}).json()

def get_states(country):
    url = f"https://de1.api.radio-browser.info/json/states/{country}"
    return requests.get(url).json()

def search_stations(city):
    # The 'search' endpoint is more robust than 'bycity'
    url = "https://de1.api.radio-browser.info/json/stations/search"
    params = {
        "name": city,
        "limit": 20,
        "hidebroken": True
    }
    try:
        response = requests.get(url, params=params)
        response.raise_for_status()
        data = response.json()
        if not data:
            console.print(f"[bold red]DEBUG: No stations found for query: {city}[/bold red]")
        return data if isinstance(data, list) else []
    except Exception as e:
        console.print(f"[bold red]API Error:[/bold red] {e}")
        return []

def main():
    console.print(Panel("[bold magenta]Welcome to Terminal FM Radio AI[/bold magenta]", border_style="bold magenta"))
    
    favorites = [
        {"name": "Red FM 93.5 (India)", "url": "https://stream-174.zeno.fm/q97eczydqrhvv"}
    ]
    
    console.print("[bold yellow]Quick Access Favorites:[/bold yellow]")
    for idx, f in enumerate(favorites):
        console.print(f"[bold cyan]{idx + 1}[/bold cyan]. {f['name']}")
    console.print(f"[bold cyan]{len(favorites) + 1}[/bold cyan]. Search for new station")
    
    choice = int(console.input("[bold green]Select option:[/bold green] "))
    
    if choice <= len(favorites):
        player = RadioPlayer()
        player.play(favorites[choice-1])
        return

    # Standard Search
    city = console.input("[bold green]Enter City Name: [/bold green]")
    console.print(f"[bold yellow]Searching for stations in {city}...[/bold yellow]")
    stations = search_stations(city)
    
    if not stations:
        console.print("[bold red]No valid stations found.[/bold red]")
        return

    for idx, s in enumerate(stations):
        console.print(f"[bold cyan]{idx + 1}[/bold cyan]. {s['name']}")
    
    choice = int(console.input("[bold green]Select station index:[/bold green] ")) - 1
    player = RadioPlayer()
    player.play(stations[choice])

if __name__ == "__main__":
    main()
