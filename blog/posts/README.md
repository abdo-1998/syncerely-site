# Writing a post

The easy way: the **Blog** tab on https://syncerely.app/admin.html. By hand:

1. On github.com, open this folder and pick **Add file › Create new file**.
2. Name it after the post, like `say-hi-to-syncerely.md`. That becomes its address:
   syncerely.app/blog/say-hi-to-syncerely.html
3. Start with this, then write:

```
---
title: Say hi to Syncerely
date: 2027-01-31
summary: One or two lines, shown on the blog page and when the post is shared.
image: /assets/img/og.jpg
draft: yes
---

Your first paragraph.
```

4. **Commit changes**. It's live in a minute or two.

- `draft: yes` keeps it off the site. Take the line out to publish.
- `image` is the picture on the blog page and in shared links, best at 1200 × 630. Leave the line out for the usual one.

## How to write things

| You write | You get |
|---|---|
| `## A heading` | A heading (`###` for a smaller one) |
| `**bold**`, `*italic*` | **bold**, *italic* |
| `[the guides](/guides/)` | A link |
| `- one` on each line | A list (`1. one` for numbers) |
| `> words` | A quote |
| `![What it shows](/assets/img/5-pairs.jpg "Words under it")` | A picture, in a paragraph of its own |
| Two or three pictures, one under another with no empty line between | They sit side by side (on a phone you swipe) |
| `![What it shows](/assets/video/blog-lens.mp4 "Words under it")` | A short silent clip, playing by itself (needs a .jpg of its first frame with the same name) |
| `---` | A line across |

Leave an empty line between paragraphs. If something's missing at the top, the post isn't built and the
**Actions** tab says what.
