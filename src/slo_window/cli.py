"""Command-line interface for the slo_window calculator."""

from __future__ import annotations

from argparse import ArgumentParser
from typing import Sequence

from slo_window.calculator import (
    compute_all,
    parse_custom_windows,
    parse_window,
)
from slo_window.formatters import (
    format_human,
    format_json,
    format_prometheus,
)
from slo_window.models import SLOConfig

FORMAT_CHOICES = ("human", "json", "prometheus")


def _build_parser() -> ArgumentParser:
    parser = ArgumentParser(
        prog="slo-window",
        description="Calculate burn rate thresholds and output in the requested format.",
    )
    parser.add_argument(
        "--target",
        type=float,
        required=True,
        help="SLO target percentage (e.g., 99.9).",
    )
    parser.add_argument(
        "--window",
        default="30d",
        help="SLO window, such as 7d or 30d.",
        metavar="WINDOW",
    )
    parser.add_argument(
        "--budget",
        default="2%",
        help="Budget consumption per alert (decimal or percent).",
        metavar="BUDGET",
    )
    parser.add_argument(
        "--format",
        default="human",
        choices=FORMAT_CHOICES,
        dest="output_format",
        help="Output format: human, json, or prometheus.",
    )
    parser.add_argument(
        "--service",
        help="Service name required for Prometheus output.",
        metavar="SERVICE",
    )
    parser.add_argument(
        "--windows",
        help="Comma-separated alert window names (1h,6h,1d,3d).",
        metavar="WINDOWS",
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """Entry point for the CLI."""
    parser = _build_parser()
    args = parser.parse_args(argv)

    try:
        window_days = parse_window(args.window)
    except ValueError as exc:
        parser.error(f"Invalid --window value: {exc}")

    try:
        budget_consumption = _parse_budget_consumption(args.budget)
    except ValueError as exc:
        parser.error(f"Invalid --budget value: {exc}")

    custom_windows = None
    if args.windows:
        try:
            custom_windows = parse_custom_windows(args.windows)
        except ValueError as exc:
            parser.error(f"Invalid --windows value: {exc}")

    service_value = args.service.strip() if args.service else ""
    prometheus_service: str | None = None
    if args.output_format == "prometheus":
        if not service_value:
            parser.error("--service is required for prometheus output")
        prometheus_service = service_value

    config = SLOConfig(
        target=args.target,
        window_days=window_days,
        budget_consumption=budget_consumption,
    )

    result = compute_all(config, windows=custom_windows)

    if args.output_format == "human":
        output = format_human(result)
    elif args.output_format == "json":
        output = format_json(result)
    else:
        assert prometheus_service is not None
        output = format_prometheus(result, prometheus_service)

    print(output)
    return 0


def _parse_budget_consumption(value: str) -> float:
    cleaned = value.strip()
    if not cleaned:
        raise ValueError("budget consumption must not be empty")

    is_percent = cleaned.endswith("%")
    if is_percent:
        cleaned = cleaned[:-1].strip()
        if not cleaned:
            raise ValueError("budget consumption missing numeric value before '%'")

    try:
        numeric = float(cleaned)
    except ValueError as exc:
        raise ValueError("budget consumption must be a number or percentage") from exc

    ratio = numeric / 100.0 if is_percent else numeric
    if not is_percent and numeric > 1:
        ratio = numeric / 100.0

    if ratio <= 0 or ratio >= 1:
        raise ValueError("budget consumption must be between 0 and 100% (exclusive)")

    return ratio
