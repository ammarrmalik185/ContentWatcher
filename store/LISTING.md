# Chrome Web Store listing

**Name:** Content Watcher: Watch Together
**Category:** Social & Communication
**Summary (≤132 chars):** Share a video tab with friends. You control playback; everyone watches together, no install needed for guests.

## Description
Content Watcher turns any video tab into a private watch party.

1. Open a video, click the extension, and start a room.
2. Share the tab and send the private link.
3. Friends watch live in their browser — no extension, no account.

You play, pause and seek on the original site; guests just watch, with their own volume and fullscreen. Up to 8 guests per room. Ending the room (or closing the host tab) disconnects everyone and invalidates the link.

Notes: the whole shared tab is visible to guests. DRM-protected video or sites that block capture may appear blank. Requires a room server (your own or a hosted one) entered in the extension.

## Single purpose
Share the user's current video tab live with invited guests for synchronized group viewing.

## Permission justifications
- **tabCapture** — captures the picture/audio of the tab the user chooses to share.
- **activeTab** — identifies the tab the user is on when they start a room.
- **storage** — remembers the room server address.
- **Optional host permissions (https://*/*, localhost)** — requested at runtime only for the room server address the user enters, to create rooms and exchange connection setup messages.
- **Remote code:** none. All code is bundled.

## Data usage disclosures
No personally identifiable info, health, financial, auth, location, web history, or user activity collected. Website content (tab audio/video) is transmitted peer-to-peer only at the user's request. Certify: no sale of data, no unrelated use, no creditworthiness use.

## Assets checklist
- Icon 128×128: bundled (`Content Watcher/icons/icon128.png`); 512 master in `store/icon-512.png`
- Screenshots (1280×800 or 640×400, 1–5): **you must capture these** (host room + guest page)
- Small promo tile 440×280: required — **to create**
- Privacy policy URL: host `store/PRIVACY.md` publicly (e.g. GitHub Pages) and paste the URL
