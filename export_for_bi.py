import sqlite3
import openpyxl

DB_PATH = "data/movies.db"
OUT_XLSX = "movies_bi.xlsx"

def export_to_excel():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%';")
    tables = [row[0] for row in cursor.fetchall()]

    wb = openpyxl.Workbook()
    # Remove default blank sheet
    wb.remove(wb.active)

    for table in tables:
        ws = wb.create_sheet(title=table)
        cursor.execute(f"SELECT * FROM {table};")
        headers = [desc[0] for desc in cursor.description]
        ws.append(headers)
        for row in cursor.fetchall():
            ws.append(list(row))
        print(f"Added sheet '{table}'")

    wb.save(OUT_XLSX)
    conn.close()
    print(f"Saved {OUT_XLSX}")

if __name__ == "__main__":
    export_to_excel()