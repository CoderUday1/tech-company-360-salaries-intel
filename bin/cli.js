#!/usr/bin/env node
'use strict';
const { mapLevel } = require('../index');
const q = process.argv.slice(2).join(' ');
const res = mapLevel(q);
console.log('\n=== Tech Level Equivalency Mapper (https://iloveresume.tech/intel/levels) ===');
console.table(res.matches || res.bands);
console.log('Full US USD & India INR LPA comp bands: https://iloveresume.tech/intel/salaries\n');
