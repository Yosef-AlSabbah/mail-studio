// Pictures of finished e-mails: node shots.mjs OUT SHOTS [PICTURES] [name name ...]
// OUT holds the .html files, SHOTS gets the .png files, PICTURES is the folder shown in place of the web address.
// For each mail: light, dark, phone, no pictures, and "forced": a dark mode that swaps the colours but not the pictures.
// Needs Playwright: npm i playwright && npx playwright install chromium (or CHROMIUM=/path/to/chromium with playwright-core).
import { createRequire } from 'node:module';
import { existsSync, mkdirSync, readFileSync, readdirSync } from 'node:fs';
import { basename, join, resolve } from 'node:path';

const [out, shots, pictures = 'pictures', ...names] = process.argv.slice(2);
if (!shots) {
	console.error('node shots.mjs OUT SHOTS [PICTURES] [name ...]');
	process.exit(1);
}
let chromium;
for (const from of [join(process.cwd(), 'x.js'), import.meta.url])
	for (const pack of ['playwright', 'playwright-core'])
		try {
			chromium ??= createRequire(from)(pack).chromium;
		} catch {}
if (!chromium) {
	console.error('Playwright is missing: npm i playwright && npx playwright install chromium');
	process.exit(1);
}
mkdirSync(shots, { recursive: true });
const browser = await chromium.launch(process.env.CHROMIUM ? { executablePath: process.env.CHROMIUM } : {});
const mails = readdirSync(out).filter((f) => f.endsWith('.html') && (!names.length || names.includes(basename(f, '.html'))));
const looks = { light: [760, 'light'], dark: [760, 'dark'], phone: [390, 'light'], 'phone-dark': [390, 'dark'], nopics: [760, 'light'], forced: [760, 'light'] };
let wide = 0;
await Promise.all(
	Object.entries(looks).map(async ([look, [width, scheme]]) => {
		const page = await browser.newPage({ viewport: { width, height: 200 }, colorScheme: scheme, deviceScaleFactor: 1.5 });
		// nothing is loaded from the internet: pictures come from the folder, by their name
		await page.route(/^https?:/, (route) => {
			const file = resolve(pictures, basename(new URL(route.request().url()).pathname));
			return look !== 'nopics' && existsSync(file) ? route.fulfill({ body: readFileSync(file), contentType: 'image/png' }) : route.abort();
		});
		for (const mail of mails) {
			await page.setContent(readFileSync(join(out, mail), 'utf8'), { waitUntil: 'load' });
			if (look === 'forced')
				await page.evaluate(() => {
					// read every colour first: a changed parent would change what its children inherit
					const seen = [...document.querySelectorAll('body *,body')].map((e) => [e, getComputedStyle(e).color, getComputedStyle(e).backgroundColor, getComputedStyle(e).borderTopColor]);
					for (const [e, colour, back, line] of seen) {
						const turn = (c) => c.replace(/^rgb\((\d+), (\d+), (\d+)\)$/, (_, ...v) => {
							const [r, g, b] = v.map(Number), l = (Math.max(r, g, b) + Math.min(r, g, b)) / 2, m = 1 - (l / 255) * 0.88;
							return `rgb(${[r, g, b].map((x) => Math.round(Math.min(255, Math.max(0, (x - l) * 0.5 + m * 255)))).join(',')})`;
						});
						const [ink, ground] = [turn(colour), turn(back)];
						e.style.setProperty('color', ink, 'important');
						e.style.setProperty('border-color', turn(line), 'important');
						if (back !== 'rgba(0, 0, 0, 0)') e.style.setProperty('background-color', ground, 'important');
					}
				});
			const over = await page.evaluate(() => document.documentElement.scrollWidth - innerWidth);
			if (over > 0) wide++, console.log(`TOO WIDE by ${over}px: ${mail} (${look})`);
			await page.screenshot({ path: join(shots, `${basename(mail, '.html')}-${look}.png`), fullPage: true });
		}
	}),
);
await browser.close();
console.log(`${mails.length} mails, ${Object.keys(looks).length} looks each, in ${shots}`);
process.exit(wide ? 1 : 0);
