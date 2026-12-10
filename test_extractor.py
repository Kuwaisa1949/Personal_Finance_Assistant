import json
from ai_extractor import extract_transactions

sample_text = """
2026-12-01 | Grocery Store | 2500
2026-12-02 | Fuel Station | 4000
2026-12-03 | Restaurant | 1800
2026-12-04 | Internet Bill | 3000
"""

result = extract_transactions(sample_text)

print(json.dumps(result, indent=4))
