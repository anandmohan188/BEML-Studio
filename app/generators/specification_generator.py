from pathlib import Path
from datetime import date


class SpecificationGenerator:

    def create(self, title):

        document_id = "SPEC-000001"

        filename = title.replace(" ", "-")

        template_path = Path("app/templates/specification.md")

        output_folder = Path("output")

        output_folder.mkdir(exist_ok=True)

        output_file = output_folder / f"{document_id}-{filename}.md"

        template = template_path.read_text(encoding="utf-8")

        template = template.replace("{{document_id}}", document_id)
        template = template.replace("{{title}}", title)
        template = template.replace("{{date}}", str(date.today()))

        output_file.write_text(template, encoding="utf-8")

        return output_file