import asyncio

import click
from dotenv import load_dotenv

from vwtools.pipeline import run


@click.group()
def cli():
    load_dotenv()


@cli.command()
@click.argument("video_path", type=click.Path(exists=False))
@click.option("--whisper-model", default="base", show_default=True, help="Whisper model size.")
@click.option("--output-dir", default="./output", show_default=True, help="Directory for output files.")
@click.option("--no-description", is_flag=True, help="Skip Claude description generation.")
@click.option("--dry-run", is_flag=True, help="Show what would happen without running anything.")
def process(video_path, whisper_model, output_dir, no_description, dry_run):
    options = {
        "whisper_model": whisper_model,
        "output_dir": output_dir,
        "no_description": no_description,
        "dry_run": dry_run,
    }
    asyncio.run(run(video_path, options))


@cli.command()
def version():
    click.echo("vwtools 0.1.0")
