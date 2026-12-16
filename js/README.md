# finnish-validators

Small, dependency-free validators and helpers for Finnish data — available for **JavaScript** (npm) and **Python** (PyPI).

- **Y-tunnus** (business ID) check-digit validation
- **Viitenumero** (reference number) validation and generation
- **Finnish IBAN** (`FI…`) validation
- **Henkilötunnus** (hetu) validation
- **Public holidays** (computed, incl. Easter, Midsummer, All Saints) + `isBusinessDay`

## JavaScript
```
npm install finnish-validators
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
pip install finnish-validators
```
```python
from finnish_validators import validate_y_tunnus, generate_viitenumero, holidays, is_business_day
validate_y_tunnus("0112038-9")   # True
generate_viitenumero("123456")   # '1234561'
is_business_day("2026-12-06")    # False
```

## More Finnish tools
Free online calculators (ALV/VAT, viitenumero, salary, loan and more): https://laskurit.marginnotes.me
Hosted API for these validators: coming soon on RapidAPI.

## Note
Validation checks format and check digits only; it does not confirm that a business, account or person exists.

MIT License
