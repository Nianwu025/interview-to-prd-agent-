"""
Interview-to-PRD Agent
======================
Transforms a single user interview transcript into a structured feature PRD
through a 3-step agentic pipeline:

  1. Insight Extraction   — pain points, goals, unmet needs
  2. Feature Recommendation — top-3 candidates (human-in-the-loop selection)
  3. PRD Generation        — structured, evidence-grounded PRD
"""

import argparse
import json
import sys
from datetime import datetime
from pathlib import Path

from dotenv import load_dotenv
from rich.console import Console
from rich.markdown import Markdown
from rich.panel import Panel
from rich.prompt import IntPrompt

from src.agent.insight_extractor import extract_insights
from src.agent.feature_recommender import recommend_features
from src.agent.prd_generator import generate_prd
from src.config import EXAMPLES_DIR, OUTPUT_DIR
from src.models.input_schema import AgentInput, ProductContext
from src.utils.renderer import (
    render_features_markdown,
    render_insights_markdown,
    render_prd_markdown,
)

load_dotenv()
console = Console()


def load_input(transcript_path: str, context_path: str) -> AgentInput:
    transcript = Path(transcript_path).read_text(encoding="utf-8")
    context_data = json.loads(Path(context_path).read_text(encoding="utf-8"))
    return AgentInput(
        context=ProductContext(**context_data),
        transcript=transcript,
    )


def save_output(filename: str, content: str) -> Path:
    path = OUTPUT_DIR / filename
    path.write_text(content, encoding="utf-8")
    return path


def run(agent_input: AgentInput) -> None:
    ctx = agent_input.context
    transcript = agent_input.transcript

    # ── Step 1: Insight Extraction ──────────────────────────────────
    console.print("\n")
    console.print(Panel("Step 1 / 3 — Extracting Interview Insights", style="bold cyan"))
    with console.status("[cyan]Analyzing transcript..."):
        insights = extract_insights(ctx, transcript)

    insights_md = render_insights_markdown(insights)
    save_output("01_insights.md", insights_md)
    save_output("01_insights.json", insights.model_dump_json(indent=2))
    console.print(Markdown(insights_md))
    console.print("[green]✓ Insights saved to output/01_insights.md\n")

    # ── Step 2: Feature Recommendation ──────────────────────────────
    console.print(Panel("Step 2 / 3 — Recommending Features", style="bold cyan"))
    with console.status("[cyan]Generating feature candidates..."):
        features = recommend_features(ctx, insights)

    features_md = render_features_markdown(features)
    save_output("02_features.md", features_md)
    save_output("02_features.json", features.model_dump_json(indent=2))
    console.print(Markdown(features_md))

    # ── Human-in-the-loop: Feature Selection ────────────────────────
    console.print(Panel("Your Turn — Select a Feature", style="bold yellow"))
    choice = IntPrompt.ask(
        "[bold]Which feature should we generate a PRD for? (1, 2, or 3)",
        choices=["1", "2", "3"],
    )
    selected = features.candidates[choice - 1]
    console.print(f"\n[green]✓ Selected: {selected.name}\n")

    # ── Step 3: PRD Generation ──────────────────────────────────────
    console.print(Panel("Step 3 / 3 — Generating PRD", style="bold cyan"))
    with console.status("[cyan]Writing PRD..."):
        prd = generate_prd(ctx, selected, insights)

    prd_md = render_prd_markdown(prd)
    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    prd_filename = f"03_prd_{ts}.md"
    save_output(prd_filename, prd_md)
    save_output(f"03_prd_{ts}.json", prd.model_dump_json(indent=2))
    console.print(Markdown(prd_md))
    console.print(f"[green]✓ PRD saved to output/{prd_filename}\n")

    console.print(Panel("Done! All outputs saved to the output/ directory.", style="bold green"))


def main():
    parser = argparse.ArgumentParser(
        description="Interview-to-PRD Agent: Transform user interviews into structured PRDs"
    )
    parser.add_argument(
        "--transcript",
        type=str,
        default=str(EXAMPLES_DIR / "sample_transcript.txt"),
        help="Path to interview transcript file",
    )
    parser.add_argument(
        "--context",
        type=str,
        default=str(EXAMPLES_DIR / "sample_context.json"),
        help="Path to product context JSON file",
    )
    args = parser.parse_args()

    console.print(
        Panel.fit(
            "[bold]Interview-to-PRD Agent[/bold]\n"
            "Transform user interview transcripts into structured feature PRDs\n\n"
            "Pipeline: Transcript → Insights → Features (pick one) → PRD",
            title="🤖 Agent",
            border_style="blue",
        )
    )

    try:
        agent_input = load_input(args.transcript, args.context)
        console.print(f"[dim]Product: {agent_input.context.product_name}")
        console.print(f"[dim]Transcript: {len(agent_input.transcript)} chars loaded\n")
        run(agent_input)
    except FileNotFoundError as e:
        console.print(f"[red]Error: File not found — {e}")
        sys.exit(1)
    except KeyboardInterrupt:
        console.print("\n[yellow]Interrupted by user.")
        sys.exit(0)
    except Exception as e:
        console.print(f"[red]Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
