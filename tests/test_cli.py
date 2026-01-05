"""Basic CLI integration tests."""

import pytest

from slo_window import cli


def test_cli_human_output_contains_header(capsys):
    """Running the CLI with defaults prints the human header."""
    exit_code = cli.main(["--target", "99.9"])
    assert exit_code == 0
    captured = capsys.readouterr()
    assert "SLO Alert Thresholds" in captured.out


def test_cli_prometheus_requires_service():
    """Prometheus output must declare a service name."""
    with pytest.raises(SystemExit) as exc_info:
        cli.main(["--target", "99.9", "--format", "prometheus"])

    assert exc_info.value.code == 2
