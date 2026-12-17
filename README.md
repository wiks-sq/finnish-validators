# finnish-validators

Small, dependency-free validators and helpers for Finnish data — available for **JavaScript** and **Python**.

- **Y-tunnus** (business ID) check-digit validation
- **Viitenumero** (reference number) validation and generation
- **Finnish IBAN** (`FI…`) validation
- **Henkilötunnus** (hetu) validation
- **Public holidays** (computed, incl. Easter, Midsummer, All Saints) + `isBusinessDay`

## JavaScript
```
npm install github:wiks-sq/finnish-validators
# or just copy js/index.js (single file, no dependencies)
```
```js
const f = require('finnish-validators');
f.validateYTunnus('0112038-9');            // true
f.validateViitenumero('1234561');          // true
f.generateViitenumero('123456');           // '1234561'
f.validateIbanFI('FI21 1234 5600 0007 85');// true
f.holidays(2026);                          // [{date:'2026-01-01', name:"New Year's Day", nameFi:'Uudenvuodenpäivä'}, …]
f.isBusinessDay('2026-12-06');             // false (Independence Day)
```

## Python
```
pip install "git+https://github.com/wiks-sq/finnish-validators.git#subdirectory=py"
```
```python
from finnish_validators import validate_y_tunnus, generate_viitenumero, holidays, is_business_day
validate_y_tunnus("0112038-9")   # True
generate_viitenumero("123456")   # '1234561'
is_business_day("2026-12-06")    # False
```

## More Finnish tools
Free online calculators (ALV/VAT, viitenumero, salary, loan and more): https://laskurit.marginnotes.me
More free Finnish developer tools (security headers, SSL and email-auth checkers): https://gigs.marginnotes.me

## Note
Validation checks format and check digits only; it does not confirm that a business, account or person exists.

MIT License

## Hosted API

The same checks are available as a free JSON API (no key for single lookups): https://api.marginnotes.me
Pro key (9 EUR, one-time) adds bulk validation and a 10x rate limit: https://saarinen7.gumroad.com/l/mghikt

---

Free and open source. If it saves you time, you can [buy me a coffee](https://buymeacoffee.com/wikssq) ☕
