#!/usr/bin/env node
/* Offline JSON adapter for the bundled mechanical checker. MIT-0. */
"use strict";
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");

try {
  if (process.argv.length > 3) throw new Error("Usage: node application_check.cjs [input.json]; otherwise read JSON from stdin");
  const input = JSON.parse(fs.readFileSync(process.argv[2] || 0, "utf8"));
  if (!input || Array.isArray(input) || typeof input !== "object") throw new Error("Input must be an object");
  if (input.kind !== "P" && input.kind !== "N") throw new Error("kind must be P or N");
  for (const key of ["title", "abstract", "claims", "description"]) {
    if (typeof input[key] !== "string") throw new Error(key + " must be a string");
  }
  const context = {};
  vm.runInNewContext(fs.readFileSync(path.join(__dirname, "self_check.js"), "utf8"), context);
  const result = context.PatentSelfCheck.check(input);
  result.scope = "Heuristic text review findings; not a drawing inspection or legal sufficiency determination";
  process.stdout.write(JSON.stringify(result, null, 2) + "\n");
} catch (error) {
  process.stderr.write(JSON.stringify({ error: error.message }) + "\n");
  process.exitCode = 2;
}
