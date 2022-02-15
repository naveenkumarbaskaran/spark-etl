"""CLI entry point."""
import click
import yaml
from spark_etl.pipeline import Pipeline


@click.group()
def cli():
    """spark-etl — Run and manage ETL pipelines."""
    pass


@cli.command()
@click.option("--pipeline", "-p", required=True, help="Path to pipeline YAML")
@click.option("--dry-run", is_flag=True, help="Validate without executing")
def run(pipeline, dry_run):
    """Execute an ETL pipeline."""
    with open(pipeline) as f:
        config = yaml.safe_load(f)

    p = Pipeline(config["pipeline"])
    if dry_run:
        p.validate()
        click.echo("Pipeline validated successfully.")
    else:
        p.execute()


@cli.command()
@click.option("--pipeline", "-p", required=True)
def validate(pipeline):
    """Validate pipeline YAML without running."""
    with open(pipeline) as f:
        config = yaml.safe_load(f)
    Pipeline(config["pipeline"]).validate()
    click.echo("Valid.")


if __name__ == "__main__":
    cli()
