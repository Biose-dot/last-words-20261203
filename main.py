import os

# ENTRY adalah kata-kata terakhir baterai HP di 1% sebelum layar mati:
# pesan untuk charger, power bank, dan mantan.
# Harus tetap dalam gate 1-200 karakter.
ENTRY = "Tell my charger I loved him. Tell the power bank I never really knew him. Tell your ex nothing. Goodbye."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # ENTRY ditulis apa adanya ke entry.txt di dalam MAKEFUN_OUTPUT_DIR
    # (fallback /output), karena grader berjalan dari CWD read-only
    # sehingga path output wajib dari environment.
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass

if __name__ == "__main__":
    main()
