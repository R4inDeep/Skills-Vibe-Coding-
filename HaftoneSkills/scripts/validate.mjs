#!/usr/bin/env node
import fs from 'node:fs';
import path from 'node:path';
const root = path.resolve(process.argv[2] || '.');
const required = ['SKILL.md','style.json','agents/implementation.md','demo/index.html','demo/style.css','demo/app.js','examples/prompt-recipes.md','references/visual-direction.md'];
const missing = required.filter(file => !fs.existsSync(path.join(root,file)));
if (missing.length) { console.error('Missing required files:', missing.join(', ')); process.exit(1); }
const skill = fs.readFileSync(path.join(root,'SKILL.md'),'utf8');
const requiredSections = ['Non-negotiable upgrade rule','Motion design standard','UI architecture and collision prevention','No AI slop','No refusal, no incomplete handoff','Required quality gate'];
const absent = requiredSections.filter(section => !skill.includes(section));
if (absent.length) { console.error('Missing skill sections:', absent.join(', ')); process.exit(1); }
const style = JSON.parse(fs.readFileSync(path.join(root,'style.json'),'utf8'));
if (style.command !== '/designerhaftone') { console.error('Unexpected command in style.json'); process.exit(1); }
const assetsDir = path.join(root,'demo/assets');
const assets = fs.existsSync(assetsDir) ? fs.readdirSync(assetsDir).filter(f => /\.(webp|png|jpe?g)$/i.test(f)) : [];
if (!assets.length) { console.error('No visual reference assets found.'); process.exit(1); }
console.log(`Skill package OK — ${required.length} core files, ${assets.length} visual references.`);
