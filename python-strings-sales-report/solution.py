def build_sales_report(raw: str) -> str:
    """
    `raw` is multi-line text. Each meaningful line has the form
        item , quantity , price
    with arbitrary whitespace around each field.

    Processing rules, applied to every line from splitlines():
      1. Strip the line. Skip it if it is empty or starts
         with "#".
      2. Split on "," . Skip the line if it does not have
         exactly 3 fields.
      3. Strip each field. Skip the line if the quantity field
         is not made only of digits. Convert quantity with
         int() and price with float().
      4. Format the item as title case, truncated to at most 12
         characters (slice AFTER applying title case).
      5. line_total = quantity * price.

    Build these output lines, in order, joined by "\\n" with
    no trailing newline:
      - Header: f"{'ITEM':<12}{'QTY':>4}{'PRICE':>10}{'TOTAL':>12}"
      - One row per valid record, in input order:
          item (width 12, left), quantity (width 4, right),
          price (width 10, right, 2 decimals),
          line_total (width 12, right, 2 decimals, with
          thousands separators)
      - A separator line of 38 "-" characters (use *).
      - Grand total line: "TOTAL" left-aligned in width 26,
        then the sum of all line totals right-aligned in width
        12 with 2 decimals and thousands separators.
      - Summary line:
          f"Rows: {rows} | UTF-8 bytes in items: {bytes_total}"
        where `bytes_total` is the sum of the UTF-8 byte lengths
        of the formatted (title-cased, truncated) item labels.

    If there are no valid records, the report still contains the
    header, separator, a grand total of 0.00, and the summary
    with Rows: 0 and 0 bytes.
    """

    lines = raw.splitlines()
    new_lines = []
    for line in lines:
        line = line.strip()
        if not line or line.startswith('#'):
            continue
        line = [field.strip() for field in line.split(',')]
        if len(line) != 3:
            continue
        if not line[1].isdigit():
            continue 
        try:
            quantity = int(line[1])
            price = float(line[2])
        except ValueError:
            continue
        item = line[0].title()[:12]
        line_total = quantity*price
        new_lines.append([item, quantity, price, line_total])

    out_line = []
    out_line.append(
        f"{'ITEM':<12}{'QTY':>4}{'PRICE':>10}{'TOTAL':>12}"
    )
    total = 0
    bytes_total = 0
    for i in range(len(new_lines)):
        out_line.append(f'{new_lines[i][0]:<12}{new_lines[i][1]:>4}{new_lines[i][2]:>10.2f}{new_lines[i][3]:>12,.2f}')
        total += new_lines[i][3] 
        bytes_total += len(new_lines[i][0].encode("UTF-8"))
    out_line.append("-"*38)
    out_line.append(f"{'TOTAL':<26}{total:>12,.2f}")
    # adding byte total

    out_line.append(f"Rows: {len(new_lines)} | UTF-8 bytes in items: {bytes_total}")




    return "\n".join(out_line)


    pass
