# Syncerely site

Public files for the Syncerely Android app, served by GitHub Pages at
https://abdo-1998.github.io/syncerely-site/

- `messages.json`: important messages the app shows on Home.
- `index.html`: a plain front page.

## Sending a message to every user

The app reads `messages.json` when it opens, then every minute while it's on screen. Changes go live
about a minute after you save, so open apps show them within about 2 minutes. When the app isn't open,
it reads the file after a scheduled background sync, at most once a day, so a critical message's
notification can take a day or more to arrive. Nothing about the user is sent.

### The easy way: the messages page (phone or computer)

Open https://syncerely.app/admin.html

It has four tabs: **Messages**, **Releases**, **Pauses** and **Blog**. On a phone, writing one opens its own page.

- The list shows each message with a **•••** menu to edit or remove it. **Select** removes several at once.
- **New message**: Normal or Critical, a title and text, and how long it shows. **More options** has the
  start time, a link (the Play Store makes the button say Update) and which app versions. The preview
  shows it as Home will. **Post message** and it's live in about a minute.
- **Add to batch** keeps a message and lets you write the next; Post sends them all together.
- **Next 7 days** (on a phone, **Week**) shows when each message runs. Tap a bar to open its message.
- An edited message stays closed for anyone who closed it, and nobody is notified again.

The first time on a device it asks for a GitHub token, kept only in that browser:
GitHub, Settings, Developer settings, Fine-grained tokens, Generate new token. Repository access:
only **syncerely-site**. Permissions: **Contents: Read and write**, nothing else. If a device is lost,
delete the token on GitHub and it stops working everywhere.

### By hand

1. Open https://github.com/abdo-1998/syncerely-site/edit/main/messages.json (sign in to GitHub).
2. Add a message inside the `[ ]` (copy one of the examples below).
3. Tap **Commit changes**.

To take a message down, delete it from the list and commit again. An empty list is fine:

```json
{
  "messages": []
}
```

### A normal message

A card on Home under the status card, with a close X. Once closed, it stays closed on that phone.

```json
{
  "messages": [
    {
      "id": "2026-12-drive-slow",
      "title": "Google Drive is slow today",
      "text": "Google says uploads may take longer until tonight. Nothing is lost; syncs carry on.",
      "expires": "2026-12-02"
    }
  ]
}
```

### A critical message

The card in the warning colour, with an **Update** button when `link` is the Play Store (otherwise
**Read more**). It also arrives as one notification. It has no close X: it goes away when it no longer
applies, so set `maxVersion` to the last affected version.

```json
{
  "messages": [
    {
      "id": "2026-12-onedrive-bug",
      "severity": "critical",
      "title": "Please update Syncerely",
      "text": "A bug in this version can stop OneDrive uploads. Version 1.0.3 fixes it.",
      "maxVersion": 24,
      "link": "https://play.google.com/store/apps/details?id=com.abdosdevstudio.syncerely"
    }
  ]
}
```

### Every field

| Field | Needed | What it does |
|---|---|---|
| `id` | yes | Any unique name. A new id is a new message (closed ones stay closed by id). |
| `title` | yes | The bold first line. |
| `text` | yes | One or two sentences. |
| `severity` | no | `"normal"` (default) or `"critical"`. |
| `minVersion` / `maxVersion` | no | Only these app version codes (both ends included). The version code is the number in brackets in Settings' Report a problem summary, e.g. `118`. |
| `link` | no | A page to open. A Play Store link makes the button say **Update**. |
| `expires` | no | Last day it shows, as `"yyyy-mm-dd"`. |

### Forcing an update

On the admin page, under **Releases**, open the release's **•••** menu and tap **Force this update**.
Everyone on an older version then gets a full-screen update they can't close, until they update. **Stop forcing** turns it off.

- Release that version to everyone on Play first: the app only forces what Play offers that phone.
- It only works for installs from Play. Open apps pick it up within about a minute.
- Use it only for a fix that matters.

By hand, it's `"forceUpdateBelow"` next to `"messages"`: everyone below that version code has to update.

```json
{
  "forceUpdateBelow": 25,
  "messages": []
}
```

### Pausing syncing

On the admin page, under **Pauses**, tap **New pause**. Use it for a bug that could harm photos (set
"Only versions below" to the version with the fix) or while one cloud misbehaves.

- It stops automatic syncs, Sync now, Free up space and bringing files back. The app still opens and no file is touched.
- Every pause ends by itself, 30 days away at most. Extend it or end it early from its **•••** menu.
- It works on 0.1.157 and newer. A sync reads this file before it starts and every few minutes while it runs.
- If this site can't be reached, the last copy the phone read counts.

By hand, it's `"pauses"` next to `"messages"`. Without `endsAt` (milliseconds since 1970) it does nothing.

```json
{
  "pauses": [
    { "id": "2026-12-dropbox", "reason": "Dropbox is having problems right now.", "clouds": ["dropbox"], "endsAt": 1797336000000 }
  ],
  "messages": []
}
```

`clouds` takes `dropbox`, `googledrive` and `onedrive`; empty means all. `below` limits it to versions
under that code, and `notify: true` also sends one notification.

### Check before you save

The whole file must stay valid JSON: commas between messages, none after the last, double quotes. If
the file is broken the app shows nothing (it never crashes), so a mistake hides messages rather than
breaking the app. Paste it into https://jsonlint.com to check if unsure.
