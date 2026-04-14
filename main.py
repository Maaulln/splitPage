import csv
import re
from pathlib import Path

# lokasi file
csv_path = Path("DATA.csv")
output_dir = Path("Tiktok")


def sanitize_filename(name: str) -> str:
    """Hilangkan karakter yang tidak valid untuk nama file."""
    cleaned = re.sub(r'[\\/:*?"<>|]', "", name).strip()
    return re.sub(r"\s+", " ", cleaned)


def page_number_key(file_path: Path) -> int:
    """Ambil angka dari nama file seperti halaman_81.pdf untuk sorting."""
    match = re.search(r"(\d+)", file_path.stem)
    return int(match.group(1)) if match else 0


# ambil nama dari DATA.csv mulai baris kedua (skip header)
names = []
with csv_path.open("r", encoding="utf-8", newline="") as csv_file:
    reader = csv.reader(csv_file, delimiter=";")
    next(reader, None)
    for row in reader:
        if row and row[0].strip():
            names.append(row[0].strip())

# ambil semua file PDF di folder output dan urutkan berdasarkan angka halaman
pdf_files = sorted(output_dir.glob("*.pdf"), key=page_number_key)

if not pdf_files:
    print("Tidak ada file PDF di folder output.")
    raise SystemExit(0)

total_to_rename = min(len(pdf_files), len(names))
if total_to_rename == 0:
    print("Tidak ada data nama atau file PDF untuk diproses.")
    raise SystemExit(0)

print(f"Jumlah file PDF ditemukan: {len(pdf_files)}")
print(f"Jumlah nama dari CSV (baris ke-2 dst): {len(names)}")
print(f"File yang akan di-rename: {total_to_rename}")

# step 1: rename ke nama sementara agar aman dari bentrok nama
temp_files = []
for idx in range(total_to_rename):
    src = pdf_files[idx]
    temp = src.with_name(f"__tmp_rename_{idx+1}.pdf")
    src.rename(temp)
    temp_files.append(temp)

# step 2: rename ke nama akhir berdasarkan CSV
used_names = {}
for idx in range(total_to_rename):
    base_name = sanitize_filename(names[idx])
    if not base_name:
        base_name = f"tanpa_nama_{idx+1}"

    used_names[base_name] = used_names.get(base_name, 0) + 1
    suffix = f"_{used_names[base_name]}" if used_names[base_name] > 1 else ""
    final_name = f"{base_name}{suffix}.pdf"
    final_path = output_dir / final_name

    temp_files[idx].rename(final_path)
    print(f"{idx+1}. {temp_files[idx].name} -> {final_name}")

if len(pdf_files) > len(names):
    print(
        f"Catatan: {len(pdf_files) - len(names)} file tidak di-rename karena data CSV habis."
    )