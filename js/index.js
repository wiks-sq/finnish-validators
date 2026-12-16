'use strict';

/** Validate a Finnish business ID (Y-tunnus), e.g. "0112038-9". */
function validateYTunnus(input) {
  const m = /^(\d{7})-(\d)$/.exec(String(input).trim());
  if (!m) return false;
  const w = [7, 9, 10, 5, 8, 4, 2];
  const sum = w.reduce((a, x, i) => a + x * Number(m[1][i]), 0);
  const r = sum % 11;
  if (r === 1) return false;
  const check = r === 0 ? 0 : 11 - r;
  return check === Number(m[2]);
}

function viiteCheck(base) {
  const w = [7, 3, 1];
  let sum = 0;
  for (let i = 0; i < base.length; i++) sum += Number(base[base.length - 1 - i]) * w[i % 3];
  return (10 - (sum % 10)) % 10;
}

/** Validate a Finnish national reference number (viitenumero). Spaces allowed. */
function validateViitenumero(input) {
  const s = String(input).replace(/\s+/g, '');
  if (!/^\d{4,20}$/.test(s)) return false;
  return viiteCheck(s.slice(0, -1)) === Number(s.slice(-1));
}

/** Append the check digit to a base number (3-19 digits). */
function generateViitenumero(base) {
  const s = String(base).replace(/\s+/g, '');
  if (!/^\d{3,19}$/.test(s)) throw new Error('base must be 3-19 digits');
  return s + viiteCheck(s);
}

function mod97(str) {
  let r = 0;
  for (const ch of str) r = (r * 10 + Number(ch)) % 97;
  return r;
}

/** Validate a Finnish IBAN (FI + 16 digits, mod-97 check). Spaces allowed. */
function validateIbanFI(input) {
  const s = String(input).replace(/\s+/g, '').toUpperCase();
  if (!/^FI\d{16}$/.test(s)) return false;
  const re = s.slice(4) + s.slice(0, 4);
  const digits = re.replace(/[A-Z]/g, (c) => String(c.charCodeAt(0) - 55));
  return mod97(digits) === 1;
}

/** Validate a Finnish personal identity code (henkilötunnus). */
function validateHetu(input) {
  const m = /^(\d{2})(\d{2})(\d{2})([+\-ABCDEFUVWXY])(\d{3})([0-9A-Y])$/i.exec(String(input).trim());
  if (!m) return false;
  const [, dd, mm, yy, sep, ind, chk] = m;
  const century = { '+': 1800, '-': 1900, A: 2000 }[sep.toUpperCase()] ??
    ({ U: 1900, V: 1900, W: 1900, X: 1900, Y: 1900, B: 2000, C: 2000, D: 2000, E: 2000, F: 2000 }[sep.toUpperCase()]);
  const year = century + Number(yy);
  const d = new Date(Date.UTC(year, Number(mm) - 1, Number(dd)));
  if (d.getUTCFullYear() !== year || d.getUTCMonth() !== Number(mm) - 1 || d.getUTCDate() !== Number(dd)) return false;
  const chars = '0123456789ABCDEFHJKLMNPRSTUVWXY';
  return chars[Number(dd + mm + yy + ind) % 31] === chk.toUpperCase();
}

function easter(year) {
  const a = year % 19, b = Math.floor(year / 100), c = year % 100;
  const d = Math.floor(b / 4), e = b % 4, f = Math.floor((b + 8) / 25);
  const g = Math.floor((b - f + 1) / 3);
  const h = (19 * a + b - d - g + 15) % 30;
  const i = Math.floor(c / 4), k = c % 4;
  const l = (32 + 2 * e + 2 * i - h - k) % 7;
  const m = Math.floor((a + 11 * h + 22 * l) / 451);
  const month = Math.floor((h + l - 7 * m + 114) / 31);
  const day = ((h + l - 7 * m + 114) % 31) + 1;
  return new Date(Date.UTC(year, month - 1, day));
}

const iso = (d) => d.toISOString().slice(0, 10);
const addDays = (d, n) => new Date(d.getTime() + n * 86400000);

/** Finnish public holidays for a year: [{date:'YYYY-MM-DD', name, nameFi}] sorted by date. */
function holidays(year) {
  const e = easter(year);
  // Juhannusaatto: Friday between 19-25 June; Juhannuspäivä: Saturday 20-26 June
  const jun20 = new Date(Date.UTC(year, 5, 20));
  const juhannus = addDays(jun20, (6 - jun20.getUTCDay() + 7) % 7);
  // Pyhäinpäivä: Saturday between 31 Oct and 6 Nov
  const oct31 = new Date(Date.UTC(year, 9, 31));
  const pyha = addDays(oct31, (6 - oct31.getUTCDay() + 7) % 7);
  const list = [
    [new Date(Date.UTC(year, 0, 1)), 'New Year\'s Day', 'Uudenvuodenpäivä'],
    [new Date(Date.UTC(year, 0, 6)), 'Epiphany', 'Loppiainen'],
    [addDays(e, -2), 'Good Friday', 'Pitkäperjantai'],
    [e, 'Easter Sunday', 'Pääsiäispäivä'],
    [addDays(e, 1), 'Easter Monday', 'Toinen pääsiäispäivä'],
    [new Date(Date.UTC(year, 4, 1)), 'May Day', 'Vappu'],
    [addDays(e, 39), 'Ascension Day', 'Helatorstai'],
    [addDays(e, 49), 'Pentecost', 'Helluntaipäivä'],
    [addDays(juhannus, -1), 'Midsummer Eve', 'Juhannusaatto'],
    [juhannus, 'Midsummer Day', 'Juhannuspäivä'],
    [pyha, 'All Saints\' Day', 'Pyhäinpäivä'],
    [new Date(Date.UTC(year, 11, 6)), 'Independence Day', 'Itsenäisyyspäivä'],
    [new Date(Date.UTC(year, 11, 24)), 'Christmas Eve', 'Jouluaatto'],
    [new Date(Date.UTC(year, 11, 25)), 'Christmas Day', 'Joulupäivä'],
    [new Date(Date.UTC(year, 11, 26)), 'St. Stephen\'s Day', 'Tapaninpäivä'],
  ];
  return list.map(([d, name, nameFi]) => ({ date: iso(d), name, nameFi })).sort((a, b) => a.date.localeCompare(b.date));
}

/** True if the date (Date or 'YYYY-MM-DD') is a Finnish public holiday. */
function isHoliday(date) {
  const s = typeof date === 'string' ? date : iso(date);
  return holidays(Number(s.slice(0, 4))).some((h) => h.date === s);
}

/** True if Mon-Fri and not a public holiday (Midsummer Eve & Christmas Eve count as holidays). */
function isBusinessDay(date) {
  const s = typeof date === 'string' ? date : iso(date);
  const dow = new Date(s + 'T00:00:00Z').getUTCDay();
  return dow !== 0 && dow !== 6 && !isHoliday(s);
}

module.exports = {
  validateYTunnus, validateViitenumero, generateViitenumero, validateIbanFI,
  validateHetu, holidays, isHoliday, isBusinessDay,
};
