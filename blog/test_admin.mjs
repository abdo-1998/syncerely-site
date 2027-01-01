// node blog/test_admin.mjs: the admin page's preview draws a post exactly as blog/build.py does.
import {execFileSync} from "node:child_process";
import {readFileSync, readdirSync} from "node:fs";

const here = new URL(".", import.meta.url).pathname;
const page = readFileSync(here + "../admin.html", "utf8");
const code = page.split("/*<markdown>*/")[1].split("/*</markdown>*/")[0];
const draw = new Function(code + "; return mdBody")();

const posts = readdirSync(here + "posts").filter(f => f.endsWith(".md")).map(f => readFileSync(here + "posts/" + f, "utf8"));
const samples = [
  ...posts,
  "**Bold**, *soft* and `a*b*c`",
  "2 * 3 * 4, Holiday #2.jpg & <b> \"quotes\" 'too'",
  "[the **`x`** guide](/guides/) and **[a](https://b.c/d*e*f)**",
  "[x](javascript:alert(1)) [y](//elsewhere.com) [z](mailto:a@b.c)",
  "## Why\nBecause\nof this\n\n### Smaller\n\ntext",
  "- one\n  more\n- two\n\n1. one\n2. two\n\n* star\n* list",
  "> said\n> so\n\n---\n\nend",
  '![Home "x"](/a.jpg "The *home* page")\n\n![](/b.jpg)\n\n![bad](javascript:x)',
  '![Lens](/a.mp4 "A *lens*")\n![Home](/a.jpg "Home")\n\n![One](/b.mp4)\n\n![a](/a.jpg)\nand words\n\n![a](/a.jpg)\n![b](javascript:x)',
  "café*s* and *é*, snake_case, ** not bold **, ***both***",
  "`<script>` \"it's\" [a&b](/x?a=1&b=2)",
];
const python = JSON.parse(execFileSync("python3", ["-B", "-c", "import json,sys;sys.path.insert(0,sys.argv[1]);from build import body;print(json.dumps([body(s) for s in json.load(sys.stdin)]))", here], {input: JSON.stringify(samples), encoding: "utf8"}));
let wrong = 0;
samples.forEach((s, i) => {
  if (draw(s) !== python[i]) {
    wrong++;
    console.log("DIFFERENT for", JSON.stringify(s.slice(0, 80)), "\n  site:   ", python[i].slice(0, 400), "\n  preview:", draw(s).slice(0, 400));
  }
});
console.log(wrong ? `${wrong} different` : `${samples.length} the same`);
process.exit(wrong ? 1 : 0);
