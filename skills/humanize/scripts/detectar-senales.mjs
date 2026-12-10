#!/usr/bin/env node
// Humanize · detector determinista de señales de texto "hecho por IA" (español e inglés).
// Uso: node detectar-senales.mjs <archivo|carpeta>… [--json]
// Son pistas, no un veredicto: una señal sola no delata. Se revisan una a una con references/senales-de-ia.md.
// Sale con código 1 si hay hallazgos ❌ (asistente que se delata o persona inventada).

import { readFileSync, readdirSync, statSync } from 'node:fs';
import { extname, join, relative } from 'node:path';

const EXTS = new Set(['.md', '.mdx', '.txt', '.html', '.htm', '.vue', '.svelte', '.jsx', '.tsx', '.js', '.ts', '.json', '.yaml', '.yml', '.po', '.strings']);

const INFLATED = [
  'revoluciona\\w*', 'potencia(?:r|)\\s+tu', 'desbloquea\\w*', 'sin fisuras', 'fluid[ao]s?\\s+e?\\s*intuitiv[ao]s?', 'de vanguardia', 'vertiginoso',
  'sumérgete', 'descubre el poder', 'solución integral', 'llev(?:a|ar) .{0,20}al siguiente nivel', 'eleva(?:r)? tu', 'experiencia (?:única|inigualable|sin igual)',
  'en el mundo actual', 'hoy más que nunca', 'cambia(?:r)? las reglas del juego',
  'revolutioni[sz]e\\w*', 'unlock (?:your|the) (?:full )?potential', 'seamless(?:ly)?', 'cutting-edge', 'game[- ]chang\\w+', 'supercharge\\w*',
  "in today'?s fast-paced", 'dive (?:deep )?into', 'elevate your', 'empower(?:s|ing)? (?:you|your)', 'harness the power', 'next level',
];
const TEMPLATE = [
  ['no es solo .{1,60}?,? (?:es|sino)', 'contraste "no es solo X, es Y"'],
  ['no solo .{1,60}? sino (?:también)?', 'contraste "no solo… sino"'],
  ["(?:it'?s|is) not just .{1,60}?,? (?:it'?s|but)", 'contraste "not just X, it\'s Y"'],
  ['^\\s*(?:en resumen|en conclusión|in summary|in conclusion)[,:]', 'cierre que resume'],
  ['¿alguna vez te has preguntado', 'pregunta retórica de apertura'],
  ['have you ever wondered', 'pregunta retórica de apertura'],
  ['espero que (?:esto|esta información) te (?:sea de )?ayud', 'cierre de asistente'],
  ['no dudes en', 'fórmula de cierre'],
  ["i hope this helps|feel free to", 'fórmula de cierre'],
];
const ASSISTANT = [
  ['como (?:un )?(?:asistente|modelo) de (?:ia|inteligencia artificial|lenguaje)', 'el texto se presenta como IA en medio del contenido'],
  ['as an ai(?: language model)?', 'el texto se presenta como IA en medio del contenido'],
  ['¡(?:excelente|buena|gran) pregunta!', 'entusiasmo de chatbot'],
  ['great question!', 'entusiasmo de chatbot'],
  ['¡(?:claro|por supuesto)(?: que sí)?!', 'entusiasmo de chatbot'],
];
const PERSONA = /\b(?:[Ss]oy|[Mm]e llamo) [A-ZÁÉÍÓÚÑ][a-záéíóúñ]+,? (?:tu|su) (?:asistente|ayudante)|\b(?:I'?m|I am|My name is) [A-Z][a-z]+,? your (?:virtual |personal |AI )?assistant/;
const CALCOS = [['hace(?:r)? sentido', 'calco: "tener sentido"'], ['en orden de ', 'calco: "para"'], ['aplicar para', 'calco: "solicitar"'], ['\\bloguea\\w*', 'anglicismo: "iniciar sesión"']];
const TU = /\b(?:tienes|puedes|quieres|necesitas|eres|estás|haz|revisa)\b/i;
const USTED = /\busted(?:es)?\b|\b(?:tiene|puede|quiere|necesita) usted\b|\binténtelo\b|\bverifique\b/i;

const args = process.argv.slice(2);
const asJson = args.includes('--json');
const inputs = args.filter((a) => !a.startsWith('--'));
if (!inputs.length) { console.error('Uso: detectar-senales.mjs <archivo|carpeta>… [--json]'); process.exit(2); }

function collect(p, out) {
  const st = statSync(p);
  if (st.isDirectory()) { for (const n of readdirSync(p)) if (n !== 'node_modules' && !n.startsWith('.')) collect(join(p, n), out); }
  else if (EXTS.has(extname(p).toLowerCase())) out.push(p);
  return out;
}
const files = inputs.flatMap((p) => collect(p, []));
const findings = [];
const add = (id, level, file, line, msg, text) => findings.push({ id, level, file, line, msg, text: text && text.trim().slice(0, 90) });

for (const file of files) {
  const rel = relative(process.cwd(), file) || file;
  const lines = readFileSync(file, 'utf8').split('\n');
  let words = 0; let dashes = 0; let excl = 0; let deco = 0; let tu = false; let usted = false;
  lines.forEach((line, i) => {
    const n = i + 1;
    words += (line.match(/[A-Za-zÁÉÍÓÚáéíóúñÑ]{2,}/g) || []).length;
    dashes += (line.match(/—/g) || []).length;
    excl += (line.match(/!/g) || []).length;
    deco += (line.match(/[✨🚀💡🔥🎉🙌💪⚡️🌟]/gu) || []).length;
    if (TU.test(line)) tu = true;
    if (USTED.test(line)) usted = true;
    for (const w of INFLATED) { const m = line.match(new RegExp(`\\b${w}`, 'iu')); if (m) add('HUM-VOC', 'warn', rel, n, `vocabulario inflado: "${m[0]}"`, line); }
    for (const [re, why] of TEMPLATE) if (new RegExp(re, 'iu').test(line)) add('HUM-EST', 'warn', rel, n, why, line);
    for (const [re, why] of ASSISTANT) if (new RegExp(re, 'iu').test(line)) add('HUM-ASIS', /como|as an ai/i.test(re) ? 'error' : 'warn', rel, n, why, line);
    if (PERSONA.test(line)) add('HUM-PERSONA', 'error', rel, n, 'asistente con nombre de persona: preséntalo como asistente automático (references/transparencia.md)', line);
    for (const [re, why] of CALCOS) if (new RegExp(re, 'iu').test(line)) add('HUM-ES', 'warn', rel, n, why, line);
    // Mayúsculas de título en encabezados (español): # Título / <h1-3>
    const h = line.match(/^\s{0,3}#{1,4}\s+(.+)$/) || line.match(/<h[1-3][^>]*>([^<]+)</i);
    if (h) {
      const ws = h[1].split(/\s+/).filter((x) => /^[A-Za-zÁÉÍÓÚáéíóúñÑ]{4,}$/.test(x));
      if (ws.length >= 3 && ws.slice(1).every((x) => /^[A-ZÁÉÍÓÚÑ]/.test(x)) && /[áéíóúñ]|\b(?:tu|tus|de|la|el|los|las|con|para)\b/i.test(h[1]))
        add('HUM-ES', 'warn', rel, n, 'mayúsculas de título; en español solo la primera palabra y nombres propios', line);
    }
  });
  if (words >= 80 && dashes / words > 1 / 120) add('HUM-RITMO', 'warn', rel, 0, `${dashes} guiones largos en ${words} palabras: tic de estilo; usa punto, coma o paréntesis`);
  if (words >= 40 && excl / words > 1 / 40) add('HUM-RITMO', 'warn', rel, 0, `${excl} exclamaciones en ${words} palabras: entusiasmo genérico`);
  if (deco >= 2) add('HUM-RITMO', 'warn', rel, 0, `${deco} emojis decorativos (✨🚀…): solo si la voz del producto los usa y el momento lo pide`);
  if (tu && usted) add('HUM-TRATO', 'warn', rel, 0, 'mezcla tú y usted: usa el tratamiento de la tarjeta de público');
}

const errors = findings.filter((f) => f.level === 'error');
if (asJson) {
  console.log(JSON.stringify({ files: files.length, ok: errors.length === 0, findings }, null, 2));
} else {
  console.log(`Humanize · señales de IA · ${files.length} archivo(s)`);
  if (!findings.length) console.log('  ✅ sin señales deterministas');
  for (const f of findings) console.log(`  ${f.level === 'error' ? '❌' : '⚠️ '} ${f.id}  ${f.file}${f.line ? ':' + f.line : ''}  ${f.msg}${f.text ? `  «${f.text}»` : ''}`);
  console.log(errors.length ? `\n${errors.length} hallazgo(s) bloqueante(s).` : '\nSin bloqueantes. Falta el juicio: tarjeta de público, tono por momento e integración de la IA.');
}
process.exit(errors.length ? 1 : 0);
