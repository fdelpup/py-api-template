import subprocess


def test_start_api_rejects_unknown_mode() -> None:
    result = subprocess.run(
        ["./start-api", "unknown"], capture_output=True, text=True, check=False
    )

    assert result.returncode == 2
    assert "Usage:" in result.stderr
