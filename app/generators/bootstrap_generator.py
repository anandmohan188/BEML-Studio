"""
===============================================================================
Project : BEML Studio
Module  : Bootstrap Generator
Version : 0.1.0

Description:
Copies the BEML Core bootstrap documents into the BEML repository.
===============================================================================
"""

from pathlib import Path
import shutil


class BootstrapGenerator:

    def bootstrap(self):

        source = Path("app/templates/bootstrap")

        destination = Path("../BEML/core")

        destination.mkdir(parents=True, exist_ok=True)

        files = [
            "PROJECT.md",
            "AI_CONTEXT.md",
            "ARCHITECTURE.md",
            "CONSTITUTION.md"
        ]

        print("\nBootstrapping BEML...\n")

        for file in files:

            shutil.copy2(source / file, destination / file)

            print(f"✓ {file}")

        print("\nBootstrap Complete!")
        print(f"\nLocation : {destination.resolve()}")