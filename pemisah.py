from PyPDF2 import PdfReader, PdfWriter

# file pdf sumber
input_pdf = "input.pdf"

# membaca pdf
reader = PdfReader(input_pdf)

# jumlah halaman
total_pages = len(reader.pages)

print(f"Total halaman: {total_pages}")

# loop setiap halaman
for i in range(total_pages):
    writer = PdfWriter()

    # ambil halaman ke-i
    writer.add_page(reader.pages[i])

    # nama file output
    output_filename = f"halaman_{i+1}.pdf"

    # simpan file
    with open(output_filename, "wb") as output_file:
        writer.write(output_file)

    print(f"Berhasil membuat {output_filename}")