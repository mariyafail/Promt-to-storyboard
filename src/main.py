import os
import re
import sys
from datetime import datetime
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

try:
    from src.generator import generate_storyboard
except ImportError:
    from generator import generate_storyboard

console = Console()

def get_next_storyboard_filename(output_dir: str = "output") -> str:
    """
    Generates a sequential filename for the current date:
    Format: storyboard_YYYY-MM-DD_XXX.json (e.g., storyboard_2026-12-26_001.json)
    """
    os.makedirs(output_dir, exist_ok=True)
    today_str = datetime.now().strftime("%Y-%m-%d")
    pattern = re.compile(rf"^storyboard_{re.escape(today_str)}_(\d+)\.json$")
    
    max_index = 0
    for filename in os.listdir(output_dir):
        match = pattern.match(filename)
        if match:
            index = int(match.group(1))
            if index > max_index:
                max_index = index

    next_index = max_index + 1
    return f"storyboard_{today_str}_{next_index:03d}.json"

def main():
    console.print(Panel.fit("[bold cyan]Prompt-to-Storyboard Generator[/bold cyan]\nTurn your video ideas into structured generative video prompts.", border_style="cyan"))

    # Get input from user
    video_idea = console.input("[bold yellow]Enter your short video idea:[/bold yellow] ").strip()
    if not video_idea:
        console.print("[bold red]Error: Video idea cannot be empty.[/bold red]")
        sys.exit(1)

    aspect_ratio = console.input("[bold yellow]Enter aspect ratio (default '16:9'):[/bold yellow] ").strip()
    if not aspect_ratio:
        aspect_ratio = "16:9"

    console.print(f"\n[bold green]Generating storyboard for:[/bold green] {video_idea} ([cyan]{aspect_ratio}[/cyan])...")

    try:
        storyboard = generate_storyboard(video_idea, aspect_ratio)
    except Exception as e:
        console.print(f"[bold red]Error during generation:[/bold red] {e}")
        sys.exit(1)

    # Print clean summary
    console.print(Panel(f"[bold]Title:[/bold] {storyboard.title}\n[bold]Aspect Ratio:[/bold] {storyboard.aspect_ratio}\n[bold]Total Scenes:[/bold] {len(storyboard.scenes)}", title="Storyboard Summary", border_style="green"))

    table = Table(title="Scenes Breakdown", show_lines=True)
    table.add_column("Scene", style="cyan", justify="center")
    table.add_column("Duration", style="magenta", justify="center")
    table.add_column("Visual Prompt", style="white")
    table.add_column("Camera Motion", style="yellow")
    table.add_column("Lighting & Mood", style="green")
    table.add_column("Negative Prompt", style="red")

    for scene in storyboard.scenes:
        table.add_row(
            str(scene.scene_number),
            f"{scene.duration_seconds}s",
            scene.visual_prompt,
            scene.camera_motion,
            scene.lighting_and_mood,
            scene.negative_prompt
        )

    console.print(table)

    # Save to output/storyboard_YYYY-MM-DD_XXX.json
    output_dir = "output"
    filename = get_next_storyboard_filename(output_dir)
    output_path = os.path.join(output_dir, filename)

    with open(output_path, "w", encoding="utf-8") as f:
        f.write(storyboard.model_dump_json(indent=2))

    console.print(f"\n[bold green]Storyboard successfully saved to[/bold green] [cyan]{output_path}[/cyan]")

if __name__ == "__main__":
    main()

