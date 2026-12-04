#!/usr/bin/env python3
"""Writes the feature pages of the site (site/features/*.html is not used:
pages sit next to index.html so every link stays relative).

    python3 scripts/build-pages.py

Edit the PAGES below, run the script, commit the generated files.
"""
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent / "site"
REPO = "https://github.com/dbuffoni/Pairnox"
DOCS = REPO + "/blob/main/docs"

NAV = [("features.html", "Features"), ("index.html#screenshots", "Screenshots"),
       ("index.html#download", "Download"), ("index.html#docs", "Docs")]

# Each page: file, title, description, eyebrow, h1, lead, blocks, related
# A block is ("text", html), ("shot", file, w, h, alt, caption) or
# ("pair", [shot, shot]) or ("list", [html, ...]) or ("code", text).
PAGES = [
 dict(file="plugins.html", name="Plugins and scripts",
  title="Plugins and scripts: extend Pairnox in Rhai or WebAssembly",
  desc="Write scripts in Rhai or plugins in Rhai and WebAssembly. Permissions you grant once, dialogs of the program, plugins that react to folder changes.",
  eyebrow="Extend it", h1="Make it do what <span>you</span> need",
  lead="Scripts and plugins run inside Pairnox, in a sandbox, with permissions you grant once. Small jobs are a few lines of Rhai; heavy ones are compiled to WebAssembly.",
  blocks=[
   ("shot", "plugins-window.png", 1280, 800, "The Plugins window listing official and unofficial plugins with their versions and an install state.", "The plugin list: official and unofficial repositories, versions, install and update in the row."),
   ("h", "One API, two engines"),
   ("text", "<p>A script or plugin sees the same functions as the panels do: list, read, write, copy, move and delete on local folders, SFTP, S3, WebDAV, SMB, agents and inside archives. Copy, move and delete are jobs of the transfer queue, so they show in the jobs window and can be stopped.</p>"),
   ("list", ["<b>Rhai</b>: a small language that looks like JavaScript and Rust. Nothing to install; <code>pnxr run tidy.rhai</code> runs it, and the same file can be a command in the F9 list.",
             "<b>WebAssembly</b>: write a plugin in Rust with the SDK (<code>pnxr plugin new</code>, <code>build</code>, <code>pack</code>). Memory and time are limited exactly, and every module carries a SHA-256 that is checked before each run.",
             "<b>The same rules</b> in both: the same functions, permissions and error codes, written once in Rust and declared in one spec file."]),
   ("code", '''// Put the photos of the active panel in a folder per year.
for photo in panel.files().filter(|f| f.ext.to_lower() == "jpg") {
    let year = format_date(photo.modified ?? now(), "YYYY");
    photo.move_to(panel.dir(year).make());
}'''),
   ("h", "Plugins come from a catalogue"),
   ("text", "<p>Plugins are not part of the program. The official ones live in their own repository, <a href=\"https://github.com/dbuffoni/pairnox-plugins\">pairnox-plugins</a>, as a catalogue: each release is a zip with its SHA-256, built by that repository's own CI. <i>Settings &gt; Plugins</i> (F7 in the window) lists them and installs, updates and removes in the row, and the address of the official catalogue can point to a mirror. The zip is checked and unpacked with care before anything is moved into place. A plugin that needs a newer Pairnox says so in the list before you download it, and one plugin can provide functions that another requires.</p>"),
   ("text", "<p>Every release also carries the <code>pnxr</code> command line program for Linux, Windows and macOS, so a plugin's CI can build, test and pack it with the same tools you have.</p>"),
   ("h", "Dialogs that belong to the program"),
   ("text", "<p>A plugin can ask the user with <code>alert</code>, <code>confirm</code>, <code>prompt</code>, <code>pick</code> and <code>form</code>. They are the program's own dialogs, with the same keys in the window and in the terminal, and the plugin's name in the title so you always know who is asking. A plugin can also show progress, put a text on the clipboard, move a panel to a folder or select files.</p>"),
   ("pair", [("plugin-form-light.png", 1280, 800, "A plugin's form dialog in the Pairnox window, with the plugin name in the title.", "A form asked by a plugin."), ("plugin-pick-dark.png", 1280, 800, "A plugin's pick list in the dark theme.", "A pick list, in the dark theme.")]),
   ("h", "You decide what a plugin may do"),
   ("text", "<p>The manifest lists what a plugin needs: folders it reads or writes, programs it runs, hosts it may reach, whether it reacts to events. The first time it runs, Pairnox shows that in plain words and asks. An update that asks for more asks again. The network permission never reaches addresses of your own machine or network.</p>"),
   ("shot", "plugin-allow-dark.png", 1280, 800, "The question that allows a plugin, listing its permissions in words.", "The question before a plugin runs for the first time."),
   ("h", "Plugins that start by themselves"),
   ("text", "<p>With the <code>events</code> permission and your yes, a plugin can react when a folder shown in a panel changes: watched on local disks, looked at every 30 seconds on remote locations, debounced, limited per minute and never started by its own changes.</p>"),
   ("h", "Written with an assistant"),
   ("text", "<p><code>pnxr run --types</code> prints the whole API and <code>pnxr test</code> tries a script or plugin on sample files in a throwaway folder, listing what it created, removed and changed. With an Anthropic key, <code>pnxr ai new \"description\"</code> has Claude write the script and fixes it until the test passes.</p>"),
  ],
  links=[(DOCS + "/scripting.md", "Scripting guide"), (DOCS + "/plugins.md", "Writing and publishing plugins"), (DOCS + "/adr/0068-rhai-and-wasm-engines.md", "Why Rhai and WebAssembly (ADR 0068)")]),

 dict(file="remote.html", name="Remote files",
  title="Remote files: SFTP, SMB, WebDAV and S3 in Pairnox",
  desc="Work on servers like on local folders: SFTP, SMB, WebDAV, S3 and archives, a small agent for fast remote work, and resumable transfers.",
  eyebrow="Anywhere", h1="Servers are just <span>another folder</span>",
  lead="Open an SFTP server, a share, a bucket or an archive in a panel and use the same commands as on your disk.",
  blocks=[
   ("pair", [("connection-sftp.png", 1280, 800, "The connection form in Pairnox with an SFTP address, user and login options.", "One form for a connection: address, user, login."), ("copy-light.png", 1280, 800, "The copy dialog with a destination and the options for when a file exists.", "Copying goes through the queue, with verification.")]),
   ("h", "The same commands everywhere"),
   ("list", ["<b>SFTP</b> through your system's OpenSSH client, so your keys, agent and config work.",
             "<b>SMB</b> shares, <b>WebDAV</b> servers and <b>S3</b> buckets (credentials from <code>~/.aws</code> and the system keyring).",
             "<b>Archives</b> (ZIP, 7-Zip, tar, RAR) open like folders, also inside other archives, and you can pack and unpack.",
             "Saved logins go to the system keyring, never to a plain file."]),
   ("h", "A small agent for Linux servers"),
   ("text", "<p>Copy the static <code>pnxr-agent</code> (x86_64 and aarch64) to a server and Pairnox lists, searches and hashes there instead of pulling every name over the network. Over SSH, or with <code>pnxr serve</code> over mutual TLS with signed one-time tokens. It also copies from server to server without passing the data through your computer.</p>"),
   ("h", "Transfers you can trust"),
   ("text", "<p>Copies run in a background queue with verification (size or hash), bandwidth limits, retries after network errors, resume after a crash and a number of files at once that adapts to the connection. The jobs window shows every job and lets you pause or cancel it.</p>"),
  ],
  links=[(DOCS + "/manual/README.md#remote-locations", "Remote locations in the manual"), (DOCS + "/manual/README.md#servers-the-agent-and-pnxr-serve", "The agent and pnxr serve"), (DOCS + "/manual/README.md#the-transfer-queue", "The transfer queue")]),

 dict(file="viewer.html", name="Viewer",
  title="Viewer: look inside files without leaving Pairnox",
  desc="Text, hex, Markdown, Word, spreadsheets, slides, PDF, 3D models and pictures including HEIC and RAW, in a viewer or as a quick view beside the files.",
  eyebrow="Look inside", h1="Open anything, <span>right here</span>",
  lead="F3 opens the viewer; Ctrl+Q turns the other panel into a quick view that follows your cursor.",
  blocks=[
   ("pair", [("viewer-markdown.png", 1280, 800, "A Markdown file rendered in the Pairnox viewer.", "Markdown, rendered."), ("viewer-model.png", 1280, 800, "A 3D model shown in the Pairnox viewer.", "A 3D model you can turn.")]),
   ("list", ["<b>Documents</b>: Markdown, Word, spreadsheets, slides and PDF, rendered, not just their text.",
             "<b>Pictures</b>: common formats plus HEIC (decoded without system libraries) and RAW (the embedded preview), with zoom.",
             "<b>Code and text</b>: syntax highlighting, wrapping, search, and a hex view for binary files.",
             "<b>3D models</b>: STL, OBJ, PLY and glTF, drawn shaded and turned with the keys.",
             "<b>Inside archives</b> and on remote locations, with the same keys."]),
   ("shot", "quick-view-light.png", 1280, 800, "Pairnox with a file list on the left and a quick view of the selected file on the right.", "The quick view follows the cursor in the other panel."),
   ("h", "Similar pictures"),
   ("text", "<p>The <b>Similar pictures</b> plugin groups near-identical photos by their look, not by their name, so you can keep the best of each series. It is a WebAssembly plugin that decodes ten thousand pictures in under twenty seconds.</p>"),
  ],
  links=[(DOCS + "/manual/README.md#the-viewer", "The viewer in the manual"), (DOCS + "/manual/README.md#quick-view", "Quick view")]),

 dict(file="rename-and-search.html", name="Rename and search",
  title="Rename and search: previews, saved searches and an AI that fills the form",
  desc="Multi-rename with a live preview of every new name, one search form with saved searches and a basket, and Claude filling either on request.",
  eyebrow="Do it in bulk", h1="Rename and find with <span>a preview</span>",
  lead="Nothing happens before you have seen it: every new name is previewed, and search results go to a basket you can open like a folder.",
  blocks=[
   ("shot", "multi-rename-light.png", 1280, 800, "The multi-rename form with a template and a list of old and new names.", "Multi-rename: one template, every new name previewed, conflicts refused."),
   ("h", "Multi-rename"),
   ("text", "<p>One readable template, a live preview of each new name, and a refusal when two files would end up with the same name. Templates can be saved. Prefer your editor? Rename in it and Pairnox applies the result.</p>"),
   ("shot", "search-light.png", 1280, 800, "The search form with a mask, a text and boxes for regex, subfolders, case and archives.", "One form for search: a mask, a text and a few boxes."),
   ("h", "Search"),
   ("text", "<p>Name, content, size and age in one form, on local folders, servers and inside archives. Saved searches come back with one key, and the results can be put in a <b>basket</b> that opens like a folder, to copy, pack or send them elsewhere.</p>"),
   ("h", "Let Claude fill the form"),
   ("text", "<p>In the search, multi-rename and select forms, <b>Ctrl+A</b> asks the AI to fill them in. Describe what you want (\"photos from last summer, larger than 2 MB\"); Claude fills the fields, you read them, change them if needed and confirm. It uses your own Anthropic API key (or another provider you set), and nothing runs until you press Enter.</p>"),
   ("pair", [("search-ai-light.png", 1280, 800, "The AI helper dialog with a request typed in.", "Describe what you want."), ("search-ai-filled-light.png", 1280, 800, "The search form filled in by the AI.", "The form is filled; you check and run it.")]),
   ("h", "Compare and synchronise"),
   ("text", "<p>Compare two folders by name, size and date, or two files by content; find duplicate files; synchronise two folders with a plan you confirm first.</p>"),
  ],
  links=[(DOCS + "/manual/README.md#renaming-many-files", "Renaming many files"), (DOCS + "/manual/README.md#searching-and-comparing", "Searching and comparing"), (DOCS + "/manual/README.md#synchronizing-folders", "Synchronizing folders")]),
]

HEAD = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#1E88E5">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="assets/social-preview.png">
<link rel="icon" href="favicon.ico" sizes="32x32">
<link rel="icon" href="assets/pairnox-logo-icon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="assets/icon-256.png">
<link rel="stylesheet" href="style.css?v=4">
<script>document.documentElement.className+=' js';try{{var t=localStorage.getItem('theme');if(t)document.documentElement.setAttribute('data-theme',t)}}catch(e){{}}</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="top">
<div class="wrap bar">
<a class="brand" href="index.html" aria-label="Pairnox home"><img src="assets/pairnox-logo-icon.svg" width="34" height="34" alt=""><span>Pair<b>nox</b></span></a>
<nav aria-label="Main">
{nav}
</nav>
<div class="tools"><a class="gh" href="https://github.com/dbuffoni/Pairnox">GitHub</a><button id="theme" type="button" hidden aria-label="Switch light or dark theme"><svg width="18" height="18" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9" fill="none" stroke="currentColor" stroke-width="2"/><path d="M12 3a9 9 0 0 1 0 18z" fill="currentColor"/></svg></button></div>
</div>
</header>
"""

FOOT = """<footer>
<div class="wrap">
<p>Pairnox <span id="ver"></span> · MIT licence · <a href="https://github.com/dbuffoni/Pairnox">GitHub</a> · <a href="https://github.com/dbuffoni/PairnoxWebSite">Source of this site</a></p>
</div>
</footer>
{lightboxes}
<script src="app.js?v=4"></script>
</body>
</html>
"""

def nav_html(current=None):
    return "\n".join(f'<a href="{h}"{" aria-current=\"page\"" if h == current else ""}>{t}</a>' for h, t in NAV)

def shot_html(s, ids):
    f, w, h, alt, cap = s
    i = "img-" + f.rsplit(".", 1)[0]
    ids.append((i, f, alt))
    return (f'<figure><a href="#{i}"><img src="assets/img/{f}" width="{w}" height="{h}" loading="lazy" alt="{alt}"></a>'
            f'<figcaption>{cap}</figcaption></figure>')

def page(p):
    ids = []
    body = []
    for b in p["blocks"]:
        k = b[0]
        if k == "h": body.append(f'<h2>{b[1]}</h2>')
        elif k == "text": body.append(b[1])
        elif k == "list": body.append("<ul class=\"points\">" + "".join(f"<li>{x}</li>" for x in b[1]) + "</ul>")
        elif k == "code": body.append("<pre><code>" + b[1].replace("&", "&amp;").replace("<", "&lt;") + "</code></pre>")
        elif k == "shot": body.append('<div class="one">' + shot_html(b[1:], ids) + "</div>")
        elif k == "pair": body.append('<div class="shots">' + "".join(shot_html(s, ids) for s in b[1]) + "</div>")
    others = "".join(f'<li><a href="{q["file"]}">{q["name"]}</a></li>' for q in PAGES if q is not p)
    ext = "".join(f'<li><a href="{u}">{t}</a></li>' for u, t in p["links"])
    lb = "\n".join(f'<div class="lightbox" id="{i}"><a class="close" href="#main" aria-label="Close">×</a><img src="assets/img/{f}" alt="{a}"></div>' for i, f, a in ids)
    html = HEAD.format(title=p["title"], desc=p["desc"], nav=nav_html()) + f"""
<main id="main">
<div class="hero page">
<div class="wrap hero-text">
<p class="eyebrow">{p["eyebrow"]}</p>
<h1>{p["h1"]}</h1>
<p class="lead">{p["lead"]}</p>
</div>
</div>
<section class="article"><div class="wrap narrow">
{chr(10).join(body)}
<h2>Read more</h2>
<ul class="links">{ext}</ul>
<h3 class="kind">More features</h3>
<ul class="links"><li><a href="features.html">All features</a></li>{others}</ul>
<p><a class="btn primary" href="index.html#download">Download Pairnox</a></p>
</div></section>
</main>
""" + FOOT.format(lightboxes=lb)
    (SITE / p["file"]).write_text(html)

def hub():
    cards = "".join(f'<a class="card link" href="{p["file"]}"><h3>{p["name"]}</h3><p>{p["desc"]}</p></a>' for p in PAGES)
    html = HEAD.format(title="Features: what Pairnox does", desc="The features that set Pairnox apart: plugins in Rhai and WebAssembly, remote files, a viewer for everything and rename and search with a preview.", nav=nav_html("features.html")) + f"""
<main id="main">
<div class="hero page"><div class="wrap hero-text">
<p class="eyebrow">Features</p>
<h1>What makes <span>Pairnox</span> different</h1>
<p class="lead">A twin-pane file manager for the desktop and the terminal, built around the keyboard. These are the parts worth a closer look.</p>
</div></div>
<section><div class="wrap"><div class="grid">{cards}</div>
<p>The complete list is in the <a href="{DOCS}/manual/README.md">manual</a>.</p></div></section>
</main>
""" + FOOT.format(lightboxes="")
    (SITE / "features.html").write_text(html)

if __name__ == "__main__":
    hub()
    for p in PAGES: page(p)
    print("wrote", ", ".join(["features.html"] + [p["file"] for p in PAGES]))
