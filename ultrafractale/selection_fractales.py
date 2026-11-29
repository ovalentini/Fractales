from docx import Document
from docx.shared import Inches
from docx.enum.text import WD_PARAGRAPH_ALIGNMENT
import os

# Dossier contenant les fractales
image_folder = r"C:\Users\ovale\Pictures\Fractals UltraFractale\Old Fractals"

# Extensions autorisées
extensions = (".jpg", ".jpeg", ".png", ".bmp", ".webp")

# Création du document
doc = Document()

title = doc.add_heading('Sélection de fractales', level=1)
title.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER

# Liste triée
images = sorted(
    f for f in os.listdir(image_folder)
    if f.lower().endswith(extensions)
)

# Tableau 2 colonnes
table = doc.add_table(rows=0, cols=2)
table.autofit = True

counter = 1

for i in range(0, len(images), 2):

    row = table.add_row().cells

    for col in range(2):

        index = i + col

        if index < len(images):

            filename = images[index]
            filepath = os.path.join(image_folder, filename)

            # Image
            p_img = row[col].paragraphs[0]
            p_img.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER

            run = p_img.add_run()

            try:
                run.add_picture(filepath, width=Inches(2.3))

                # Légende
                p_caption = row[col].add_paragraph()
                p_caption.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER

                numero = f"N°{counter:03d}"

                p_caption.add_run(
                    f"{numero} - {filename}"
                )

                counter += 1

            except Exception as e:
                print(f"Erreur : {filename}")
                print(e)

# Sauvegarde
output_file = "Selection_Fractales_CICPF.docx"
doc.save(output_file)

print(f"Document créé : {output_file}")