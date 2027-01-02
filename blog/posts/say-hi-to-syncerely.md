---
title: Say hi to Syncerely
date: 2026-12-31
summary: Samsung Gallery stopped syncing my photos to OneDrive, so I built my own app. Here's what it does and who's behind it.
---

Last September, the app I trusted with all my photos stopped doing its job.

Hello there! I'm Abdo, and I built Syncerely on my own.

I used Samsung Gallery's OneDrive sync every single day, and that even led me to upgrade my OneDrive storage plan. However, on 30 September it switched off: on One UI 9, Gallery syncs with Google instead. This was a huge slap in the face, since it meant losing a mechanism I had relied on for years. It also made my upgraded OneDrive subscription feel like a huge waste of money, since now I had to think about how to move all of that into Google Photos.

But I didn't want to. I wanted my photos to stay in OneDrive, in my own folders, in their original folder structures, and I wanted the two-way sync mechanism. So I did the sensible thing and built my own app.

It's called Syncerely, and it's [free to try on Google Play](https://play.google.com/store/apps/details?id=com.abdosdevstudio.syncerely). Here's why I think you'll like it.

## What it does

I want to be clear: Syncerely is not a revolutionary idea; it is simply a modern take on an old problem, with a little sprinkle of features here and there that I couldn't find in other sync apps. In short, you pick a folder on your phone and a destination folder in your cloud, and Syncerely keeps them matching, subfolders, folder structure and all. Turn on background sync, take a photo, and it's in your cloud almost instantly. Rename a folder on one side and the other follows.

Picture a weekend away. You take 200 photos, and by the time you're home they're in your cloud, in the same folders. You delete the blurry ones on your phone, and they go from your cloud too. Then your phone runs out of space, so you free up the ones that are already safe. That's the whole idea: you look after your photos in one place, and the other side keeps up.

And you don't have to start from your phone. If you're anything like me, years of photos are already sitting in your cloud, sorted into folders you care about. So you can start from there instead: open your cloud inside Syncerely, peek at the photos in each folder, tick the ones you want, and they come down to your phone, simple as that. Keep it one-way, so nothing in your cloud is ever touched, or make it two-way and carry on from where you left off. And if some of those photos are already in the matching folder on your phone, they're recognised and not copied again.

It works with OneDrive, Dropbox and Google Drive, on any phone with Android 10 or newer, Samsung or not.

![Syncerely's Home, with everything up to date](/assets/img/1-home.jpg "One look at Home and you know where you stand.")

## The bit I couldn't stop polishing

Before I started building Syncerely, I looked at the alternatives, and there's one thing I kept noticing with all of them: why do sync apps look like a settings page from 2012? I wanted a modern app, one I'd enjoy opening, and one with the modern features you'd wish sync apps had but no one bothered to build.

So there are beautiful animations everywhere, frosted glass, predictive back-swipe, light, dark, pure OLED black with four colour themes, and progress you can actually read. Everything you'd expect a modern app to have. The navigation bar also has a neat glass lens that follows your finger, inspired by Apple's design language.

![The colour themes](/assets/img/11-themes.jpg "Same app, your colours.")
![The glass lens sliding along the tab bar](/assets/video/blog-lens.mp4 "A lens that follows your finger")

![Swiping back from a guide, with the page behind peeking out](/assets/video/blog-swipe-back.mp4 "Swipe back, and peek behind")
![A sync in progress, in the pink theme](/assets/video/blog-progress.mp4 "Progress you can actually read")

## The bit I was most careful about

The scariest thing about a sync app is one bad sync, and your photos are gone. That's the part I worked on hardest.

- Files on your phone that a sync removes go to a trash first, so you can still change your mind and restore them.
- If a sync is about to empty a whole folder, it stops and asks you.
- If a photo changed on both sides, you keep both.
- Every copy is checked before it counts as synced.

![Picking a few deleted photos in the trash and restoring them](/assets/video/blog-trash.mp4 "Deleted by mistake? It's all still here.")

Your files go straight from your phone to your own cloud, never through my servers. And there are no ads in the app, ever.

If you prefer a sync that just gets on with it (my personal preference also), you can switch off the checks that stop and ask, one by one. Deleted files still go to the trash unless you choose otherwise, and keeping both versions and checking every copy always stay on.

## A glimpse of what the app offers

- **Free up space** clears the phone copies of photos that are already safe in your cloud, and brings them back any time.
- **Preview sync** shows every upload, download and deletion before anything happens, sort of like a mock sync (or Terraform plan, for the nerds out there).
- **Moving to a new phone** is made easy. Sign in, and your folders come back without uploading everything again.
- **Guided tours** are built into the app, since sync apps can be understandably complicated and frustrating to use. Pick a guide, tap Try it, and it walks you through on your own folders.
- Start from your cloud and bring whole folders down to your phone, several at once, with a look inside before you pick.
- Also pick between two versions of a photo side by side, review big deletions before they happen, use it on several phones, look back at everything it did, and so much more.

![Preview sync, with what would be uploaded, downloaded and deleted](/assets/img/guides/preview.jpg "See it all before it happens.")

Syncing one folder with one cloud is free. Pro takes the limits off, and you can try it free for 7 days.

## This is only the start

This is my first blog post, and the first of many. The app is already out, but I'm still working on the marketing bit, so you probably haven't seen it around yet. That makes you one of the early ones.

I'll be sharing more here: a closer look at some of the features, the challenges I ran into, the decisions I made and why, and what's coming next.

## Come say hi

Syncerely is [on Google Play](https://play.google.com/store/apps/details?id=com.abdosdevstudio.syncerely).

Found a bug, or have an idea? There's [r/syncerely](https://www.reddit.com/r/syncerely/), [@syncerelyapp](https://x.com/syncerelyapp) on X, and [support@syncerely.app](mailto:support@syncerely.app). It's only me on the other end, and I read everything.
