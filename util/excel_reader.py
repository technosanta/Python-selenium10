from pathlib import Path

from openpyxl import load_workbook


def read_excel_rows(file_path, sheet_name=None, columns=None):
    """Read an Excel sheet and return one dictionary per data row."""
    workbook = load_workbook(filename=Path(file_path), data_only=True)

    try:
        worksheet = workbook[sheet_name] if sheet_name else workbook.active

        rows = worksheet.iter_rows(values_only=True)
        headers = next(rows, None)
        if headers is None:
            return []

        headers = [str(header).strip() if header is not None else "" for header in headers]

        if columns:
            missing = [column for column in columns if column not in headers]
            if missing:
                raise ValueError(f"Missing Excel columns: {', '.join(missing)}")

        data = []
        for values in rows:
            if not any(value is not None and str(value).strip() for value in values):
                continue

            row = {
                headers[index]: value
                for index, value in enumerate(values)
                if headers[index]
            }

            if columns:
                row = {column: row.get(column) for column in columns}

            data.append(row)

        return data
    finally:
        workbook.close()


def read_excel_parameters(file_path, sheet_name=None, columns=None):
    """Return Excel rows as tuples for pytest.mark.parametrize."""
    rows = read_excel_rows(file_path, sheet_name=sheet_name, columns=columns)
    if not columns:
        return [tuple(row.values()) for row in rows]

    return [tuple(row[column] for column in columns) for row in rows]


def read_excel_row(file_path, sheet_name, row_number, columns=None):
    """Read one row. row_number is the 1-based Excel row number."""
    workbook = load_workbook(filename=Path(file_path), data_only=True)

    try:
        worksheet = workbook[sheet_name]
        if row_number < 1:
            raise ValueError("row_number must be at least 1")

        headers = [
            str(cell.value).strip() if cell.value is not None else ""
            for cell in worksheet[1]
        ]

        if row_number > worksheet.max_row:
            raise ValueError(
                f"Row {row_number} does not exist in sheet '{sheet_name}'"
            )

        values = [cell.value for cell in worksheet[row_number]]
        row = {
            headers[index]: value
            for index, value in enumerate(values)
            if headers[index]
        }

        if columns:
            missing = [column for column in columns if column not in row]
            if missing:
                raise ValueError(f"Missing Excel columns: {', '.join(missing)}")
            row = {column: row[column] for column in columns}

        return row
    finally:
        workbook.close()
