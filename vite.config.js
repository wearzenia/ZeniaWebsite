import { defineConfig } from 'vite';
import { resolve } from 'path';
import { cpSync, existsSync } from 'fs';

// Files the pages load at runtime (not through Vite's bundler).
// They must be copied into dist/ as-is, or the live site loses them.
const STATIC_FILES = [
  'Assets',              // product photos, logos, share-preview image
  'assets-manifest.js',  // list of product photos per collection
  'zenia-enquiry.js',    // WhatsApp buttons, sticky bar, quick enquiry form
  'favicon.png',
  'robots.txt',
  'sitemap.xml',
  'llms.txt',
  'CNAME'
];

function copyStaticFiles() {
  return {
    name: 'copy-static-files',
    apply: 'build',
    closeBundle() {
      for (const item of STATIC_FILES) {
        const from = resolve(__dirname, item);
        if (existsSync(from)) cpSync(from, resolve(__dirname, 'dist', item), { recursive: true });
      }
    }
  };
}

export default defineConfig({
  base: '/',
  plugins: [copyStaticFiles()],
  build: {
    rollupOptions: {
      input: {
        main: resolve(__dirname, 'index.html'),
        hindi: resolve(__dirname, 'index-hi.html'),
        'nighties': resolve(__dirname, 'nighties.html'),
        'nighties-hi': resolve(__dirname, 'nighties-hi.html'),
        'kaftans': resolve(__dirname, 'kaftans.html'),
        'kaftans-hi': resolve(__dirname, 'kaftans-hi.html'),
        'short-kaftans': resolve(__dirname, 'short-kaftans.html'),
        'short-kaftans-hi': resolve(__dirname, 'short-kaftans-hi.html'),
        'coord-sets': resolve(__dirname, 'coord-sets.html'),
        'coord-sets-hi': resolve(__dirname, 'coord-sets-hi.html'),
        'night-suits': resolve(__dirname, 'night-suits.html'),
        'night-suits-hi': resolve(__dirname, 'night-suits-hi.html'),
        'midi-dresses': resolve(__dirname, 'midi-dresses.html'),
        'midi-dresses-hi': resolve(__dirname, 'midi-dresses-hi.html'),
        'feeding-nighties': resolve(__dirname, 'feeding-nighties.html'),
        'feeding-nighties-hi': resolve(__dirname, 'feeding-nighties-hi.html'),
        'fancy-nightwear': resolve(__dirname, 'fancy-nightwear.html'),
        'fancy-nightwear-hi': resolve(__dirname, 'fancy-nightwear-hi.html'),
        'guides': resolve(__dirname, 'guides.html'),
        'guides-hi': resolve(__dirname, 'guides-hi.html'),
        'best-nighty-fabric-for-summer': resolve(__dirname, 'best-nighty-fabric-for-summer.html'),
        'best-nighty-fabric-for-summer-hi': resolve(__dirname, 'best-nighty-fabric-for-summer-hi.html'),
        'hospital-bag-checklist': resolve(__dirname, 'hospital-bag-checklist.html'),
        'hospital-bag-checklist-hi': resolve(__dirname, 'hospital-bag-checklist-hi.html'),
        'bridal-trousseau-nightwear': resolve(__dirname, 'bridal-trousseau-nightwear.html'),
        'bridal-trousseau-nightwear-hi': resolve(__dirname, 'bridal-trousseau-nightwear-hi.html'),
        'wholesale-nightwear': resolve(__dirname, 'wholesale-nightwear.html'),
        'wholesale-nightwear-hi': resolve(__dirname, 'wholesale-nightwear-hi.html'),
        'size-chart': resolve(__dirname, 'size-chart.html'),
        'size-chart-hi': resolve(__dirname, 'size-chart-hi.html'),
        contact: resolve(__dirname, 'contact.html'),
        contactHi: resolve(__dirname, 'contact-hi.html'),
        about: resolve(__dirname, 'about-zenia.html'),
        privacy: resolve(__dirname, 'privacy.html'),
        terms: resolve(__dirname, 'terms.html')
      }
    }
  }
});
