import io
from PyPDF2 import PdfReader, PdfWriter
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

def concatenate_pdfs_side_by_side(pdf_path1, pdf_path2, output_path="output.pdf"):
    # Lire les fichiers PDF
    reader1 = PdfReader(pdf_path1)
    reader2 = PdfReader(pdf_path2)

    # Créer un fichier PDF de sortie
    writer = PdfWriter()

    # Vérifier que les deux fichiers PDF ont le même nombre de pages
    num_pages = min(len(reader1.pages), len(reader2.pages))

    for i in range(num_pages):
        page1 = reader1.pages[i]
        page2 = reader2.pages[i]

        # Créer un buffer pour générer un PDF avec ReportLab
        packet = io.BytesIO()
        c = canvas.Canvas(packet, pagesize=(page1.mediabox[2] + page2.mediabox[2], max(page1.mediabox[3], page2.mediabox[3])))

        # Ajouter la première page PDF
        c.translate(0, 0)
        c.drawImage(page1.extract_text(), 0, 0, width=page1.mediabox[2], height=page1.mediabox[3])

        # Ajouter la deuxième page PDF, décalée sur la droite
        c.translate(page1.mediabox[2], 0)
        c.drawImage(page2.extract_text(), 0, 0, width=page2.mediabox[2], height=page2.mediabox[3])

        # Sauvegarder cette page dans le buffer
        c.showPage()
        c.save()

        # Revenir au début du buffer et l'ajouter à notre fichier PDF de sortie
        packet.seek(0)
        new_pdf = PdfReader(packet)
        writer.add_page(new_pdf.pages[0])

    # Sauvegarder le fichier PDF final
    with open(output_path, "wb") as output_file:
        writer.write(output_file)
    print(f"Fichier PDF généré et sauvegardé sous : {output_path}")


# Exemple d'utilisation avec deux fichiers PDF
pdf_path1 = "temp_k1.pdf"
pdf_path2 = "tip_velocity_temp.pdf"
concatenate_pdfs_side_by_side(pdf_path1, pdf_path2, output_path="result.pdf")

