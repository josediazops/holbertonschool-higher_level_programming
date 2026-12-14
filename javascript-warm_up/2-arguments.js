#!/usr/bin/node
const count = process.argv.length - 2;
const label = count === 1 || count === 0 ? 'argument' : 'arguments';

console.log(`${count} ${label}`);
