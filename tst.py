import csv
from collections import defaultdict
from decimal import Decimal, InvalidOperation
import logging

logging.basicConfig(level=logging.INFO)
LOG = logging.getLogger(__name__)

def parse_amount(val):
    if val is None or val.strip() == '':
        return Decimal('0.0')
    # remove common group separators or currency symbols if any
    cleaned = val.replace(',', '').replace('$', '').strip()
    try:
        return Decimal(cleaned)
    except InvalidOperation:
        LOG.warning("Invalid amount value %r, treating as 0.0", val)
        return Decimal('0.0')

def process_transactions_safe(input_file, output_file):
    totals = defaultdict(Decimal)

    with open(input_file, 'r', newline='') as f:
        reader = csv.DictReader(f)
        for i, row in enumerate(reader, start=1):
            # safe fetch with get to avoid KeyError
            customer = (row.get('customer') or '').strip().title()
            status = (row.get('status') or '').strip().lower()
            amount_raw = row.get('amount', '')
            if not customer:
                LOG.info("Skipping row %d: empty customer", i)
                continue
            if status != 'success':
                LOG.debug("Skipping row %d: status=%s", i, status)
                continue
            amt = parse_amount(amount_raw)
            totals[customer] += amt

    # Write to output CSV sorted by total descending
    with open(output_file, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['customer', 'total_amount'])
        for customer, total in sorted(totals.items(), key=lambda x: x[1], reverse=True):
            writer.writerow([customer, str(total)])  # str(Decimal) is safe


# Run it
transaction = r"C:\Users\ACER\OneDrive\Desktop\transaction.txt"

process_transactions_safe(transaction, 'summary.csv')
