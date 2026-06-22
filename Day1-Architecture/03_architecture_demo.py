"""
Day 1 - Exercise 3: Architecture Visualization

This script visualizes the voice agent architecture and data flow.
It helps you understand how data moves through the system.
"""

import time
from datetime import datetime
from rich.console import Console
from rich.panel import Panel
from rich.progress import Progress, SpinnerColumn, TextColumn
from rich.table import Table
from rich.layout import Layout
from rich.live import Live
from rich import box


console = Console()


class ArchitectureDemo:
    """Demonstrates voice agent architecture with visual feedback."""
    
    def __init__(self):
        self.components = {
            'microphone': {'name': 'Microphone', 'status': 'idle', 'data': None},
            'vad': {'name': 'Voice Activity Detection', 'status': 'idle', 'data': None},
            'asr': {'name': 'Speech-to-Text (ASR)', 'status': 'idle', 'data': None},
            'llm': {'name': 'Large Language Model', 'status': 'idle', 'data': None},
            'tts': {'name': 'Text-to-Speech (TTS)', 'status': 'idle', 'data': None},
            'speaker': {'name': 'Speaker', 'status': 'idle', 'data': None}
        }
        
        self.pipeline_steps = [
            ('microphone', 'Raw Audio', 0.5),
            ('vad', 'Speech Segments', 0.2),
            ('asr', 'Text Transcript', 0.4),
            ('llm', 'Response Text', 1.0),
            ('tts', 'Audio Output', 0.6),
            ('speaker', 'Playback', 0.5)
        ]
    
    def create_architecture_diagram(self):
        """Create ASCII art architecture diagram."""
        diagram = """
        ┌─────────────────────────────────────────────────────────────┐
        │                    VOICE AGENT ARCHITECTURE                 │
        └─────────────────────────────────────────────────────────────┘
        
                            ┌─────────────┐
                            │  Microphone │
                            └──────┬──────┘
                                   │ Raw Audio (PCM)
                                   ▼
                            ┌─────────────┐
                            │     VAD     │ Voice Activity Detection
                            └──────┬──────┘
                                   │ Speech Segments
                                   ▼
                            ┌─────────────┐
                            │     ASR     │ Whisper / Faster-Whisper
                            └──────┬──────┘
                                   │ Text Transcript
                                   ▼
                            ┌─────────────┐
                            │     LLM     │ GPT-4 / Claude / Local
                            └──────┬──────┘
                                   │ Response Text
                                   ▼
                            ┌─────────────┐
                            │     TTS     │ Piper / ElevenLabs
                            └──────┬──────┘
                                   │ Audio Output (WAV)
                                   ▼
                            ┌─────────────┐
                            │   Speaker   │
                            └─────────────┘
        """
        return diagram
    
    def create_component_table(self):
        """Create a table showing component status."""
        table = Table(title="Component Status", box=box.ROUNDED)
        
        table.add_column("Component", style="cyan", no_wrap=True)
        table.add_column("Status", style="magenta")
        table.add_column("Data Type", style="green")
        table.add_column("Current Data", style="yellow")
        
        for comp_id, comp in self.components.items():
            status_emoji = {
                'idle': '⚪',
                'processing': '🔄',
                'complete': '✅',
                'error': '❌'
            }.get(comp['status'], '⚪')
            
            data_preview = str(comp['data'])[:30] if comp['data'] else '-'
            
            table.add_row(
                comp['name'],
                f"{status_emoji} {comp['status']}",
                self.get_data_type(comp_id),
                data_preview
            )
        
        return table
    
    def get_data_type(self, component_id):
        """Get the data type for each component."""
        data_types = {
            'microphone': 'Audio (PCM)',
            'vad': 'Audio Segments',
            'asr': 'Text',
            'llm': 'Text',
            'tts': 'Audio (WAV)',
            'speaker': 'Audio Output'
        }
        return data_types.get(component_id, 'Unknown')
    
    def simulate_pipeline(self):
        """Simulate data flowing through the pipeline."""
        console.clear()
        console.print(Panel(self.create_architecture_diagram(), 
                          title="Voice Agent Architecture", 
                          border_style="blue"))
        
        console.print("\n[bold cyan]Starting pipeline simulation...[/bold cyan]\n")
        
        # Simulate each step
        for component_id, data_description, duration in self.pipeline_steps:
            self.components[component_id]['status'] = 'processing'
            
            with Progress(
                SpinnerColumn(),
                TextColumn("[progress.description]{task.description}"),
                console=console
            ) as progress:
                task = progress.add_task(
                    f"[cyan]{self.components[component_id]['name']}[/cyan] processing...",
                    total=100
                )
                
                # Simulate processing
                for i in range(100):
                    progress.update(task, advance=1)
                    time.sleep(duration / 100)
            
            # Update component
            self.components[component_id]['status'] = 'complete'
            self.components[component_id]['data'] = self.generate_mock_data(component_id)
            
            console.print(f"✅ {self.components[component_id]['name']}: {data_description}")
            console.print(f"   Data: {self.components[component_id]['data']}\n")
        
        console.print("\n[bold green]Pipeline complete![/bold green]\n")
        
        # Show final status table
        console.print(self.create_component_table())
    
    def generate_mock_data(self, component_id):
        """Generate mock data for each component."""
        mock_data = {
            'microphone': '[Audio Buffer: 16kHz, 5s, 80KB]',
            'vad': '[Speech: 0.5s-4.2s]',
            'asr': '"Hello, how can you help me?"',
            'llm': '"I can assist with various tasks. What do you need?"',
            'tts': '[Audio Buffer: 22kHz, 3s, 132KB]',
            'speaker': '[Playing audio...]'
        }
        return mock_data.get(component_id, 'Data')
    
    def show_batch_vs_streaming(self):
        """Compare batch and streaming architectures."""
        console.clear()
        
        # Batch processing
        batch_table = Table(title="Batch Processing (Turn-Based)", box=box.ROUNDED)
        batch_table.add_column("Step", style="cyan")
        batch_table.add_column("Action", style="yellow")
        batch_table.add_column("Wait Time", style="red")
        
        batch_table.add_row("1", "User speaks (complete utterance)", "5s")
        batch_table.add_row("2", "ASR transcribes (full audio)", "0.5s")
        batch_table.add_row("3", "LLM generates (full response)", "1.5s")
        batch_table.add_row("4", "TTS synthesizes (full text)", "0.8s")
        batch_table.add_row("5", "Play audio (complete)", "3s")
        batch_table.add_row("", "[bold]TOTAL LATENCY[/bold]", "[bold red]10.8s[/bold red]")
        
        console.print(batch_table)
        console.print()
        
        # Streaming processing
        stream_table = Table(title="Streaming Processing (Real-Time)", box=box.ROUNDED)
        stream_table.add_column("Step", style="cyan")
        stream_table.add_column("Action", style="yellow")
        stream_table.add_column("Latency", style="green")
        
        stream_table.add_row("1", "User speaks → Partial transcripts", "0.2s")
        stream_table.add_row("2", "ASR streams (incremental)", "0.1s")
        stream_table.add_row("3", "LLM streams (token by token)", "0.5s")
        stream_table.add_row("4", "TTS streams (as generated)", "0.3s")
        stream_table.add_row("5", "Play audio (streaming)", "0.1s")
        stream_table.add_row("", "[bold]PERCEIVED LATENCY[/bold]", "[bold green]1.2s[/bold green]")
        
        console.print(stream_table)
        console.print()
        
        console.print("[bold]Key Differences:[/bold]")
        console.print("• Batch: Simple, higher latency, easier to debug")
        console.print("• Streaming: Complex, lower latency, more natural")
        console.print("• Streaming enables interruptions and barge-in")
    
    def show_latency_breakdown(self):
        """Show detailed latency breakdown."""
        console.clear()
        
        table = Table(title="Typical Latency Breakdown", box=box.ROUNDED)
        table.add_column("Component", style="cyan")
        table.add_column("Local", style="green")
        table.add_column("API", style="yellow")
        table.add_column("Notes", style="white")
        
        table.add_row("ASR (Whisper)", "200-500ms", "100-300ms", "Depends on audio length")
        table.add_row("LLM (GPT-4)", "N/A", "500-2000ms", "Varies with response length")
        table.add_row("LLM (Local)", "1000-3000ms", "N/A", "Depends on hardware")
        table.add_row("TTS (Piper)", "200-400ms", "N/A", "Fast, local")
        table.add_row("TTS (ElevenLabs)", "N/A", "300-800ms", "High quality")
        table.add_row("Network", "0ms", "50-200ms", "Per API call")
        table.add_row("[bold]Total (Local)[/bold]", "[bold green]1.4-3.9s[/bold green]", "", "")
        table.add_row("[bold]Total (API)[/bold]", "", "[bold yellow]1.0-3.3s[/bold yellow]", "")
        
        console.print(table)
        console.print()
        console.print("[bold]Optimization Strategies:[/bold]")
        console.print("1. Use faster models (Distil-Whisper, GPT-3.5)")
        console.print("2. Implement streaming where possible")
        console.print("3. Cache common responses")
        console.print("4. Optimize audio buffer sizes")
        console.print("5. Use local models for low latency")


def main():
    """Main function to run the architecture demo."""
    demo = ArchitectureDemo()
    
    while True:
        console.clear()
        console.print("\n[bold cyan]Voice Agent Architecture Demo[/bold cyan]\n")
        console.print("1. Show Architecture Diagram")
        console.print("2. Simulate Pipeline Flow")
        console.print("3. Compare Batch vs Streaming")
        console.print("4. Show Latency Breakdown")
        console.print("5. Exit")
        
        choice = console.input("\n[bold]Enter your choice (1-5):[/bold] ").strip()
        
        if choice == "1":
            console.clear()
            console.print(Panel(demo.create_architecture_diagram(), 
                              title="Voice Agent Architecture", 
                              border_style="blue"))
            console.input("\nPress Enter to continue...")
        
        elif choice == "2":
            demo.simulate_pipeline()
            console.input("\nPress Enter to continue...")
        
        elif choice == "3":
            demo.show_batch_vs_streaming()
            console.input("\nPress Enter to continue...")
        
        elif choice == "4":
            demo.show_latency_breakdown()
            console.input("\nPress Enter to continue...")
        
        elif choice == "5":
            console.print("\n[bold green]Goodbye![/bold green]\n")
            break
        
        else:
            console.print("[bold red]Invalid choice. Please enter 1-5.[/bold red]")
            time.sleep(1)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        console.print("\n\n[bold yellow]Demo interrupted by user.[/bold yellow]\n")

# Made with Bob
