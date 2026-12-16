# finnish-validators

Small, dependency-free validators and helpers for Finnish data — this is the **JavaScript** package.

- **Y-tunnus** (business ID) check-digit validation
- **Viitenumero** (reference number) validation and generation
- **Finnish IBAN** (`FI…`) validation
- **Henkilötunnus** (hetu) validation
- **Public holidays** (computed, incl. Easter, Midsummer, All Saints) + `isBusinessDay`

## Usage
```
npm install github:wiks-sq/finnish-validators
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

Source: https://github.com/wiks-sq/finnish-validators

## Note
Validation checks format and check digits only; it does not confirm that a business, account or person exists.

MIT License

## Hosted API

The same checks are available as a free JSON API (no key for single lookups): https://api.marginnotes.me
Pro key (9 EUR, one-time) adds bulk validation and a 10x rate limit: https://saarinen7.gumroad.com/l/mghikt
