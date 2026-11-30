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
        // kaftans: resolve(__dirname, 'kaftans.html'),
        // nightSuits: resolve(__dirname, 'night-suits.html'),
        // nighties: resolve(__dirname, 'nighties.html'),
        // coordSets: resolve(__dirname, 'coord-sets.html'),
        // fancy: resolve(__dirname, 'fancy.html'),
        contact: resolve(__dirname, 'contact.html'),
        contactHi: resolve(__dirname, 'contact-hi.html'),
        about: resolve(__dirname, 'about-zenia.html'),
        privacy: resolve(__dirname, 'privacy.html'),
        terms: resolve(__dirname, 'terms.html')
      }
    }
  }
});
