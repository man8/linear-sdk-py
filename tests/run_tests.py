#!/usr/bin/env python3
"""Test runner script for PyLinear.

This script helps run tests with the appropriate configuration and environment.
"""

import os
import subprocess
import sys
from pathlib import Path


def main():
    """Run PyLinear tests with appropriate configuration."""
    # Get the project root
    project_root = Path(__file__).parent.parent
    os.chdir(project_root)

    # Set up environment
    env = os.environ.copy()

    # Default to using cassettes
    if "USE_CASSETTES" not in env:
        env["USE_CASSETTES"] = "true"

    # Warn if no API key is set
    if "LINEAR_API_KEY" not in env:
        print("Warning: No LINEAR_API_KEY environment variable set.")
        print("Integration tests will be skipped or use recorded cassettes.")
        print()

    # Build pytest command
    cmd = [sys.executable, "-m", "pytest"]

    # Add common options
    cmd.extend(
        [
            "-v",  # Verbose
            "--tb=short",  # Short traceback format
            "--strict-markers",  # Strict marker checking
        ],
    )

    # Add coverage if requested
    if "--coverage" in sys.argv:
        cmd.extend(
            [
                "--cov=pylinear",
                "--cov-report=term-missing",
                "--cov-report=html",
            ],
        )
        sys.argv.remove("--coverage")

    # Add specific test markers if requested
    if "--unit" in sys.argv:
        cmd.extend(["-m", "unit"])
        sys.argv.remove("--unit")
    elif "--integration" in sys.argv:
        cmd.extend(["-m", "integration"])
        sys.argv.remove("--integration")
    elif "--read-only" in sys.argv:
        cmd.extend(["-m", "read_only"])
        sys.argv.remove("--read-only")

    # Record new cassettes if requested
    if "--record" in sys.argv:
        env["USE_CASSETTES"] = "false"
        cmd.append("--record-mode=rewrite")
        sys.argv.remove("--record")
        print("Recording mode enabled. New cassettes will be created.")
        print("WARNING: This will make real API calls!")
        print()

    # Add any remaining arguments
    cmd.extend(sys.argv[1:])

    # If no specific tests specified, run all tests
    if len(sys.argv) == 1:
        cmd.append("tests/")

    # Show command being run
    print(f"Running: {' '.join(cmd)}")
    print()

    # Run pytest
    result = subprocess.run(cmd, check=False, env=env)

    # Exit with same code as pytest
    sys.exit(result.returncode)


if __name__ == "__main__":
    main()
