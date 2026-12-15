# Privacy Policy — Content Watcher

_Last updated: 2026-12-15_

Content Watcher lets you share a browser tab live with friends.

**What the extension does with your data**
- When you click "Share video tab", the picture and sound of the selected tab are captured and streamed peer-to-peer (WebRTC) to guests who have your invite link. Capture only starts on your click and stops when you end the room or close the host tab.
- The room server relays only connection-setup messages (WebRTC offers, answers, ICE candidates). Video and audio do not pass through it unless a TURN relay is configured.
- The extension stores one setting locally (`chrome.storage.local`): the room server address you entered.

**What we do not do**
- No accounts, analytics, advertising, or tracking.
- We do not sell or transfer user data to third parties, and do not use it for purposes unrelated to the extension's single purpose.
- We do not read or store page content, browsing history, or tab contents. Rooms live in server memory only and are deleted after at most six hours, when the host leaves, or when the server restarts.

**Third parties**
Connections may use a STUN/TURN service (by default Google's public STUN server), which sees participants' IP addresses as part of normal WebRTC operation.

**Contact:** <YOUR-EMAIL-HERE>
