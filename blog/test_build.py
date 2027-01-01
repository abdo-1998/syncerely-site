"""python3 blog/test_build.py"""
import unittest

from build import body, inline


class Build(unittest.TestCase):
    def test_words(self):
        self.assertEqual(inline("**Bold**, *soft* and `a*b*c`"), "<strong>Bold</strong>, <em>soft</em> and <code>a*b*c</code>")
        self.assertEqual(inline("2 * 3 * 4, Holiday #2.jpg & <b>"), "2 * 3 * 4, Holiday #2.jpg &amp; &lt;b&gt;")

    def test_links(self):
        self.assertEqual(inline("[the **`x`** guide](/guides/)"), '<a href="/guides/">the <strong><code>x</code></strong> guide</a>')
        self.assertEqual(inline("**[a](https://b.c/d*e*f)**"), '<strong><a href="https://b.c/d*e*f">a</a></strong>')
        self.assertNotIn("<a", inline("[x](javascript:alert(1))"))
        self.assertNotIn("<a", inline("[x](//elsewhere.com)"))

    def test_blocks(self):
        self.assertEqual(body("## Why\nBecause\nof this"), "<h2>Why</h2>\n<p>Because of this</p>")
        self.assertEqual(body("- one\n  more\n- two"), "<ul><li>one more</li><li>two</li></ul>")
        self.assertEqual(body("1. one\n2. two"), "<ol><li>one</li><li>two</li></ol>")
        self.assertEqual(body("> said\n> so"), "<blockquote><p>said so</p></blockquote>")
        self.assertEqual(
            body('![Home](/a.jpg "The home page")'),
            '<figure><img src="/a.jpg" alt="Home" loading="lazy"><figcaption>The home page</figcaption></figure>',
        )

    def test_rows_and_clips(self):
        clip = '<figure><video src="/a.mp4" poster="/a.jpg" aria-label="Lens" muted loop playsinline preload="none"></video></figure>'
        self.assertEqual(body("![Lens](/a.mp4)"), clip)
        self.assertEqual(body("![Lens](/a.mp4)\n![Lens](/a.mp4)"), f'<div class="b-row">{clip}{clip}</div>')
        self.assertTrue(body("![Lens](/a.mp4)\nand words").startswith("<p>"))


unittest.main()
