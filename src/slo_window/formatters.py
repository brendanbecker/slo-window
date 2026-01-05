"""Formatting utilities for burn rate results."""

from __future__ import annotations

import json
from typing import Iterable

from slo_window.models import AlertWindow, BurnRateResult

try:
    from rich import box
    from rich.console import Console
    from rich.table import Table
    from rich.text import Text

    RICH_AVAILABLE = True
except ImportError:
    box = None  # type: ignore[assignment]
    Console = None  # type: ignore[assignment]
    Table = None  # type: ignore[assignment]
    Text = None  # type: ignore[assignment]
    RICH_AVAILABLE = False


def format_human(result: BurnRateResult) -> str:
    """Build a readable table for burn rate thresholds."""

    header = _build_header(result)
    budget_line = _build_budget(result)
    rule_line = "-" * max(len(header), len(budget_line))
    rows = _format_rows(result.windows)

    if RICH_AVAILABLE and Console is not None:
        return _render_rich(header, rule_line, budget_line, rows)

    return _render_plain(header, rule_line, budget_line, rows)


def format_json(result: BurnRateResult) -> str:
    """Serialize the burn rate result to pretty-printed JSON."""

    payload = {
        "slo_target": result.config.target,
        "window_days": result.config.window_days,
        "budget_consumption": result.config.budget_consumption,
        "error_budget_minutes": result.budget.total_minutes,
        "target_decimal": result.budget.target_decimal,
        "window_minutes": result.budget.window_minutes,
        "windows": [_serialize_window(window) for window in result.windows],
    }

    return json.dumps(payload, indent=2)


def format_prometheus(result: BurnRateResult, service: str) -> str:
    """Generate Prometheus recording rules for the burn rate windows."""

    service_name = service.strip()
    if not service_name:
        raise ValueError("service name is required for Prometheus output")

    header = _build_header(result)
    budget_line = _build_budget(result)
    service_slug = _slugify_service_name(service_name)

    lines: list[str] = [
        f"# SLO Alert Thresholds for {service_name}",
        f"# {header}",
        f"# {budget_line}",
        "",
        "groups:",
        f"  - name: slo-{service_slug}-burn-rate",
        "    rules:",
    ]

    for window in result.windows:
        lines.extend(_build_prometheus_rule(window, service_name))

    return "\n".join(lines)


def _serialize_window(window: AlertWindow) -> dict[str, float | int | str]:
    seconds = window.error_threshold_minutes * 60
    return {
        "name": window.name,
        "duration_minutes": window.duration_minutes,
        "burn_rate": window.burn_rate,
        "threshold_minutes": window.error_threshold_minutes,
        "threshold_seconds": seconds,
        "threshold_ratio": window.error_threshold_ratio,
    }


def _build_header(result: BurnRateResult) -> str:
    target = _format_decimal(result.config.target, 3)
    days = result.config.window_days
    day_label = "day" if days == 1 else "days"
    return f"SLO Alert Thresholds: {target}% over {days} {day_label}"


def _build_budget(result: BurnRateResult) -> str:
    minutes = _format_decimal(result.budget.total_minutes, 2)
    return f"Error Budget: {minutes} minutes"


def _format_rows(windows: Iterable[AlertWindow]) -> list[tuple[str, str, str, float]]:
    rows: list[tuple[str, str, str, float]] = []
    for window in windows:
        burn_rate = _format_decimal(window.burn_rate, 1)
        rows.append(
            (
                window.name,
                f"{burn_rate}x",
                _format_threshold(window),
                window.burn_rate,
            )
        )
    return rows


def _format_threshold(window: AlertWindow) -> str:
    minutes = _format_decimal(window.error_threshold_minutes, 2)
    seconds = _format_decimal(window.error_threshold_minutes * 60, 1)
    return f"{minutes} min ({seconds} sec)"


def _format_decimal(value: float, precision: int) -> str:
    formatted = f"{value:.{precision}f}"
    if "." in formatted:
        formatted = formatted.rstrip("0").rstrip(".")
    return formatted


def _build_prometheus_rule(window: AlertWindow, service: str) -> list[str]:
    ratio = _format_decimal(window.error_threshold_ratio, 6)
    burn_rate_label = f"{window.burn_rate:.1f}"
    return [
        f"      - alert: SLOBurnRateHigh_{window.name}",
        "        expr: |",
        "          (",
        f'            sum(rate(http_requests_total{{service="{service}",status=~"5.."}}[{window.name}]))',
        "            /",
        f'            sum(rate(http_requests_total{{service="{service}"}}[{window.name}]))',
        f"          ) > {ratio}",
        "        for: 2m",
        "        labels:",
        "          severity: critical",
        f"          window: {window.name}",
        f'          burn_rate: "{burn_rate_label}"',
        f'          service: "{service}"',
    ]


def _slugify_service_name(service: str) -> str:
    normalized = service.strip().lower()
    components: list[str] = []

    for char in normalized:
        if char.isalnum():
            components.append(char)
        elif char in {"-", "_"}:
            components.append("-")
        else:
            components.append("-")

    slug = "".join(components).strip("-")
    return slug or "service"


def _render_plain(
    header: str,
    rule_line: str,
    budget_line: str,
    rows: list[tuple[str, str, str, float]],
) -> str:
    lines: list[str] = [header, rule_line, "", budget_line, ""]
    table_body = _plain_table(rows)
    lines.append(table_body)
    return "\n".join(lines)


def _plain_table(rows: list[tuple[str, str, str, float]]) -> str:
    header = ("Window", "Burn Rate", "Error Threshold")
    widths = [len(column) for column in header]
    for name, rate, threshold, _ in rows:
        widths[0] = max(widths[0], len(name))
        widths[1] = max(widths[1], len(rate))
        widths[2] = max(widths[2], len(threshold))

    def _row(values: tuple[str, str, str]) -> str:
        return "  ".join(value.ljust(width) for value, width in zip(values, widths))

    table_lines = [ _row(header) ]
    table_lines.append("  ".join("-" * width for width in widths))

    if rows:
        table_lines.extend(_row((name, rate, threshold)) for name, rate, threshold, _ in rows)
    else:
        table_lines.append("(no windows configured)")

    return "\n".join(table_lines)


def _render_rich(
    header: str,
    rule_line: str,
    budget_line: str,
    rows: list[tuple[str, str, str, float]],
) -> str:
    console = Console(record=True, width=80)
    console.print(Text(header, style="bold white"))
    console.print(Text(rule_line, style="dim"))
    console.print(Text(budget_line, style="green"))
    console.print()

    table = Table(show_header=True, header_style="bold magenta", box=box.SIMPLE)
    table.add_column("Window", style="bold cyan")
    table.add_column("Burn Rate", justify="right", style="bold")
    table.add_column("Error Threshold", justify="right")

    for name, rate, threshold, burn_rate in rows:
        row_style = _rich_row_style(burn_rate)
        threshold_text = Text(threshold)
        threshold_text.stylize("red" if burn_rate > 5 else "green")
        table.add_row(name, rate, threshold_text, style=row_style)

    console.print(table)
    return console.export_text()


def _rich_row_style(burn_rate: float) -> str:
    if burn_rate >= 10:
        return "bold red"
    if burn_rate >= 5:
        return "bold yellow"
    return "green"
