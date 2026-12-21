// Builds one player's guide in every language it has texts for.
//
//     node docs/build-guide.js <guide folder> <output folder>
//
// The Pages workflow (.github/workflows/pages.yml) runs it for every docs/<group>/<fix>/guide/ that has a src/ folder;
// run it by hand to read a guide before pushing it.
//
// The guide folder holds src/*.html (the pages, with markers in place of their texts), i18n/<lang>.json (the texts of
// one language) and imgs/ (images shared by every language; imgs/<lang>/ holds those of one language, such as the
// captures of the game in that language). The output gets <lang>/<page>.html for each language, imgs/, and the
// guide's index.html (the page that sends to a language), copied as it is.
//
// Markers in a page:
//   {{t:<page>.<key>}}  a text, as HTML
//   {{json:<path>}}     a value as JSON, for a script (an object of texts, a string)
//   {{img:<file>}}      imgs/<lang>/<file> if the language has one, else imgs/<file>
//   {{lang}}            the language's code
//   {{langs}}           links to the same page in the other languages
// A marker with no value in a language stops the build: nothing goes missing in silence.
'use strict';
const fs = require('fs');
const path = require('path');

const [guide, out] = process.argv.slice(2);
if (!guide || !out) {
    console.error('usage: node build-guide.js <guide folder> <output folder>');
    process.exit(2);
}

const langs = fs.readdirSync(path.join(guide, 'i18n')).filter(f => f.endsWith('.json')).map(f => f.slice(0, -5)).sort();
const texts = Object.fromEntries(langs.map(l => [l, JSON.parse(fs.readFileSync(path.join(guide, 'i18n', l + '.json'), 'utf8'))]));
const pages = fs.readdirSync(path.join(guide, 'src')).filter(f => f.endsWith('.html')).sort();

const lookup = (lang, dotted) => {
    let v = texts[lang];
    for (const k of dotted.split('.')) {
        if (v === null || typeof v !== 'object' || !(k in v)) {
            throw new Error(`${lang}: no text for ${dotted}`);
        }
        v = v[k];
    }
    return v;
};

let errors = 0;
for (const lang of langs) {
    fs.mkdirSync(path.join(out, lang), { recursive: true });
    for (const page of pages) {
        const src = fs.readFileSync(path.join(guide, 'src', page), 'utf8');
        const html = src.replace(/\{\{(t|json|img):([^}]+)\}\}|\{\{(lang|langs)\}\}/g, (m, kind, arg, bare) => {
            try {
                if (bare === 'lang') return lookup(lang, 'common.lang');
                if (bare === 'langs') {
                    return langs.filter(l => l !== lang).map(l =>
                        `<a href="../${l}/${page}" hreflang="${l}" lang="${l}">${lookup(l, 'common.name')}</a>`).join(' ');
                }
                if (kind === 't') return lookup(lang, arg);
                // A script must not meet "</" in a string: it would end the <script> element.
                if (kind === 'json') return JSON.stringify(lookup(lang, arg)).replace(/<\//g, '<\\/');
                return fs.existsSync(path.join(guide, 'imgs', lang, arg)) ? `../imgs/${lang}/${arg}` : `../imgs/${arg}`;
            } catch (e) {
                console.error(`${page}: ${e.message}`);
                errors++;
                return m;
            }
        });
        fs.writeFileSync(path.join(out, lang, page), html);
    }
}
if (errors) {
    console.error(`${errors} missing text(s): the build failed`);
    process.exit(1);
}
fs.cpSync(path.join(guide, 'imgs'), path.join(out, 'imgs'), { recursive: true });
if (fs.existsSync(path.join(guide, 'index.html'))) {
    fs.copyFileSync(path.join(guide, 'index.html'), path.join(out, 'index.html'));
}
console.log(`${guide}: ${pages.length} page(s) in ${langs.join(', ')}`);
