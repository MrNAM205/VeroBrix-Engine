
import os
from jinja2 import Environment, FileSystemLoader
from modules.logger import system_logger, log_provenance

class RemedySynthesizer:
    def __init__(self, template_dir='templates', output_dir='output'):
        self.template_dir = os.path.abspath(template_dir)
        self.output_dir = os.path.abspath(output_dir)
        self.env = Environment(loader=FileSystemLoader(self.template_dir))
        os.makedirs(self.output_dir, exist_ok=True)

    def list_templates(self):
        return self.env.list_templates()

    def generate_document(self, template_name, data):
        try:
            template = self.env.get_template(template_name)
            rendered_content = template.render(data)

            output_filename = f"{template_name.replace('.j2', '')}_{data.get('recipient_name', 'output').replace(' ', '_')}.txt"
            output_path = os.path.join(self.output_dir, output_filename)

            with open(output_path, 'w') as f:
                f.write(rendered_content)
            
            system_logger.info(f"Successfully generated document: {output_path}")
            log_provenance(
                agent_name="RemedySynthesizer",
                action="GenerateDocument",
                details=f"Template: {template_name}, Output: {output_path}"
            )
            return output_path

        except Exception as e:
            system_logger.error(f"Failed to generate document: {e}")
            return None

# Singleton instance
remedy_synthesizer = RemedySynthesizer(
    template_dir='verobrix_engine/templates',
    output_dir='verobrix_engine/output'
)
