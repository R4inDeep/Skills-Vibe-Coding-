#!/usr/bin/env node
// Install the skill pack into agent clients or a project folder.
// Usage: node scripts/install.mjs --target qoder [--dry-run] [--force] [--home <dir>]
// This script only copies files. It never touches git or the network.

import { existsSync, mkdirSync, cpSync, readdirSync, statSync } from "node:fs";
import { join, dirname, resolve, relative } from "node:path";
import { fileURLToPath } from "node:url";
import { homedir } from "node:os";

const ROOT = resolve(dirname(fileURLToPath(import.meta.url)), "..");
const SKILLS_DIR = join(ROOT, "skills");
const COMMANDS_DIR = join(ROOT, "commands");

const TARGETS = {
  qoder: { label: "Qoder", home: ".qoder", skills: "skills", commands: "commands" },
  claude: { label: "Claude Code", home: ".claude", skills: "skills", commands: "commands" },
  cursor: { label: "Cursor", home: ".cursor", skills: "skills", commands: "commands" },
  codex: { label: "Codex", home: ".codex", skills: "skills", commands: "prompts" },
  gemini: { label: "Gemini CLI", home: ".gemini", skills: "skills", commands: null },
  project: { label: "Project (./.qoder)", home: null, skills: ".qoder/skills", commands: ".qoder/commands" }
};

function help() {
  console.log(`Install the Vibe Coding Skills pack.

Usage: node scripts/install.mjs [options]

Options:
  --target <name>   Target: ${Object.keys(TARGETS).join(", ")} (repeatable or comma-separated)
  --all             Install into every target
  --dry-run         Print planned copies without writing anything
  --force           Overwrite existing installed skills and commands
  --home <dir>      Override the home directory (used by --home targets, for testing)
  --help            Show this help

Existing files are skipped unless --force is set. The script never runs git or network commands.

Command notes:
  qoder, claude, cursor, codex: markdown command files are copied as-is.
  gemini: skills are installed; commands are skipped because Gemini CLI expects TOML command files.
  project: installs into ./.qoder in the current working directory.`);
}

function parseArgs(argv) {
  const opts = { targets: [], all: false, dryRun: false, force: false, home: null, help: false };
  for (let i = 0; i < argv.length; i++) {
    const arg = argv[i];
    if (arg === "--help" || arg === "-h") opts.help = true;
    else if (arg === "--all") opts.all = true;
    else if (arg === "--dry-run") opts.dryRun = true;
    else if (arg === "--force") opts.force = true;
    else if (arg === "--target" || arg === "-t") {
      const value = argv[++i];
      if (!value) throw new Error(`Missing value for ${arg}`);
      opts.targets.push(...value.split(",").map((v) => v.trim()).filter(Boolean));
    } else if (arg.startsWith("--target=")) {
      opts.targets.push(...arg.slice("--target=".length).split(",").map((v) => v.trim()).filter(Boolean));
    } else if (arg === "--home") {
      const value = argv[++i];
      if (!value) throw new Error("Missing value for --home");
      opts.home = resolve(value);
    } else if (arg.startsWith("--home=")) {
      opts.home = resolve(arg.slice("--home=".length));
    } else {
      throw new Error(`Unknown option: ${arg}`);
    }
  }
  return opts;
}

function planTarget(name, base, force) {
  const spec = TARGETS[name];
  const destRoot = spec.home === null ? process.cwd() : join(base, spec.home);
  const plan = [];
  const skillNames = readdirSync(SKILLS_DIR, { withFileTypes: true }).filter((d) => d.isDirectory()).map((d) => d.name).sort();
  for (const skill of skillNames) {
    const src = join(SKILLS_DIR, skill);
    const dest = join(destRoot, spec.skills, skill);
    const exists = existsSync(dest);
    plan.push({ kind: "skill", name: skill, action: exists && !force ? "skip" : "copy", src, dest });
  }
  if (spec.commands) {
    const commandFiles = existsSync(COMMANDS_DIR)
      ? readdirSync(COMMANDS_DIR).filter((f) => f.endsWith(".md")).sort()
      : [];
    for (const file of commandFiles) {
      const src = join(COMMANDS_DIR, file);
      const dest = join(destRoot, spec.commands, file);
      const exists = existsSync(dest);
      plan.push({ kind: "command", name: file, action: exists && !force ? "skip" : "copy", src, dest });
    }
  }
  return { name, spec, destRoot, plan };
}

function main() {
  let opts;
  try {
    opts = parseArgs(process.argv.slice(2));
  } catch (error) {
    console.error(`Error: ${error.message}`);
    process.exitCode = 2;
    return;
  }
  if (opts.help) {
    help();
    return;
  }
  if (!existsSync(SKILLS_DIR)) {
    console.error(`Error: skills directory not found at ${SKILLS_DIR}`);
    process.exitCode = 1;
    return;
  }
  if (!opts.all && opts.targets.length === 0) {
    console.error("Error: choose at least one --target or use --all. Run with --help for options.");
    process.exitCode = 2;
    return;
  }
  const targetNames = opts.all ? Object.keys(TARGETS) : [...new Set(opts.targets)];
  for (const name of targetNames) {
    if (!TARGETS[name]) {
      console.error(`Error: unknown target "${name}". Valid targets: ${Object.keys(TARGETS).join(", ")}`);
      process.exitCode = 2;
      return;
    }
  }

  const base = opts.home || homedir();
  console.log(`Pack root: ${ROOT}`);
  console.log(`Mode: ${opts.dryRun ? "dry run (no files written)" : "install"} | Overwrite: ${opts.force ? "yes" : "no"}`);
  console.log("");

  let copied = 0;
  let skipped = 0;
  for (const name of targetNames) {
    const { spec, destRoot, plan } = planTarget(name, base, opts.force);
    const copies = plan.filter((p) => p.action === "copy");
    const skips = plan.filter((p) => p.action === "skip");
    console.log(`Target: ${name} (${spec.label}) -> ${destRoot}`);
    if (spec.commands === null) {
      console.log("  Commands: skipped (this target expects a different command format)");
    }
    for (const item of plan) {
      const rel = relative(destRoot, item.dest).replace(/\\/g, "/");
      if (item.action === "skip") {
        console.log(`  skip  ${item.kind}/${item.name} (exists at ${rel})`);
        continue;
      }
      console.log(`  copy  ${item.kind}/${item.name} -> ${rel}`);
      if (!opts.dryRun) {
        mkdirSync(dirname(item.dest), { recursive: true });
        cpSync(item.src, item.dest, { recursive: true, force: true });
      }
    }
    copied += copies.length;
    skipped += skips.length;
    console.log("");
  }
  console.log(`Summary: ${opts.dryRun ? "would copy" : "copied"} ${copied}, skipped ${skipped}`);
  if (opts.dryRun) console.log("Dry run complete. Re-run without --dry-run to write files.");
  else console.log("Done. Restart your agent client or reload skills if they are not listed.");
}

main();
