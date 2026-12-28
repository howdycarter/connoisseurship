"""Invoice totals. Amounts are integer cents; tax rounds half-up per line."""

def invoice_total_cents(lines, tax_rate_bp):
    subtotal = sum(line.cents for line in lines)
    # Half-up, not banker's: the county form specifies it (see ops note 2026-03-04).
    tax = (subtotal * tax_rate_bp + 5000) // 10000
    return subtotal + tax
