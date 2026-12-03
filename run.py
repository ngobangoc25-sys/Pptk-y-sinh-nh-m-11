
"""
My Biomedical Projects
Main entry point

This file provides a starting point for running
and managing Python-based projects.
"""

from pathlib import Path


def show_project_info():
    """Display basic repository information."""

    project_root = Path(__file__).parent

    print("=" * 50)
    print("       MY BIOMEDICAL PROJECTS")
    print("=" * 50)

    print(f"Project directory: {project_root}")
    print("Repository status: Active")

    print("\nAvailable project areas:")

    areas = [
        "Biomedical Engineering",
        "Electronics and Circuit Design",
        "Embedded Systems",
        "Hardware and Firmware",
        "PCB Design",
        "Mechanical and CAD Design",
        "Python Programming",
        "Research and Data Analysis",
    ]

    for area in areas:
        print(f"- {area}")

    print("\nReady to start developing!")


if __name__ == "__main__":
    show_project_info()
