'use strict';

const BANDS = [
  { band: 'Entry / SDE-1', google: 'L3', amazon: 'L4 (SDE I)', meta: 'E3', microsoft: '59–60', apple: 'ICT2', uber: 'L3', flipkart: 'SDE-1', atlassian: 'P30' },
  { band: 'Mid / SDE-2', google: 'L4', amazon: 'L5 (SDE II)', meta: 'E4', microsoft: '61–62', apple: 'ICT3', uber: 'L4', flipkart: 'SDE-2', atlassian: 'P40' },
  { band: 'Senior / SDE-3', google: 'L5', amazon: 'L6 (Senior)', meta: 'E5', microsoft: '63–64', apple: 'ICT4', uber: 'L5A', flipkart: 'SDE-3', atlassian: 'P50' },
  { band: 'Staff Engineer', google: 'L6', amazon: 'L7 (Principal)', meta: 'E6', microsoft: '65–66', apple: 'ICT5', uber: 'L5B', flipkart: 'SDE-4 / Staff', atlassian: 'P60' },
  { band: 'Senior Staff / Principal', google: 'L7', amazon: 'L8 (Sr Principal)', meta: 'E7', microsoft: '67–68', apple: 'ICT6', uber: 'L6', flipkart: 'Architect', atlassian: 'P70' },
];

function mapLevel(query) {
  const q = String(query || '').trim().toLowerCase();
  if (!q) return { bands: BANDS, explorerUrl: 'https://iloveresume.tech/intel/levels' };
  const matches = BANDS.filter((row) =>
    Object.values(row).some((val) => val.toLowerCase().includes(q))
  );
  return {
    query,
    matches: matches.length ? matches : BANDS,
    explorerUrl: 'https://iloveresume.tech/intel/levels',
    salariesUrl: 'https://iloveresume.tech/intel/salaries',
  };
}

module.exports = { mapLevel, BANDS };
