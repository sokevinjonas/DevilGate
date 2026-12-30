import esbuild from 'esbuild';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const outDir = path.join(__dirname, 'dist');
fs.mkdirSync(outDir, { recursive: true });

const jsResult = await esbuild.build({
  entryPoints: [path.join(__dirname, 'src/main.ts')],
  bundle: true,
  minify: true,
  format: 'iife',
  target: ['es2022'],
  write: false,
});

const cssText = fs.readFileSync(path.join(__dirname, 'src/styles.css'), 'utf-8');
const template = fs.readFileSync(path.join(__dirname, 'src/template.html'), 'utf-8');
const jsCode = jsResult.outputFiles[0].text.replace(/<\/script>/gi, '<\\/script>');

const finalHtml = template
  .replace('/* __STYLES__ */', () => cssText)
  .replace('/* __SCRIPT__ */', () => jsCode);

const outFile = path.join(outDir, 'control-panel.html');
fs.writeFileSync(outFile, finalHtml, 'utf-8');
console.log(`Built ${outFile} (${(Buffer.byteLength(finalHtml, 'utf-8') / 1024).toFixed(1)} KB)`);
