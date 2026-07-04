from jinja2 import Environment
from jinja2 import FileSystemLoader


class HtmlRendererService:

    TEMPLATE_DIRECTORY = "frontend/templates/resume_templates"

    @classmethod
    def render(
        cls,
        template_name: str,
        context: dict
    ) -> str:

        env = Environment(
            loader=FileSystemLoader(
                cls.TEMPLATE_DIRECTORY
            )
        )

        template = env.get_template(
            f"{template_name}.html"
        )

        return template.render(
            **context
        )