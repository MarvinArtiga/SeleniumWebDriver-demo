import pytest
from datetime import datetime
from docx import Document
from docx.shared import Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT

# Lista global donde se guardan los resultados
resultados = []

REPORT_FILE = "reporte_pruebas.docx"
BASE_URL = "http://localhost:5173"


def generar_reporte():
    if not resultados:
        print("⚠️ No hay resultados para generar el reporte.")
        return

    doc = Document()

    # Estilo base
    style = doc.styles['Normal']
    font = style.font
    font.name = 'Calibri'
    font.size = Pt(11)

    # ===== TÍTULO =====
    titulo = doc.add_paragraph()
    run = titulo.add_run("REPORTE DE PRUEBAS AUTOMATIZADAS")
    run.bold = True
    run.font.size = Pt(20)
    run.font.color.rgb = RGBColor(30, 58, 138)
    titulo.alignment = WD_ALIGN_PARAGRAPH.CENTER

    subtitulo = doc.add_paragraph()
    run = subtitulo.add_run("Formulario de Login • Selenium + pytest")
    run.font.size = Pt(12)
    run.font.color.rgb = RGBColor(71, 85, 105)
    subtitulo.alignment = WD_ALIGN_PARAGRAPH.CENTER

    doc.add_paragraph("─" * 60).alignment = WD_ALIGN_PARAGRAPH.CENTER
    doc.add_paragraph()

    # ===== INFORMACIÓN GENERAL =====
    p = doc.add_paragraph()
    p.add_run("Fecha de ejecución: ").bold = True
    p.add_run(datetime.now().strftime("%d/%m/%Y  %H:%M:%S"))

    p = doc.add_paragraph()
    p.add_run("URL probada: ").bold = True
    p.add_run(BASE_URL)

    p = doc.add_paragraph()
    p.add_run("Herramientas: ").bold = True
    p.add_run("Selenium + pytest + Python")

    doc.add_paragraph()

    # ===== RESUMEN =====
    total = len(resultados)
    exitosos = sum(1 for r in resultados if r["estado"] == "EXITOSO")
    fallidos = total - exitosos

    titulo_resumen = doc.add_paragraph()
    run = titulo_resumen.add_run("RESUMEN DE RESULTADOS")
    run.bold = True
    run.font.size = Pt(14)
    run.font.color.rgb = RGBColor(30, 58, 138)

    tabla = doc.add_table(rows=4, cols=2)
    tabla.style = 'Table Grid'
    tabla.alignment = WD_TABLE_ALIGNMENT.CENTER

    datos = [
        ("Total de pruebas", str(total)),
        ("Pruebas exitosas", str(exitosos)),
        ("Pruebas fallidas", str(fallidos)),
        ("Estado general", "APROBADO" if fallidos == 0 else "CON FALLOS")
    ]

    for i, (concepto, valor) in enumerate(datos):
        celda1 = tabla.rows[i].cells[0]
        celda2 = tabla.rows[i].cells[1]

        celda1.text = concepto
        celda2.text = valor
        celda1.paragraphs[0].runs[0].bold = True

        if i == 3:
            run = celda2.paragraphs[0].runs[0]
            run.bold = True
            if fallidos == 0:
                run.font.color.rgb = RGBColor(22, 163, 74)   # Verde
            else:
                run.font.color.rgb = RGBColor(220, 38, 38)   # Rojo

    doc.add_paragraph()

    # ===== DETALLE DE CADA PRUEBA =====
    titulo_detalle = doc.add_paragraph()
    run = titulo_detalle.add_run("DETALLE DE PRUEBAS")
    run.bold = True
    run.font.size = Pt(14)
    run.font.color.rgb = RGBColor(30, 58, 138)

    for i, prueba in enumerate(resultados, 1):
        # Nombre
        p = doc.add_paragraph()
        run = p.add_run(f"{i}. {prueba['nombre']}")
        run.bold = True
        run.font.size = Pt(12)

        doc.add_paragraph(f"Descripción: {prueba['descripcion']}")

        # Estado con color
        p_estado = doc.add_paragraph()
        p_estado.add_run("Estado: ").bold = True
        run_estado = p_estado.add_run(prueba['estado'])
        run_estado.bold = True
        if prueba['estado'] == "EXITOSO":
            run_estado.font.color.rgb = RGBColor(22, 163, 74)
        else:
            run_estado.font.color.rgb = RGBColor(220, 38, 38)

        doc.add_paragraph(f"Duración: {prueba['duracion']} segundos")
        doc.add_paragraph(f"Detalle: {prueba['mensaje']}")
        doc.add_paragraph()

    # ===== PIE =====
    doc.add_paragraph("─" * 60).alignment = WD_ALIGN_PARAGRAPH.CENTER

    pie = doc.add_paragraph()
    run = pie.add_run("Reporte generado automáticamente con Selenium + pytest")
    run.italic = True
    run.font.size = Pt(9)
    run.font.color.rgb = RGBColor(100, 116, 139)
    pie.alignment = WD_ALIGN_PARAGRAPH.CENTER

    # Guardar siempre en la carpeta tests/
    doc.save(REPORT_FILE)
    print(f"\n✅ Reporte generado correctamente: tests/{REPORT_FILE}")


# Hook que se ejecuta al terminar TODAS las pruebas
def pytest_sessionfinish(session, exitstatus):
    generar_reporte()