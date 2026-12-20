from html import escape, unescape

from django.db import migrations, models
from django.utils.html import strip_tags


def _experience_markup(entry, language):
    title = escape(getattr(entry, f"title_{language}"))
    organization = escape(getattr(entry, f"organization_{language}"))
    period = escape(getattr(entry, f"period_{language}"))
    location = getattr(entry, f"location_{language}")
    location_markup = (
        f'<p class="text-muted small mb-2">{escape(location)}</p>'
        if location
        else ""
    )
    responsibilities = getattr(entry, f"description_{language}")

    return (
        '<div class="mb-4">'
        '<div class="d-flex justify-content-between align-items-start flex-column flex-md-row">'
        "<div>"
        f'<h5 class="fw-bold mb-0">{title}</h5>'
        f'<p class="text-primary fw-bold mb-1">{organization}</p>'
        "</div>"
        f'<span class="badge bg-light text-dark border">{period}</span>'
        "</div>"
        f"{location_markup}"
        f"{responsibilities}"
        "</div>"
    )


def _split_education_details(details):
    career_marker = '<h6 class="fw-bold text-success">'
    summary, found, remaining = details.partition(career_marker)
    if not found:
        return details, "", ""

    _, found, remaining = remaining.partition("</h6>")
    opportunities, list_found, remaining = remaining.partition("</ul>")
    if not found or not list_found:
        return details, "", ""
    opportunities += "</ul>"

    competency_marker = '<h6 class="fw-bold text-dark">'
    _, found, remaining = remaining.partition(competency_marker)
    if not found:
        return details, "", ""
    _, found, competencies = remaining.partition("</h6>")
    if not found:
        return details, "", ""

    return summary, opportunities, competencies


def _competency_badges(competencies):
    text = unescape(strip_tags(competencies)).strip()
    return "".join(
        '<span class="badge bg-white text-dark border">'
        f"{escape(item.strip())}</span>"
        for item in text.strip(".").split(",")
        if item.strip()
    )


def _curriculum_accordion(entry, language):
    curriculum = getattr(entry, f"curriculum_{language}")
    if not curriculum:
        return ""

    title = entry.title_en
    if "Biomedical" in title:
        subject_code = "Bio"
    elif "Mechanical" in title:
        subject_code = "Mec"
    else:
        subject_code = f"Education{entry.pk}"

    language_code = "En" if language == "en" else "Es"
    accordion_id = f"accordionCurriculum{subject_code}{language_code}{entry.pk}"
    heading_id = f"headingCurriculum{subject_code}{language_code}{entry.pk}"
    collapse_id = f"collapseCurriculum{subject_code}{language_code}{entry.pk}"

    if language == "en":
        heading = "Curriculum Structure"
        button_label = "View Course Breakdown" if subject_code == "Bio" else "View Subject Breakdown"
    else:
        heading = "Estructura del Plan de Estudios"
        button_label = "Ver desglose por cursos" if subject_code == "Bio" else "Ver desglose de materias"

    return (
        f'<h6 class="fw-bold mt-3"><i class="fas fa-book me-2 text-dark"></i>{heading}</h6>'
        f'<div class="accordion accordion-flush" id="{accordion_id}">'
        '<div class="accordion-item">'
        f'<h2 class="accordion-header" id="{heading_id}">'
        f'<button class="accordion-button collapsed py-2 bg-light" type="button" '
        f'data-bs-toggle="collapse" data-bs-target="#{collapse_id}" '
        f'aria-expanded="false" aria-controls="{collapse_id}">'
        f'<small class="fw-bold">{button_label}</small></button></h2>'
        f'<div id="{collapse_id}" class="accordion-collapse collapse" '
        f'aria-labelledby="{heading_id}" data-bs-parent="#{accordion_id}">'
        '<div class="accordion-body small">'
        f"{curriculum}"
        "</div></div></div></div>"
    )


def _education_markup(entry, language):
    title = escape(getattr(entry, f"title_{language}"))
    institution = escape(getattr(entry, f"institution_{language}"))
    period = escape(getattr(entry, f"period_{language}"))
    accent = "danger" if entry.accent == "danger" else "primary"
    details = getattr(entry, f"details_{language}")
    summary, opportunities, competencies = _split_education_details(details)

    if language == "en":
        career_heading = "Career Opportunities"
        competency_heading = "Key Competencies"
    else:
        career_heading = "Utilidad Profesional"
        competency_heading = "Competencias Clave"

    if opportunities:
        detail_markup = (
            f"{summary}"
            '<div class="row g-3 mb-3">'
            '<div class="col-md-6"><div class="p-3 bg-light rounded h-100">'
            '<h6 class="fw-bold text-success"><i class="fas fa-rocket me-2 text-success"></i>'
            f"{career_heading}</h6>{opportunities}</div></div>"
            '<div class="col-md-6"><div class="p-3 bg-light rounded h-100">'
            '<h6 class="fw-bold text-dark"><i class="fas fa-tools me-2 text-dark"></i>'
            f"{competency_heading}</h6>"
            f'<div class="d-flex flex-wrap gap-1">{_competency_badges(competencies)}</div>'
            "</div></div></div>"
        )
    else:
        detail_markup = details

    return (
        f'<div class="mb-5 border-start border-4 border-{accent} ps-3">'
        '<div class="d-flex justify-content-between align-items-baseline">'
        f'<h5 class="fw-bold text-{accent} mb-1">{title}</h5>'
        f'<span class="badge bg-{accent}">{period}</span>'
        "</div>"
        f'<p class="text-muted fw-bold mb-2">{institution}</p>'
        f"{detail_markup}"
        f"{_curriculum_accordion(entry, language)}"
        "</div>"
    )


def preserve_timeline_html(apps, schema_editor):
    WorkExperience = apps.get_model("portfolio", "WorkExperience")
    Education = apps.get_model("portfolio", "Education")

    for experience in WorkExperience.objects.all():
        experience.content_en = _experience_markup(experience, "en")
        experience.content_es = _experience_markup(experience, "es")
        experience.save(update_fields=["content_en", "content_es"])

    for education in Education.objects.all():
        education.content_en = _education_markup(education, "en")
        education.content_es = _education_markup(education, "es")
        education.save(update_fields=["content_en", "content_es"])


class Migration(migrations.Migration):

    dependencies = [
        ("portfolio", "0027_seed_work_experience_and_education"),
    ]

    operations = [
        migrations.AddField(
            model_name="education",
            name="content_en",
            field=models.TextField(
                default="",
                help_text="Enter the complete English education markup, including accordion and CSS styles.",
                verbose_name="HTML/CSS content (EN)",
            ),
        ),
        migrations.AddField(
            model_name="education",
            name="content_es",
            field=models.TextField(
                default="",
                help_text="Enter the complete Spanish education markup, including accordion and CSS styles.",
                verbose_name="HTML/CSS content (ES)",
            ),
        ),
        migrations.AddField(
            model_name="workexperience",
            name="content_en",
            field=models.TextField(
                default="",
                help_text="Enter the complete English card markup, including any CSS styles.",
                verbose_name="HTML/CSS content (EN)",
            ),
        ),
        migrations.AddField(
            model_name="workexperience",
            name="content_es",
            field=models.TextField(
                default="",
                help_text="Enter the complete Spanish card markup, including any CSS styles.",
                verbose_name="HTML/CSS content (ES)",
            ),
        ),
        migrations.RunPython(
            preserve_timeline_html,
            migrations.RunPython.noop,
        ),
        migrations.RemoveField(
            model_name="education",
            name="accent",
        ),
        migrations.RemoveField(
            model_name="education",
            name="curriculum_en",
        ),
        migrations.RemoveField(
            model_name="education",
            name="curriculum_es",
        ),
        migrations.RemoveField(
            model_name="education",
            name="details_en",
        ),
        migrations.RemoveField(
            model_name="education",
            name="details_es",
        ),
        migrations.RemoveField(
            model_name="education",
            name="institution_en",
        ),
        migrations.RemoveField(
            model_name="education",
            name="institution_es",
        ),
        migrations.RemoveField(
            model_name="education",
            name="period_en",
        ),
        migrations.RemoveField(
            model_name="education",
            name="period_es",
        ),
        migrations.RemoveField(
            model_name="education",
            name="title_en",
        ),
        migrations.RemoveField(
            model_name="education",
            name="title_es",
        ),
        migrations.RemoveField(
            model_name="workexperience",
            name="description_en",
        ),
        migrations.RemoveField(
            model_name="workexperience",
            name="description_es",
        ),
        migrations.RemoveField(
            model_name="workexperience",
            name="location_en",
        ),
        migrations.RemoveField(
            model_name="workexperience",
            name="location_es",
        ),
        migrations.RemoveField(
            model_name="workexperience",
            name="organization_en",
        ),
        migrations.RemoveField(
            model_name="workexperience",
            name="organization_es",
        ),
        migrations.RemoveField(
            model_name="workexperience",
            name="period_en",
        ),
        migrations.RemoveField(
            model_name="workexperience",
            name="period_es",
        ),
        migrations.RemoveField(
            model_name="workexperience",
            name="title_en",
        ),
        migrations.RemoveField(
            model_name="workexperience",
            name="title_es",
        ),
    ]
