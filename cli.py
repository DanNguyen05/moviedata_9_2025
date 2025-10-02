import typer
from loguru import logger
from pathlib import Path
from utils.config import Settings
from ETL.extract import extract_data
from ETL.transform import transform_data
from ETL.load import load_data
from reporting import render_report

app = typer.Typer(help="Movie Analysis ETL CLI")


@app.command()
def run(
    imdb_csv: str = typer.Option("data/movie_metadata.csv", help="Path to IMDb-like CSV"),
    box_office_csv: str = typer.Option("data/box_office_data.csv", help="Path to box office CSV"),
    show: bool = typer.Option(True, help="Show charts in GUI windows"),
    save: bool = typer.Option(True, help="Save charts to files"),
    output_dir: str = typer.Option("data/plots", help="Directory to save plots"),
    report: bool = typer.Option(False, help="Generate HTML report to data/report.html"),
):
    settings = Settings()
    logger.info("Starting ETL run")

    df_imdb, df_box = extract_data(imdb_csv, box_office_csv)
    if df_imdb is None or df_box is None:
        logger.error("Extraction failed; aborting")
        raise typer.Exit(code=1)

    df_final = transform_data(df_imdb, df_box)

    load_data(
        df_final,
        show=show,
        save=save,
        output_dir=output_dir,
        dpi=settings.plot_dpi,
    )

    if report:
        output_dir_path = Path(output_dir)
        scatter_path = output_dir_path / "scatter_doanhthu_vs_diem.png"
        bar_path = output_dir_path / "top10_doanhthu.png"
        render_report(df_final, scatter_path, bar_path, Path("data/report.html"))
        logger.info("Report generated at data/report.html")

    logger.info("ETL finished")


if __name__ == "__main__":
    app() 