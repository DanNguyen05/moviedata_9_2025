from pathlib import Path
from jinja2 import Environment, FileSystemLoader, select_autoescape
import os
import pandas as pd


def render_report(df: pd.DataFrame, scatter_path: Path, bar_path: Path, output_html: Path) -> None:
    env = Environment(
        loader=FileSystemLoader(str(Path("templates"))),
        autoescape=select_autoescape(["html", "xml"]),
    )
    template = env.get_template("report.html.j2")

    total_movies = len(df)
    merged_rows = len(df.dropna(subset=["doanh thu"]))
    top_movie = df.sort_values(by="doanh thu", ascending=False).head(1)
    if len(top_movie) > 0:
        top_movie_name = str(top_movie.iloc[0]["tên phim"])  # type: ignore[index]
        top_gross = int(top_movie.iloc[0]["doanh thu"])  # type: ignore[index]
    else:
        top_movie_name = "N/A"
        top_gross = 0

    html = template.render(
        total_movies=total_movies,
        merged_rows=merged_rows,
        top_movie=top_movie_name,
        top_gross=f"{top_gross:,}".replace(",", "."),
        scatter_rel=os.path.relpath(scatter_path, "data").replace("\\", "/"),
        bar_rel=os.path.relpath(bar_path, "data").replace("\\", "/"),
    )

    output_html.parent.mkdir(parents=True, exist_ok=True)
    output_html.write_text(html, encoding="utf-8") 