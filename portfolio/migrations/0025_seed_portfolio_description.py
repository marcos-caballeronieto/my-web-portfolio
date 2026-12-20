from django.db import migrations


DESCRIPTION_EN = (
    '<p class="lead">I am a 20-year-old Biomedical and Mechanical Engineering student focused on '
    'Artificial Intelligence and AI development. I am especially interested in applying machine '
    'learning to medical imaging, biomedical signals, and healthcare data, combining technical '
    'curiosity with a strong foundation in engineering and human biology.</p>'
    '<p class="lead">Alongside my studies, I work as an AI Corrector and Prompt Engineer, reviewing '
    'and improving multimodal AI systems and the data used to train them. I build my skills through '
    'practical projects and self-directed learning in Python, PyTorch, signal processing, and '
    'biomedical data analysis, with the goal of developing useful and reliable AI solutions.</p>'
)

DESCRIPTION_ES = (
    '<p class="lead">Soy Marcos Caballero, un estudiante de 20 años de Ingeniería Biomédica e '
    'Ingeniería Mecánica, enfocado en la Inteligencia Artificial y el desarrollo de soluciones '
    'basadas en IA. Me interesa especialmente aplicar el aprendizaje automático a la imagen médica, '
    'las señales biomédicas y los datos sanitarios, combinando la curiosidad técnica con una sólida '
    'base en ingeniería y biología humana.</p>'
    '<p class="lead">Además de mis estudios, trabajo como AI Corrector e Ingeniero de Prompts, '
    'revisando y mejorando sistemas de IA multimodal y los datos utilizados para entrenarlos. '
    'Desarrollo mis habilidades mediante proyectos prácticos y aprendizaje autodidacta en Python, '
    'PyTorch, procesamiento de señales y análisis de datos biomédicos, con el objetivo de crear '
    'soluciones de IA útiles y fiables.</p>'
)


def seed_portfolio_description(apps, schema_editor):
    PortfolioDescription = apps.get_model("portfolio", "PortfolioDescription")
    PortfolioDescription.objects.get_or_create(
        pk=1,
        defaults={
            "description_en": DESCRIPTION_EN,
            "description_es": DESCRIPTION_ES,
        },
    )


class Migration(migrations.Migration):

    dependencies = [
        ("portfolio", "0024_portfoliodescription"),
    ]

    operations = [
        migrations.RunPython(seed_portfolio_description, migrations.RunPython.noop),
    ]
