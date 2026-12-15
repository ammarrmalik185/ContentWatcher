// Builds dist/content-watcher-<version>.zip for the Chrome Web Store.
import {readdirSync, readFileSync, mkdirSync, rmSync} from 'node:fs';
import {execFileSync} from 'node:child_process';
const dir = 'Content Watcher';
const {version} = JSON.parse(readFileSync(`${dir}/manifest.json`, 'utf8'));
const out = `${process.cwd()}/dist/content-watcher-${version}.zip`;
mkdirSync('dist', {recursive: true}); rmSync(out, {force: true});
// bsdtar (Windows 10+/macOS) writes spec-compliant zips; Compress-Archive on PS 5.1 writes backslash paths.
if (process.platform === 'win32' || process.platform === 'darwin')
  execFileSync(process.platform === 'win32' ? `${process.env.SystemRoot}/System32/tar.exe` : 'tar', ['-a', '-cf', out, '-C', dir, ...readdirSync(dir)], {stdio: 'inherit'});
else execFileSync('zip', ['-r', out, '.'], {cwd: dir, stdio: 'inherit'});
console.log('Created', out);
