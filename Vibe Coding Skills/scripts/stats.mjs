#!/usr/bin/env node
// Validate the skill pack and print statistics tables.
// Usage: node scripts/stats.mjs [--summary] [--json] [--update-readme] [--help]

import { readdirSync, readFileSync, statSync, writeFileSync, existsSync } from "node:fs";
import { join, relative, dirname, extname, basename } from "node:path";
import { fileURLToPath } from "node:url";

const ROOT = join(dirname(fileURLToPath(import.meta.url)), "..");
const SKILLS = join(ROOT, "skills");
const COMMANDS = join(ROOT, "commands");
const README = join(ROOT, "README.md");
const START_MARK = "<!-- STATS:START -->";
const END_MARK = "<!-- STATS:END -->";

const TODO_MARK = "TO" + "DO:";
const GIT_COMMIT_RE = new RegExp("\\bgit\\s+(commit|push)\\b", "i");
const EMOJI_RE = new RegExp("\\p{Extended_Pictographic}", "u");
const NAME_RE = /^[a-z0-9-]+$/;

const CATEGORY = {
  vbcoding: "Orchestration",
  slopponytail: "Quality",
  vbui: "UI/UX",
  "vbui-glass": "UI/UX",
  "vbui-snow": "UI/UX",
  "vbui-motion": "UI/UX",
  "vbui-pixel-match": "UI/UX",
  "vb-frameworks": "Architecture",
  "vb-ai-models": "AI integration"
};

function categoryOf(name) {
  if (CATEGORY[name]) return CATEGORY[name];
  if (name.startsWith("lang-")) return "Language";
  return "Other";
}

function walk(dir, out = []) {
  for (const entry of readdirSync(dir, { withFileTypes: true })) {
    const full = join(dir, entry.name);
    if (entry.isDirectory()) walk(full, out);
    else out.push(full);
  }
  return out;
}

function parseFrontmatter(text) {
  const match = text.match(/^---\r?\n([\s\S]*?)\r?\n---\r?\n?/);
  if (!match) return { ok: false, fields: {}, error: "missing YAML frontmatter" };
  const fields = {};
  for (const line of match[1].split(/\r?\n/)) {
    const m = line.match(/^([A-Za-z0-9_-]+):\s*(.*)$/);
    if (m) fields[m[1]] = m[2];
  }
  return { ok: true, fields, body: text.slice(match[0].length), frontmatterLines: match[0].split(/\r?\n/).length };
}

function runValidation() {
  const errors = [];
  const skillDirs = existsSync(SKILLS)
    ? readdirSync(SKILLS, { withFileTypes: true }).filter((d) => d.isDirectory()).map((d) => d.name).sort()
    : [];

  for (const name of skillDirs) {
    const dir = join(SKILLS, name);
    const skillFile = join(dir, "SKILL.md");
    if (!existsSync(skillFile)) {
      errors.push(`${name}: missing SKILL.md`);
      continue;
    }
    const text = readFileSync(skillFile, "utf8");
    const fm = parseFrontmatter(text);
    if (!fm.ok) {
      errors.push(`${name}: ${fm.error}`);
      continue;
    }
    if (!fm.fields.name) errors.push(`${name}: missing name`);
    else if (fm.fields.name !== name) errors.push(`${name}: name "${fm.fields.name}" does not match folder`);
    else if (!NAME_RE.test(fm.fields.name)) errors.push(`${name}: name must match [a-z0-9-]+`);
    if (!fm.fields.description) errors.push(`${name}: missing description`);
    else if (fm.fields.description.length > 1024) errors.push(`${name}: description exceeds 1024 chars`);
    const bodyLines = text.split(/\r?\n/).length;
    if (bodyLines >= 500) errors.push(`${name}: SKILL.md has ${bodyLines} lines (limit 500)`);
    for (const entry of readdirSync(dir, { withFileTypes: true })) {
      if (entry.isFile() && /^readme(\.md)?$/i.test(entry.name)) {
        errors.push(`${name}: extraneous ${entry.name} in skill folder`);
      }
    }
  }

  const files = [
    ...walk(SKILLS),
    ...(existsSync(COMMANDS) ? walk(COMMANDS) : []),
    ...walk(join(ROOT, "scripts"))
  ];
  for (const file of files) {
    const rel = relative(ROOT, file).replace(/\\/g, "/");
    const text = readFileSync(file, "utf8");
    if (text.includes(TODO_MARK)) errors.push(`${rel}: unresolved placeholder marker`);
    if (EMOJI_RE.test(text)) errors.push(`${rel}: pictographic emoji found`);
    const ext = extname(file).toLowerCase();
    if ([".js", ".mjs", ".cjs", ".py", ".sh", ".bash"].includes(ext)) {
      if (GIT_COMMIT_RE.test(text)) errors.push(`${rel}: script runs automatic version control commands`);
    }
  }

  const commandFiles = existsSync(COMMANDS) ? readdirSync(COMMANDS).filter((f) => extname(f) === ".md").sort() : [];
  for (const file of commandFiles) {
    const text = readFileSync(join(COMMANDS, file), "utf8");
    const fm = parseFrontmatter(text);
    if (!fm.ok) errors.push(`commands/${file}: ${fm.error}`);
    else {
      if (!fm.fields.description) errors.push(`commands/${file}: missing description`);
      if (fm.fields.description && fm.fields.description.length > 1024) errors.push(`commands/${file}: description exceeds 1024 chars`);
    }
  }

  return { errors, skillDirs, commandFiles, files };
}

function collect() {
  const skillDirs = readdirSync(SKILLS, { withFileTypes: true }).filter((d) => d.isDirectory()).map((d) => d.name).sort();
  const skills = [];
  for (const name of skillDirs) {
    const dir = join(SKILLS, name);
    const skillFile = join(dir, "SKILL.md");
    const text = existsSync(skillFile) ? readFileSync(skillFile, "utf8") : "";
    const lines = text ? text.split(/\r?\n/).length : 0;
    const resources = [];
    for (const sub of ["scripts", "references", "assets"]) {
      const subPath = join(dir, sub);
      if (existsSync(subPath) && statSync(subPath).isDirectory()) {
        const files = walk(subPath).map((f) => relative(ROOT, f).replace(/\\/g, "/"));
        resources.push({ type: sub, count: files.length, files });
      }
    }
    skills.push({ name, category: categoryOf(name), path: `skills/${name}/SKILL.md`, lines, resources });
  }
  const commands = existsSync(COMMANDS)
    ? readdirSync(COMMANDS).filter((f) => extname(f) === ".md").sort().map((f) => {
        const text = readFileSync(join(COMMANDS, f), "utf8");
        return { name: basename(f, ".md"), path: `commands/${f}`, lines: text.split(/\r?\n/).length };
      })
    : [];
  const allFiles = [...walk(SKILLS), ...(existsSync(COMMANDS) ? walk(COMMANDS) : []), ...walk(join(ROOT, "scripts"))];
  const totalLines = allFiles.reduce((sum, f) => {
    if (/\.(png|jpg|jpeg|gif|webp|ico)$/i.test(f)) return sum;
    return sum + readFileSync(f, "utf8").split(/\r?\n/).length;
  }, 0);
  const byCategory = {};
  for (const s of skills) byCategory[s.category] = (byCategory[s.category] || 0) + 1;
  return { skills, commands, allFiles, totalLines, byCategory, skillDirs, commandFiles: commands.map((c) => `${c.name}.md`) };
}

function escapeCell(text) {
  return String(text).replace(/\|/g, "\\|");
}

function buildMarkdown(data, validation) {
  const lines = [];
  const languages = data.skills.filter((s) => s.name.startsWith("lang-"));
  lines.push(`<!-- Generated by scripts/stats.mjs; edit prose outside the STATS markers. -->`);
  lines.push("");
  lines.push("## Statistics");
  lines.push("");
  lines.push("| Metric | Value |");
  lines.push("|---|---:|");
  lines.push(`| Skills | ${data.skills.length} |`);
  lines.push(`| Commands | ${data.commands.length} |`);
  lines.push(`| Language skills | ${languages.length} |`);
  lines.push(`| Framework/integration/UI skills | ${data.skills.length - languages.length} |`);
  lines.push(`| Total pack files (skills + commands + scripts) | ${data.allFiles.length} |`);
  lines.push(`| Total lines (text files) | ${data.totalLines} |`);
  lines.push(`| Validation errors | ${validation.errors.length} |`);
  lines.push("");
  lines.push("### Skills by category");
  lines.push("");
  lines.push("| Category | Skills |");
  lines.push("|---|---:|");
  for (const [cat, count] of Object.entries(data.byCategory)) {
    lines.push(`| ${cat} | ${count} |`);
  }
  lines.push("");
  lines.push("### Skill inventory");
  lines.push("");
  lines.push("| Skill | Category | SKILL.md lines | Bundled resources |");
  lines.push("|---|---|---:|---|");
  for (const s of data.skills) {
    const res = s.resources.length
      ? s.resources.map((r) => `${r.type} (${r.count})`).join(", ")
      : "SKILL.md only";
    lines.push(`| [${s.name}](${s.path}) | ${escapeCell(s.category)} | ${s.lines} | ${escapeCell(res)} |`);
  }
  lines.push("");
  lines.push("### Commands");
  lines.push("");
  lines.push("| Command | File | Lines | Purpose |");
  lines.push("|---|---|---:|---|");
  const purposes = {
    VBCoding: "Start the full skills pack for any coding task",
    VBUI: "UI maximum: glass, snow, motion, 1:1 matching",
    slopponytail: "Combined minimal-complete-change and no-slop quality pass"
  };
  for (const c of data.commands) {
    lines.push(`| /${c.name} | [${c.path}](${c.path}) | ${c.lines} | ${purposes[c.name] || ""} |`);
  }
  lines.push("");
  lines.push("### Language coverage");
  lines.push("");
  lines.push("| Skill | File types | Primary tooling |");
  lines.push("|---|---|---|");
  const langInfo = {
    "lang-bash": [".sh, .bash", "bash, shellcheck"],
    "lang-c": [".c, .h", "gcc/clang, make/CMake"],
    "lang-cpp": [".cpp, .hpp", "g++, clang++, CMake"],
    "lang-csharp": [".cs, .csproj", "dotnet CLI"],
    "lang-dart": [".dart, pubspec.yaml", "flutter, dart"],
    "lang-elixir": [".ex, .exs", "mix, hex"],
    "lang-go": [".go, go.mod", "go toolchain"],
    "lang-html-css": [".html, .css", "browser DevTools"],
    "lang-java": [".java, pom.xml, build.gradle", "./mvnw, ./gradlew"],
    "lang-javascript": [".js, .mjs, .cjs", "Node.js, npm/pnpm"],
    "lang-kotlin": [".kt, .kts", "./gradlew"],
    "lang-php": [".php, composer.json", "composer, PHPUnit/Pest"],
    "lang-python": [".py, pyproject.toml", "uv/pip, ruff, pytest"],
    "lang-r": [".R, .qmd", "Rscript, renv, testthat"],
    "lang-ruby": [".rb, Gemfile", "bundler, RSpec/Minitest"],
    "lang-rust": [".rs, Cargo.toml", "cargo, clippy"],
    "lang-sql": [".sql", "psql/mysql/sqlite3, migrations"],
    "lang-swift": [".swift, Package.swift", "swift, xcodebuild"],
    "lang-typescript": [".ts, .tsx, tsconfig.json", "tsc, bundler"]
  };
  for (const s of languages) {
    const info = langInfo[s.name] || ["", ""];
    lines.push(`| [${s.name}](${s.path}) | ${escapeCell(info[0])} | ${escapeCell(info[1])} |`);
  }
  lines.push("");
  lines.push("### Validation");
  lines.push("");
  if (validation.errors.length === 0) {
    lines.push("| Check | Result |");
    lines.push("|---|---|");
    lines.push(`| Frontmatter name matches folder, hyphen-case | Pass (${data.skillDirs.length} skills) |`);
    lines.push(`| Description present and under 1024 chars | Pass (${data.skillDirs.length} skills, ${data.commandFiles.length} commands) |`);
    lines.push(`| SKILL.md under 500 lines | Pass (max ${Math.max(...data.skills.map((s) => s.lines))} lines) |`);
    lines.push("| No unresolved placeholder markers | Pass |");
    lines.push("| No classic emoji in pack files | Pass |");
    lines.push("| No automatic git " + "commit or push in scripts | Pass |");
    lines.push("| No extraneous README inside skill folders | Pass |");
  } else {
    lines.push("Validation errors found:");
    lines.push("");
    for (const err of validation.errors) lines.push(`- ${err}`);
  }
  lines.push("");
  return lines.join("\n");
}

function printTables(data, validation, summaryOnly) {
  if (summaryOnly) {
    console.log(`skills=${data.skills.length} commands=${data.commands.length} files=${data.allFiles.length} lines=${data.totalLines} errors=${validation.errors.length}`);
    return;
  }
  console.log(`Skills: ${data.skills.length} | Commands: ${data.commands.length} | Files: ${data.allFiles.length} | Lines: ${data.totalLines}`);
  console.log("");
  console.log("| Skill | Category | Lines | Resources |");
  console.log("|---|---|---:|---|");
  for (const s of data.skills) {
    const res = s.resources.length ? s.resources.map((r) => `${r.type}:${r.count}`).join(", ") : "-";
    console.log(`| ${s.name} | ${s.category} | ${s.lines} | ${res} |`);
  }
  console.log("");
  if (validation.errors.length === 0) {
    console.log("Validation: PASS");
  } else {
    console.log(`Validation: FAIL (${validation.errors.length})`);
    for (const err of validation.errors) console.log(`- ${err}`);
  }
}

function main() {
  const args = process.argv.slice(2);
  if (args.includes("--help") || args.includes("-h")) {
    console.log(`Validate and summarize the Vibe Coding Skills pack.

Usage: node scripts/stats.mjs [options]

Options:
  --summary        One-line summary
  --json           JSON output (stats and validation)
  --update-readme  Rewrite the block between ${START_MARK} and ${END_MARK} in README.md
  --help           Show this help

Exit code is 1 when validation errors exist.`);
    return;
  }

  const validation = runValidation();
  const data = collect();

  if (args.includes("--json")) {
    console.log(JSON.stringify({ stats: {
      skills: data.skills,
      commands: data.commands,
      totalFiles: data.allFiles.length,
      totalLines: data.totalLines,
      byCategory: data.byCategory
    }, validation: { errors: validation.errors, ok: validation.errors.length === 0 } }, null, 2));
  } else if (args.includes("--update-readme")) {
    if (!existsSync(README)) {
      console.error("README.md not found at pack root");
      process.exitCode = 1;
      return;
    }
    const current = readFileSync(README, "utf8");
    const start = current.indexOf(START_MARK);
    const end = current.indexOf(END_MARK);
    if (start === -1 || end === -1 || end < start) {
      console.error(`README.md must contain ${START_MARK} and ${END_MARK}`);
      process.exitCode = 1;
      return;
    }
    const block = `${START_MARK}\n${buildMarkdown(data, validation)}\n${END_MARK}`;
    const next = current.slice(0, start) + block + current.slice(end + END_MARK.length);
    writeFileSync(README, next, "utf8");
    printTables(data, validation, args.includes("--summary"));
  } else {
    printTables(data, validation, args.includes("--summary"));
  }

  if (validation.errors.length > 0) process.exitCode = 1;
}

main();
