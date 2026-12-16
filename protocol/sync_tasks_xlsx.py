"""Sinkronisasi ringkasan task WNID ke TASKS/00_WNID_TASK_SUMMARY.xlsx.

Membaca data aktual dari protocol/WORK_QUEUE.md, file per-ID di TASKS/WNID-*.md,
dan protocol/DECISION_LOG.md, lalu menghasilkan file Excel (.xlsx) tanpa
dependency eksternal agar dapat dijalankan di environment Python standar.
"""

from __future__ import annotations

import datetime as dt
import re
import zipfile
from pathlib import Path
from xml.sax.saxutils import escape


ROOT_DIR = Path(__file__).resolve().parent.parent
TASKS_DIR = ROOT_DIR / "TASKS"
WORK_QUEUE_PATH = ROOT_DIR / "protocol" / "WORK_QUEUE.md"
DECISION_LOG_PATH = ROOT_DIR / "protocol" / "DECISION_LOG.md"
OUTPUT_XLSX = TASKS_DIR / "00_WNID_TASK_SUMMARY.xlsx"


def col_letter(idx: int) -> str:
    """Convert 1-based column index to Excel column letters (e.g. 1 -> A)."""
    result = []
    while idx > 0:
        idx, rem = divmod(idx - 1, 26)
        result.append(chr(65 + rem))
    return "".join(reversed(result))


def parse_work_queue(path: Path) -> list[dict[str, str]]:
    """Parse tasks and priorities from protocol/WORK_QUEUE.md."""
    tasks: list[dict[str, str]] = []
    current_priority = ""
    for raw_line in path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if line.startswith("## P"):
            current_priority = line.lstrip("#").strip()
            continue
        if line.startswith("| WNID-"):
            parts = [p.strip() for p in line.strip("|").split("|")]
            if len(parts) >= 5:
                tasks.append(
                    {
                        "id": parts[0],
                        "priority": current_priority,
                        "task": parts[1],
                        "owner": parts[2],
                        "status": parts[3],
                        "queue_output": parts[4],
                    }
                )
    return tasks


def parse_task_detail(path: Path) -> dict[str, str]:
    """Extract key sections from TASKS/WNID-xxx.md."""
    if not path.exists():
        return {
            "updated": "-",
            "summary": "-",
            "progress": "-",
            "blocker": "-",
            "output_ref": "-",
        }

    text = path.read_text(encoding="utf-8")
    updated_match = re.search(r"-\s+\*\*Terakhir Diperbarui:\*\*\s*(.+)", text)
    updated = updated_match.group(1).strip() if updated_match else "-"

    sections: dict[str, list[str]] = {}
    current_section: str | None = None
    for raw_line in text.splitlines():
        line = raw_line.rstrip()
        if line.startswith("## "):
            current_section = line[3:].strip()
            sections[current_section] = []
        elif current_section is not None and line.strip():
            sections[current_section].append(line.strip())

    def join_section(name: str) -> str:
        lines = sections.get(name, [])
        cleaned = [re.sub(r"^-\s+", "• ", l).replace("**", "") for l in lines]
        return "\n".join(cleaned) if cleaned else "-"

    return {
        "updated": updated,
        "summary": join_section("Ringkasan & Cakupan"),
        "progress": join_section("Status & Progres Terbaru"),
        "blocker": join_section("Dependency & Blocker"),
        "output_ref": join_section("Output & Referensi Terkait"),
    }


def parse_decisions(path: Path) -> list[dict[str, str]]:
    """Parse approved decisions from protocol/DECISION_LOG.md."""
    decisions: list[dict[str, str]] = []
    if not path.exists():
        return decisions
    for raw_line in path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if line.startswith("| WNID-DEC-"):
            parts = [p.strip() for p in line.strip("|").split("|")]
            if len(parts) >= 4:
                decisions.append(
                    {
                        "id": parts[0],
                        "date": parts[1],
                        "decision": parts[2],
                        "status": parts[3],
                    }
                )
    return decisions


def build_styles_xml() -> str:
    """Create OOXML styles.xml with header, body, and status badge styles."""
    # Fills: 0=none, 1=gray125 (required by Excel), 2=header navy, 3=zebra,
    # 4=DONE green, 5=READY blue, 6=IN_PROGRESS yellow, 7=WAITING orange,
    # 8=BLOCKED red, 9=BACKLOG gray, 10=title dark slate
    fills = [
        '<fill><patternFill patternType="none"/></fill>',
        '<fill><patternFill patternType="gray125"/></fill>',
        '<fill><patternFill patternType="solid"><fgColor rgb="FF1F4E78"/></patternFill></fill>',
        '<fill><patternFill patternType="solid"><fgColor rgb="FFF7F9FC"/></patternFill></fill>',
        '<fill><patternFill patternType="solid"><fgColor rgb="FFD4EDDA"/></patternFill></fill>',
        '<fill><patternFill patternType="solid"><fgColor rgb="FFD1ECF1"/></patternFill></fill>',
        '<fill><patternFill patternType="solid"><fgColor rgb="FFFFF3CD"/></patternFill></fill>',
        '<fill><patternFill patternType="solid"><fgColor rgb="FFFFE5CC"/></patternFill></fill>',
        '<fill><patternFill patternType="solid"><fgColor rgb="FFF8D7DA"/></patternFill></fill>',
        '<fill><patternFill patternType="solid"><fgColor rgb="FFE9ECEF"/></patternFill></fill>',
        '<fill><patternFill patternType="solid"><fgColor rgb="FF0F2C47"/></patternFill></fill>',
    ]
    fonts = [
        # 0: regular
        '<font><sz val="10"/><color rgb="FF1A1A1A"/><name val="Calibri"/></font>',
        # 1: header white bold
        '<font><b/><sz val="10"/><color rgb="FFFFFFFF"/><name val="Calibri"/></font>',
        # 2: bold dark
        '<font><b/><sz val="10"/><color rgb="FF1A1A1A"/><name val="Calibri"/></font>',
        # 3: title white bold 13
        '<font><b/><sz val="13"/><color rgb="FFFFFFFF"/><name val="Calibri"/></font>',
        # 4: DONE green bold
        '<font><b/><sz val="10"/><color rgb="FF155724"/><name val="Calibri"/></font>',
        # 5: READY blue bold
        '<font><b/><sz val="10"/><color rgb="FF0C5460"/><name val="Calibri"/></font>',
        # 6: IN_PROGRESS amber bold
        '<font><b/><sz val="10"/><color rgb="FF856404"/><name val="Calibri"/></font>',
        # 7: WAITING orange bold
        '<font><b/><sz val="10"/><color rgb="FF8A4500"/><name val="Calibri"/></font>',
        # 8: BLOCKED red bold
        '<font><b/><sz val="10"/><color rgb="FF721C24"/><name val="Calibri"/></font>',
        # 9: BACKLOG gray bold
        '<font><b/><sz val="10"/><color rgb="FF495057"/><name val="Calibri"/></font>',
    ]
    borders = [
        '<border><left/><right/><top/><bottom/><diagonal/></border>',
        (
            '<border>'
            '<left style="thin"><color rgb="FFD0D7DE"/></left>'
            '<right style="thin"><color rgb="FFD0D7DE"/></right>'
            '<top style="thin"><color rgb="FFD0D7DE"/></top>'
            '<bottom style="thin"><color rgb="FFD0D7DE"/></bottom>'
            '<diagonal/>'
            '</border>'
        ),
    ]
    # cellXfs indices:
    # 0: default
    # 1: header (font 1, fill 2, border 1, center/wrap)
    # 2: body wrap left top (font 0, fill 0, border 1)
    # 3: body bold center top (font 2, fill 0, border 1)
    # 4: title banner (font 3, fill 10, border 1)
    # 5: DONE badge (font 4, fill 4, border 1)
    # 6: READY badge (font 5, fill 5, border 1)
    # 7: IN_PROGRESS badge (font 6, fill 6, border 1)
    # 8: WAITING_FOR_APPROVAL badge (font 7, fill 7, border 1)
    # 9: BLOCKED badge (font 8, fill 8, border 1)
    # 10: BACKLOG badge (font 9, fill 9, border 1)
    # 11: body zebra wrap left top (font 0, fill 3, border 1)
    # 12: body zebra bold center top (font 2, fill 3, border 1)
    # 13: numeric center bold (font 2, fill 0, border 1)
    xfs = [
        '<xf numFmtId="0" fontId="0" fillId="0" borderId="0" xfId="0"/>',
        '<xf numFmtId="0" fontId="1" fillId="2" borderId="1" xfId="0" applyFont="1" applyFill="1" applyBorder="1" applyAlignment="1"><alignment horizontal="center" vertical="center" wrapText="1"/></xf>',
        '<xf numFmtId="0" fontId="0" fillId="0" borderId="1" xfId="0" applyFont="1" applyBorder="1" applyAlignment="1"><alignment horizontal="left" vertical="top" wrapText="1"/></xf>',
        '<xf numFmtId="0" fontId="2" fillId="0" borderId="1" xfId="0" applyFont="1" applyBorder="1" applyAlignment="1"><alignment horizontal="center" vertical="top" wrapText="1"/></xf>',
        '<xf numFmtId="0" fontId="3" fillId="10" borderId="1" xfId="0" applyFont="1" applyFill="1" applyBorder="1" applyAlignment="1"><alignment horizontal="left" vertical="center"/></xf>',
        '<xf numFmtId="0" fontId="4" fillId="4" borderId="1" xfId="0" applyFont="1" applyFill="1" applyBorder="1" applyAlignment="1"><alignment horizontal="center" vertical="top" wrapText="1"/></xf>',
        '<xf numFmtId="0" fontId="5" fillId="5" borderId="1" xfId="0" applyFont="1" applyFill="1" applyBorder="1" applyAlignment="1"><alignment horizontal="center" vertical="top" wrapText="1"/></xf>',
        '<xf numFmtId="0" fontId="6" fillId="6" borderId="1" xfId="0" applyFont="1" applyFill="1" applyBorder="1" applyAlignment="1"><alignment horizontal="center" vertical="top" wrapText="1"/></xf>',
        '<xf numFmtId="0" fontId="7" fillId="7" borderId="1" xfId="0" applyFont="1" applyFill="1" applyBorder="1" applyAlignment="1"><alignment horizontal="center" vertical="top" wrapText="1"/></xf>',
        '<xf numFmtId="0" fontId="8" fillId="8" borderId="1" xfId="0" applyFont="1" applyFill="1" applyBorder="1" applyAlignment="1"><alignment horizontal="center" vertical="top" wrapText="1"/></xf>',
        '<xf numFmtId="0" fontId="9" fillId="9" borderId="1" xfId="0" applyFont="1" applyFill="1" applyBorder="1" applyAlignment="1"><alignment horizontal="center" vertical="top" wrapText="1"/></xf>',
        '<xf numFmtId="0" fontId="0" fillId="3" borderId="1" xfId="0" applyFont="1" applyFill="1" applyBorder="1" applyAlignment="1"><alignment horizontal="left" vertical="top" wrapText="1"/></xf>',
        '<xf numFmtId="0" fontId="2" fillId="3" borderId="1" xfId="0" applyFont="1" applyFill="1" applyBorder="1" applyAlignment="1"><alignment horizontal="center" vertical="top" wrapText="1"/></xf>',
        '<xf numFmtId="0" fontId="2" fillId="0" borderId="1" xfId="0" applyFont="1" applyBorder="1" applyAlignment="1"><alignment horizontal="center" vertical="center"/></xf>',
    ]

    return (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<styleSheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">'
        f'<fonts count="{len(fonts)}">{"".join(fonts)}</fonts>'
        f'<fills count="{len(fills)}">{"".join(fills)}</fills>'
        f'<borders count="{len(borders)}">{"".join(borders)}</borders>'
        '<cellStyleXfs count="1"><xf numFmtId="0" fontId="0" fillId="0" borderId="0"/></cellStyleXfs>'
        f'<cellXfs count="{len(xfs)}">{"".join(xfs)}</cellXfs>'
        '<cellStyles count="1"><cellStyle name="Normal" xfId="0" builtinId="0"/></cellStyles>'
        '</styleSheet>'
    )


def inline_cell(ref: str, value: str, style: int) -> str:
    """Create inline string OOXML cell."""
    escaped = escape(value)
    return f'<c r="{ref}" s="{style}" t="inlineStr"><is><t xml:space="preserve">{escaped}</t></is></c>'


def formula_cell(ref: str, formula: str, style: int) -> str:
    """Create formula OOXML cell."""
    return f'<c r="{ref}" s="{style}"><f>{escape(formula)}</f></c>'


def build_task_sheet_xml(rows: list[dict[str, str]]) -> str:
    """Build Sheet 1 (Task Summary)."""
    headers = [
        ("ID", 11),
        ("Prioritas", 26),
        ("Task", 34),
        ("Owner", 12),
        ("Status", 20),
        ("Ringkasan & Cakupan", 46),
        ("Progres Terbaru", 42),
        ("Dependency & Blocker", 36),
        ("Output & Referensi Terkait", 42),
        ("Terakhir Diperbarui", 21),
        ("File Detail", 18),
    ]
    status_style_map = {
        "DONE": 5,
        "READY": 6,
        "IN_PROGRESS": 7,
        "WAITING_FOR_APPROVAL": 8,
        "BLOCKED": 9,
        "BACKLOG": 10,
    }

    cols_xml = "".join(
        f'<col min="{i}" max="{i}" width="{w}" customWidth="1"/>'
        for i, (_, w) in enumerate(headers, start=1)
    )

    sheet_rows = []
    # Header row
    header_cells = "".join(
        inline_cell(f"{col_letter(i)}1", title, 1)
        for i, (title, _) in enumerate(headers, start=1)
    )
    sheet_rows.append(f'<row r="1" ht="28" customHeight="1">{header_cells}</row>')

    # Data rows
    for idx, item in enumerate(rows, start=2):
        zebra = idx % 2 == 1
        body_style = 11 if zebra else 2
        bold_center_style = 12 if zebra else 3
        st_style = status_style_map.get(item["status"], bold_center_style)

        values = [
            (item["id"], bold_center_style),
            (item["priority"], body_style),
            (item["task"], body_style),
            (item["owner"], bold_center_style),
            (item["status"], st_style),
            (item["summary"], body_style),
            (item["progress"], body_style),
            (item["blocker"], body_style),
            (item["output_ref"], body_style),
            (item["updated"], bold_center_style),
            (f'TASKS/{item["id"]}.md', body_style),
        ]
        # Estimate row height from longest multi-line cell
        max_lines = max(
            sum(max(1, (len(line) // 38) + 1) for line in val.splitlines() or [""])
            for val, _ in values
        )
        row_height = min(max(24, max_lines * 15 + 6), 140)
        cells_xml = "".join(
            inline_cell(f"{col_letter(c_idx)}{idx}", val, style)
            for c_idx, (val, style) in enumerate(values, start=1)
        )
        sheet_rows.append(
            f'<row r="{idx}" ht="{row_height}" customHeight="1">{cells_xml}</row>'
        )

    last_col = col_letter(len(headers))
    last_row = len(rows) + 1
    return (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">'
        '<sheetViews>'
        '<sheetView tabSelected="1" workbookViewId="0">'
        '<pane ySplit="1" topLeftCell="A2" activePane="bottomLeft" state="frozen"/>'
        '</sheetView>'
        '</sheetViews>'
        '<sheetFormatPr defaultRowHeight="18"/>'
        f'<cols>{cols_xml}</cols>'
        f'<sheetData>{"".join(sheet_rows)}</sheetData>'
        f'<autoFilter ref="A1:{last_col}{last_row}"/>'
        '</worksheet>'
    )


def build_overview_sheet_xml(
    task_count: int, decisions: list[dict[str, str]], synced_at: str
) -> str:
    """Build Sheet 2 (Ringkasan & Aturan)."""
    cols_xml = (
        '<col min="1" max="1" width="24" customWidth="1"/>'
        '<col min="2" max="2" width="18" customWidth="1"/>'
        '<col min="3" max="3" width="68" customWidth="1"/>'
        '<col min="4" max="4" width="16" customWidth="1"/>'
    )
    last_task_row = task_count + 1
    status_range = f"'Task Summary'!$E$2:$E${last_task_row}"

    rows_xml: list[str] = []
    # Title
    rows_xml.append(
        '<row r="1" ht="30" customHeight="1">'
        + inline_cell("A1", "WNID — RINGKASAN TASK & ATURAN SINKRONISASI", 4)
        + inline_cell("B1", "", 4)
        + inline_cell("C1", "", 4)
        + inline_cell("D1", "", 4)
        + "</row>"
    )
    rows_xml.append(
        '<row r="2" ht="22" customHeight="1">'
        + inline_cell("A2", "Terakhir Disinkronkan", 3)
        + inline_cell("B2", synced_at, 2)
        + inline_cell("C2", "Sumber Induk: protocol/WORK_QUEUE.md & TASKS/WNID-*.md", 2)
        + inline_cell("D2", "", 2)
        + "</row>"
    )
    rows_xml.append('<row r="3" ht="12" customHeight="1"/>')

    # Status breakdown table
    rows_xml.append(
        '<row r="4" ht="24" customHeight="1">'
        + inline_cell("A4", "Status Task", 1)
        + inline_cell("B4", "Jumlah", 1)
        + inline_cell("C4", "Keterangan", 1)
        + inline_cell("D4", "Aturan", 1)
        + "</row>"
    )
    status_rows = [
        ("DONE", 5, "Task selesai dan terverifikasi / disetujui Product Owner", "Boleh lanjut downstream"),
        ("READY", 6, "Scope & acuan jelas, siap dikerjakan", "Boleh dikerjakan"),
        ("IN_PROGRESS", 7, "Sedang dikerjakan", "Pantau output"),
        ("WAITING_FOR_APPROVAL", 8, "Menunggu review / persetujuan Product Owner", "Jangan dikunci sepihak"),
        ("BLOCKED", 9, "Tertahan dependency atau menunggu materi PO", "Dilarang coding"),
        ("BACKLOG", 10, "Belum masuk jadwal aktif / menunggu tahap lanjut", "Menunggu prioritas"),
    ]
    r_num = 5
    for st, st_style, desc, rule in status_rows:
        rows_xml.append(
            f'<row r="{r_num}" ht="22" customHeight="1">'
            + inline_cell(f"A{r_num}", st, st_style)
            + formula_cell(f"B{r_num}", f'COUNTIF({status_range},"{st}")', 13)
            + inline_cell(f"C{r_num}", desc, 2)
            + inline_cell(f"D{r_num}", rule, 2)
            + "</row>"
        )
        r_num += 1

    # Total row
    rows_xml.append(
        f'<row r="{r_num}" ht="24" customHeight="1">'
        + inline_cell(f"A{r_num}", "TOTAL TASK", 3)
        + formula_cell(f"B{r_num}", "SUM(B5:B10)", 13)
        + inline_cell(f"C{r_num}", "Seluruh task pada protocol/WORK_QUEUE.md", 2)
        + inline_cell(f"D{r_num}", "", 2)
        + "</row>"
    )
    r_num += 2

    # Sync rules section
    rows_xml.append(
        f'<row r="{r_num}" ht="24" customHeight="1">'
        + inline_cell(f"A{r_num}", "Aturan Folder TASKS", 1)
        + inline_cell(f"B{r_num}", "Berlaku Untuk", 1)
        + inline_cell(f"C{r_num}", "Ketentuan", 1)
        + inline_cell(f"D{r_num}", "Status", 1)
        + "</row>"
    )
    r_num += 1
    rules = [
        ("Sinkronisasi Induk", "Agy & Codex", "Setiap perubahan pada protocol/WORK_QUEUE.md wajib disinkronkan ke TASKS/WNID-xxx.md dan 00_WNID_TASK_SUMMARY.xlsx (jalankan python protocol/sync_tasks_xlsx.py).", "WAJIB"),
        ("Gerbang Ready", "Codex", "Codex hanya boleh mengerjakan task berstatus READY yang memiliki acceptance criteria jelas dan persetujuan desain.", "WAJIB"),
        ("Gerbang Blocked", "Agy & Codex", "Task berstatus BLOCKED (termasuk WNID-001/002/010/024) tidak boleh dikerjakan sebelum dependency terpenuhi.", "WAJIB"),
        ("Change Control", "Agy & Codex", "Perubahan keputusan produk atau prioritas wajib mendapat persetujuan Product Owner di protocol/DECISION_LOG.md.", "WAJIB"),
    ]
    for title, actor, detail, badge in rules:
        rows_xml.append(
            f'<row r="{r_num}" ht="34" customHeight="1">'
            + inline_cell(f"A{r_num}", title, 3)
            + inline_cell(f"B{r_num}", actor, 3)
            + inline_cell(f"C{r_num}", detail, 2)
            + inline_cell(f"D{r_num}", badge, 5)
            + "</row>"
        )
        r_num += 1

    r_num += 1
    # Decisions section
    rows_xml.append(
        f'<row r="{r_num}" ht="24" customHeight="1">'
        + inline_cell(f"A{r_num}", "Decision ID", 1)
        + inline_cell(f"B{r_num}", "Tanggal", 1)
        + inline_cell(f"C{r_num}", "Keputusan Product Owner (DECISION_LOG.md)", 1)
        + inline_cell(f"D{r_num}", "Status", 1)
        + "</row>"
    )
    r_num += 1
    for dec in decisions:
        rows_xml.append(
            f'<row r="{r_num}" ht="30" customHeight="1">'
            + inline_cell(f"A{r_num}", dec["id"], 3)
            + inline_cell(f"B{r_num}", dec["date"], 3)
            + inline_cell(f"C{r_num}", dec["decision"], 2)
            + inline_cell(f"D{r_num}", dec["status"], 5)
            + "</row>"
        )
        r_num += 1

    return (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">'
        '<sheetViews><sheetView workbookViewId="0"/></sheetViews>'
        '<sheetFormatPr defaultRowHeight="18"/>'
        f'<cols>{cols_xml}</cols>'
        f'<sheetData>{"".join(rows_xml)}</sheetData>'
        '<mergeCells count="1"><mergeCell ref="A1:D1"/></mergeCells>'
        '</worksheet>'
    )


def write_xlsx(tasks: list[dict[str, str]], decisions: list[dict[str, str]], synced_at: str) -> None:
    """Write valid OOXML .xlsx file to OUTPUT_XLSX."""
    content_types = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
        '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
        '<Default Extension="xml" ContentType="application/xml"/>'
        '<Override PartName="/xl/workbook.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"/>'
        '<Override PartName="/xl/worksheets/sheet1.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/>'
        '<Override PartName="/xl/worksheets/sheet2.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/>'
        '<Override PartName="/xl/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.styles+xml"/>'
        '</Types>'
    )
    root_rels = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
        '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="xl/workbook.xml"/>'
        '</Relationships>'
    )
    workbook_xml = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<workbook xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" '
        'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">'
        '<sheets>'
        '<sheet name="Task Summary" sheetId="1" r:id="rId1"/>'
        '<sheet name="Ringkasan &amp; Aturan" sheetId="2" r:id="rId2"/>'
        '</sheets>'
        '<calcPr calcId="191029" fullCalcOnLoad="1"/>'
        '</workbook>'
    )
    workbook_rels = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
        '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet" Target="worksheets/sheet1.xml"/>'
        '<Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet" Target="worksheets/sheet2.xml"/>'
        '<Relationship Id="rId3" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/>'
        '</Relationships>'
    )

    sheet1 = build_task_sheet_xml(tasks)
    sheet2 = build_overview_sheet_xml(len(tasks), decisions, synced_at)
    styles = build_styles_xml()

    with zipfile.ZipFile(OUTPUT_XLSX, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        zf.writestr("[Content_Types].xml", content_types.encode("utf-8"))
        zf.writestr("_rels/.rels", root_rels.encode("utf-8"))
        zf.writestr("xl/workbook.xml", workbook_xml.encode("utf-8"))
        zf.writestr("xl/_rels/workbook.xml.rels", workbook_rels.encode("utf-8"))
        zf.writestr("xl/styles.xml", styles.encode("utf-8"))
        zf.writestr("xl/worksheets/sheet1.xml", sheet1.encode("utf-8"))
        zf.writestr("xl/worksheets/sheet2.xml", sheet2.encode("utf-8"))


def main() -> None:
    queue_tasks = parse_work_queue(WORK_QUEUE_PATH)
    enriched: list[dict[str, str]] = []
    for item in queue_tasks:
        detail = parse_task_detail(TASKS_DIR / f"{item['id']}.md")
        enriched.append({**item, **detail})
    decisions = parse_decisions(DECISION_LOG_PATH)
    synced_at = dt.datetime.now().strftime("%Y-%m-%d %H:%M WIB")
    write_xlsx(enriched, decisions, synced_at)
    print(f"Generated {OUTPUT_XLSX} with {len(enriched)} tasks and {len(decisions)} decisions.")


if __name__ == "__main__":
    main()
