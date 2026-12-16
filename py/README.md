# finnish-validators

Small, dependency-free validators and helpers for Finnish data — this is the **Python** package.

- **Y-tunnus** (business ID) check-digit validation
- **Viitenumero** (reference number) validation and generation
- **Finnish IBAN** (`FI…`) validation
- **Henkilötunnus** (hetu) validation
- **Public holidays** (computed, incl. Easter, Midsummer, All Saints) + `isBusinessDay`

## Usage
```
pip install "git+https://github.com/wiks-sq/finnish-validators.git#subdirectory=py"
```
```python
from finnish_validators import validate_y_tunnus, generate_viitenumero, holidays, is_business_day
validate_y_tunnus("0112038-9")   # True
generate_viitenumero("123456")   # '1234561'
is_business_day("2026-12-06")    # False
```

Source: https://github.com/wiks-sq/finnish-validators

## Note
Validation checks format and check digits only; it does not confirm that a business, account or person exists.

MIT License

## Hosted API

The same checks are available as a free JSON API (no key for single lookups): https://api.marginnotes.me
Pro key (9 EUR, one-time) adds bulk validation and a 10x rate limit: https://saarinen7.gumroad.com/l/mghikt
