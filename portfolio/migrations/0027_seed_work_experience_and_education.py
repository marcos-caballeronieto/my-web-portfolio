from django.db import migrations


WORK_EXPERIENCES = [
    {
        "title_en": "AI Corrector / Prompt Engineer",
        "title_es": "AI Corrector / Prompt Engineer",
        "organization_en": "Outlier.ai",
        "organization_es": "Outlier.ai",
        "period_en": "2024 - Present",
        "period_es": "2024 - Presente",
        "location_en": "Remote / Madrid, Spain",
        "location_es": "Remoto / Madrid, España",
        "description_en": (
            "<ul>"
            "<li>Evaluated and refined multimodal AI outputs—including text, image, video, and audio—to ensure high accuracy, contextual grounding, and safety.</li>"
            "<li>Reviewed and corrected AI-generated STEM and educational content, verifying factual rigor, clarity, and pedagogical tone.</li>"
            "<li>Designed complex prompts and comprehensive test cases to evaluate Large Language Models (LLMs) across diverse domains.</li>"
            "<li>Performed image/video grounding and description, as well as audio recording and correction, to build and refine robust training datasets.</li>"
            "<li>Collaborated cross-functionally with linguists and engineers to optimize AI-human interaction and ensure culturally and linguistically appropriate outputs.</li>"
            "</ul>"
        ),
        "description_es": (
            "<ul>"
            "<li>Evaluación y optimización de resultados de IA multimodal, incluyendo texto, imagen, vídeo y audio, para asegurar una alta precisión, anclaje contextual (grounding) y seguridad.</li>"
            "<li>Revisión y corrección de contenido educativo y de disciplinas STEM generado por IA, verificando su rigor factual, claridad y tono pedagógico.</li>"
            "<li>Diseño de prompts complejos y casos de prueba exhaustivos para evaluar Grandes Modelos de Lenguaje (LLMs) en diversos dominios.</li>"
            "<li>Ejecución de tareas de descripción y grounding visual (imagen y vídeo), así como grabación y corrección de audio, para construir y perfeccionar conjuntos de datos de entrenamiento.</li>"
            "<li>Colaboración interdisciplinar con lingüistas e ingenieros para optimizar la interacción humano-IA y garantizar respuestas cultural y lingüísticamente apropiadas.</li>"
            "</ul>"
        ),
    },
    {
        "title_en": "Cambridge Exam Supervisor",
        "title_es": "Supervisor de Exámenes Cambridge",
        "organization_en": "Cambridge Assessment English",
        "organization_es": "Cambridge Assessment English",
        "period_en": "2024 - Present",
        "period_es": "2024 - Presente",
        "location_en": "Madrid, Spain",
        "location_es": "Madrid, España",
        "description_en": (
            "<ul>"
            "<li>Assisted in exam coordination and supervision.</li>"
            "<li>Supported students during the exam process in a multilingual setting.</li>"
            "</ul>"
        ),
        "description_es": (
            "<ul>"
            "<li>Asistencia en la coordinación y supervisión de exámenes oficiales.</li>"
            "<li>Apoyo a estudiantes durante el proceso de evaluación en un entorno multilingüe.</li>"
            "</ul>"
        ),
    },
]

EDUCATIONS = [
    {
        "title_en": "Bachelor's Degree in Biomedical Engineering",
        "title_es": "Grado en Ingeniería Biomédica (Inglés)",
        "institution_en": "Rey Juan Carlos University (URJC)",
        "institution_es": "Universidad Rey Juan Carlos (Campus Fuenlabrada)",
        "period_en": "2024 - Present",
        "period_es": "2024 - Presente",
        "accent": "primary",
        "details_en": (
            '<p class="mb-3">Focus on AI applications in medicine and biology. Coursework includes Python for Biomedical Data, Signal Processing, and basic Machine Learning projects for healthcare data.</p>'
            '<h6 class="fw-bold text-success">Career Opportunities</h6>'
            "<ul><li>Medical Device Design &amp; Electromedicine.</li><li>Health Information Systems (eHealth).</li><li>Clinical Big Data Analysis &amp; Bioinformatics.</li><li>Pharmaceutical R&amp;D and Biotech.</li></ul>"
            '<h6 class="fw-bold text-dark">Key Competencies</h6>'
            '<p>Python (Biomedical), Signal Processing, Biostatistics, AI &amp; Machine Learning, Physiology.</p>'
        ),
        "curriculum_en": (
            '<div class="row">'
            '<div class="col-md-6 mb-2"><strong>Year 1 (Fundamentals):</strong> Calculus, Algebra, Physics, Human Morphology, Programming, Biochemistry.</div>'
            '<div class="col-md-6 mb-2"><strong>Year 2 (Core Engineering):</strong> Networks, Physiology, Analog/Digital Electronics, Statistics, Linear Systems.</div>'
            '<div class="col-md-6 mb-2"><strong>Year 3 (Specialization):</strong> Biomedical Equipment, Databases, Signal Processing, Hospital Engineering, Pharmacology.</div>'
            '<div class="col-md-6 mb-2"><strong>Year 4 (Professionalization):</strong> AI &amp; Learning, Bioinformatics, Biomaterials, Medical Imaging, Big Data, External Internships.</div>'
            "</div>"
        ),
        "details_es": (
            '<p class="mb-3">Enfoque en aplicaciones de IA en medicina y biología. Proyectos de simulación, modelado y técnicas básicas de Machine Learning para datos sanitarios.</p>'
            '<h6 class="fw-bold text-success">Utilidad Profesional</h6>'
            "<ul><li>Diseño de dispositivos médicos y electromedicina.</li><li>Sistemas de información hospitalaria (eHealth).</li><li>Análisis de Big Data clínico y Bioinformática.</li><li>Investigación y desarrollo farmacéutico.</li></ul>"
            '<h6 class="fw-bold text-dark">Competencias Clave</h6>'
            '<p>Python (Data Science), Procesado de Señales, Bioestadística, IA &amp; Machine Learning, Álgebra Lineal.</p>'
        ),
        "curriculum_es": (
            '<div class="row">'
            '<div class="col-md-6 mb-2"><strong>1º Curso (Fundamentos):</strong> Cálculo, Álgebra, Física, Anatomía Humana, Programación, Bioquímica.</div>'
            '<div class="col-md-6 mb-2"><strong>2º Curso (Ingeniería Core):</strong> Redes, Fisiología, Electrónica (Analógica/Digital), Estadística, Sistemas Lineales.</div>'
            '<div class="col-md-6 mb-2"><strong>3º Curso (Especialización):</strong> Equipamiento Biomédico, Bases de Datos, Procesado de Señales, Ingeniería Hospitalaria, Farmacología.</div>'
            '<div class="col-md-6 mb-2"><strong>4º Curso (Profesionalización):</strong> Inteligencia Artificial, Bioinformática, Biomateriales, Imagen Médica, Big Data, Prácticas Externas.</div>'
            "</div>"
        ),
    },
    {
        "title_en": "Bachelor's Degree in Mechanical Engineering",
        "title_es": "Grado en Ingeniería Mecánica",
        "institution_en": "UNED (National Distance Education University)",
        "institution_es": "UNED (Universidad Nacional de Educación a Distancia)",
        "period_en": "2025 - Present",
        "period_es": "2024 - Presente",
        "accent": "danger",
        "details_en": (
            '<p class="mb-3">Focus on design, analysis, and optimization of mechanical systems. Projects involving computational simulations, structural analysis, and mechanical design optimization.</p>'
            '<h6 class="fw-bold text-success">Career Opportunities</h6>'
            "<ul><li>Machinery and Vehicle Design &amp; Calculation.</li><li>Project Management &amp; Industrial Plants.</li><li>Energy Management &amp; Renewable Energies.</li><li>Structural Calculation &amp; Industrial Construction.</li></ul>"
            '<h6 class="fw-bold text-dark">Key Competencies</h6>'
            '<p>Thermodynamics, Fluid Mechanics, Materials Science, CAD (SolidWorks/CATIA), Manufacturing Tech.</p>'
        ),
        "curriculum_en": (
            '<div class="row">'
            '<div class="col-md-12 mb-2"><strong>Basic Subjects:</strong> Mathematics, Physics, Chemistry, Graphic Expression, Informatics, Statistics, Business.</div>'
            '<div class="col-md-12 mb-2"><strong>Fundamental Subjects:</strong> Solid Mechanics, Elasticity &amp; Strength of Materials, Thermal Engineering, Fluid Mechanics, Machine Theory.</div>'
            '<div class="col-md-12 mb-2"><strong>Specific Technology:</strong> Mechanical Technology, Machine Calculation &amp; Design, Industrial Structures, Materials Engineering.</div>'
            "</div>"
        ),
        "details_es": (
            '<p class="mb-3">Enfoque en diseño, análisis y optimización de sistemas mecánicos. Proyectos que incluyen simulaciones computacionales, análisis estructural y diseño mecánico.</p>'
            '<h6 class="fw-bold text-success">Utilidad Profesional</h6>'
            "<ul><li>Diseño y cálculo de maquinaria y vehículos.</li><li>Dirección de proyectos y plantas industriales.</li><li>Gestión energética y energías renovables.</li><li>Cálculo de estructuras y construcción industrial.</li></ul>"
            '<h6 class="fw-bold text-dark">Competencias Clave</h6>'
            '<p>Termodinámica, Mecánica de Fluidos, Ciencia de Materiales, CAD (SolidWorks/CATIA), Tecnología Fabricación.</p>'
        ),
        "curriculum_es": (
            '<div class="row">'
            '<div class="col-md-12 mb-2"><strong>Materias Básicas:</strong> Matemáticas, Física, Química, Expresión Gráfica, Informática, Estadística, Empresa.</div>'
            '<div class="col-md-12 mb-2"><strong>Materias Fundamentales:</strong> Mecánica del Sólido, Elasticidad y Resistencia de Materiales, Ingeniería Térmica, Mecánica de Fluidos, Teoría de Máquinas.</div>'
            '<div class="col-md-12 mb-2"><strong>Tecnología Específica:</strong> Tecnología Mecánica, Cálculo y Diseño de Máquinas, Estructuras y Construcciones Industriales, Ingeniería de Materiales.</div>'
            "</div>"
        ),
    },
]


def seed_work_experience_and_education(apps, schema_editor):
    WorkExperience = apps.get_model("portfolio", "WorkExperience")
    Education = apps.get_model("portfolio", "Education")

    for order, entry in enumerate(WORK_EXPERIENCES, start=1):
        WorkExperience.objects.create(order=order, **entry)

    for order, entry in enumerate(EDUCATIONS, start=1):
        Education.objects.create(order=order, **entry)


class Migration(migrations.Migration):

    dependencies = [
        ("portfolio", "0026_education_workexperience"),
    ]

    operations = [
        migrations.RunPython(
            seed_work_experience_and_education,
            migrations.RunPython.noop,
        ),
    ]
