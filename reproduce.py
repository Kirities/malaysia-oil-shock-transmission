"""Regenerate the event-window figure and illustrative sensitivity grid."""

import csv
from decimal import Decimal as D
from itertools import product
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"
FIGURES = ROOT / "figures"

FUEL_WEIGHT = D("0.03")
RETAIL_PASS_THROUGH = D("0.60")
INDIRECT_SENSITIVITY = D("0.012")

INK = "#182936"
MUTED = "#405565"
GRID = "#d8e2e8"
ZERO = "#80939e"
BLUE = "#13567e"
ORANGE = "#a14521"


def write_scenarios():
    fields = [
        "brent_shock_pct",
        "myr_per_usd_change_pct",
        "fuel_protection_pct",
        "landed_cost_change_pct",
        "direct_cpi_level_pp",
        "indirect_cpi_level_pp",
        "total_cpi_level_pp",
    ]
    with (DATA / "pass_through_scenarios.csv").open(
        "w", encoding="utf-8", newline=""
    ) as result:
        writer = csv.writer(result, lineterminator="\n")
        writer.writerow(fields)
        for oil, depreciation, protection in product(
            (20, 40, 60), (-5, 0, 5), (25, 50, 75)
        ):
            landed = (1 + D(oil) / 100) * (1 + D(depreciation) / 100) - 1
            direct = FUEL_WEIGHT * RETAIL_PASS_THROUGH * (1 - D(protection) / 100)
            direct_pp = 100 * direct * landed
            indirect_pp = 100 * INDIRECT_SENSITIVITY * landed
            writer.writerow(
                (
                    oil,
                    depreciation,
                    protection,
                    f"{100 * landed:.2f}",
                    f"{direct_pp:.4f}",
                    f"{indirect_pp:.4f}",
                    f"{direct_pp + indirect_pp:.4f}",
                )
            )


def draw_panel(draw, bounds, ticks, series, tick_font):
    left, top, right, bottom = bounds
    lower = ticks[0]
    upper = ticks[-1]

    def y_position(value):
        return bottom - (value - lower) / (upper - lower) * (bottom - top)

    for tick in ticks:
        y = y_position(tick)
        draw.line((left, y, right, y), fill=ZERO if tick == 0 else GRID, width=2)
        draw.text((left - 20, y), str(tick), fill=MUTED, font=tick_font, anchor="rm")

    for values, color, marker in series:
        points = [
            (left + (right - left) * index / (len(values) - 1), y_position(value))
            for index, value in enumerate(values)
        ]
        draw.line(points, fill=color, width=5)
        for x, y in points:
            box = (x - 7, y - 7, x + 7, y + 7)
            if marker == "square":
                draw.rectangle(box, fill=color)
            else:
                draw.ellipse(box, fill=color)


def read_observations():
    with (DATA / "monthly_observations.csv").open(encoding="utf-8", newline="") as data:
        rows = list(csv.DictReader(data))
    if [r["month"] for r in rows] != [f"2026-{i:02d}" for i in range(1, 7)]:
        raise ValueError("Expected January through June 2026 in order")
    if any(D(r["brent_usd_per_barrel"]) <= 0 for r in rows):
        raise ValueError("Brent prices must be positive")
    return rows


def response_paths(observations):
    """Rebase at February and hold the currency fixed. Prior gaps are zero."""
    baseline = D(observations[1]["brent_usd_per_barrel"])
    gaps = [D(row["brent_usd_per_barrel"]) / baseline - 1 for row in observations[1:]]
    for protection, window in product((25, 50, 75), (1, 3)):
        for t, gap in enumerate(gaps):
            exposure = sum(gaps[max(0, t-window+1):t+1]) / window
            direct = (100 - protection) * FUEL_WEIGHT * RETAIL_PASS_THROUGH * gap
            indirect = 100 * INDIRECT_SENSITIVITY * exposure
            yield {
                "month": observations[t+1]["month"],
                "protection_pct": protection,
                "window_months": window,
                "direct_pp": round(direct, 6),
                "indirect_pp": round(indirect, 6),
                "total_pp": round(direct + indirect, 6),
            }


def export_paths(observations):
    rows = list(response_paths(observations))
    with (DATA / "response_paths.csv").open("w", encoding="utf8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)

    chart = Image.new("RGB", (1240, 740), "white")
    draw = ImageDraw.Draw(chart)
    title = ImageFont.load_default(size=42)
    label = ImageFont.load_default(size=26)
    note = ImageFont.load_default(size=23)
    draw.text((65, 35), "How delivery lags shift the peak", font=title, fill=INK)
    draw.text((65, 100), "Simulated CPI level gap (February 2026 = 100), fixed MYR/USD, 50% protection", font=label, fill=MUTED)
    series = []
    for window, color, marker, caption, x in (
        (1, BLUE, "circle", "Immediate indirect costs", 116),
        (3, ORANGE, "square", "Three-month average", 690),
    ):
        values = [float(r["total_pp"]) for r in rows
                  if r["protection_pct"] == 50 and r["window_months"] == window]
        series.append((values, color, marker))
        box = (x, 168, x+16, 184)
        (draw.ellipse if marker == "circle" else draw.rectangle)(box, fill=color)
        draw.text((x+30, 176), caption, anchor="lm", font=label, fill=INK)
    draw_panel(draw, (116, 240, 1166, 575), (0, 0.4, 0.8, 1.2, 1.6), series, note)
    for i, month in enumerate(("Feb", "Mar", "Apr", "May", "Jun")):
        draw.text((116 + i*262.5, 599), month, font=label, fill=MUTED, anchor="mt")
    draw.text((65, 674), "EIA monthly Brent prices and illustrative coefficients. Both paths assume immediate retail adjustment.", font=note, fill=MUTED)
    chart.save(FIGURES / "response-paths.png", optimize=True)


def draw_figure(observations):

    brent = [float(row["brent_usd_per_barrel"]) for row in observations]
    headline = [float(row["headline_cpi_yoy_pct"]) for row in observations]
    transport = [float(row["transport_cpi_yoy_pct"]) for row in observations]
    month_names = ("Jan", "Feb", "Mar", "Apr", "May", "Jun")
    months = [month_names[int(row["month"][-2:]) - 1] for row in observations]

    chart = Image.new("RGB", (1240, 850), "white")
    draw = ImageDraw.Draw(chart)
    title = ImageFont.load_default(size=44)
    heading = ImageFont.load_default(size=29)
    label = ImageFont.load_default(size=25)
    note = ImageFont.load_default(size=23)
    left, right = 116, 1166

    draw.text((64, 46), "Brent crude and Malaysian inflation", font=title, fill=INK)
    draw.text((65, 105), "Monthly observations | January to June 2026", font=label, fill=MUTED)
    draw.text((64, 169), "Brent spot price (USD per barrel)", font=heading, fill=INK)
    draw_panel(
        draw, (left, 226, right, 408), (60, 80, 100, 120),
        [(brent, BLUE, "circle")], note,
    )

    draw.text((64, 468), "Consumer prices (year-on-year change, %)", font=heading, fill=INK)
    draw.line((705, 488, 737, 488), fill=BLUE, width=5)
    draw.ellipse((715, 481, 729, 495), fill=BLUE)
    draw.text((750, 488), "Headline", font=note, fill=INK, anchor="lm")
    draw.line((901, 488, 933, 488), fill=ORANGE, width=5)
    draw.rectangle((911, 481, 925, 495), fill=ORANGE)
    draw.text((946, 488), "Transport", font=note, fill=INK, anchor="lm")
    draw_panel(
        draw, (left, 533, right, 730), (-1, 0, 1, 2, 3, 4, 5),
        [(headline, BLUE, "circle"), (transport, ORANGE, "square")], note,
    )
    for index, month in enumerate(months):
        x = left + (right - left) * index / (len(months) - 1)
        draw.text((x, 755), month, fill=MUTED, font=label, anchor="mt")
    draw.text(
        (65, 807), "Sources: U.S. Energy Information Administration and Department of Statistics Malaysia",
        fill=MUTED, font=note,
    )
    FIGURES.mkdir(exist_ok=True)
    chart.save(FIGURES / "oil-and-inflation.png", optimize=True)


if __name__ == "__main__":
    write_scenarios()
    observations = read_observations()
    draw_figure(observations)
    export_paths(observations)
