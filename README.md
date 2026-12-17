# Paperback

An Obsidian theme for reading and writing, inspired by Midori notebooks, blue fountain pen ink and Mildliner highlighters.

**Natural White** pairs blue-black type with a warm white page. **Pencil Charcoal** uses soft chalk lettering on graphite. Both use butter yellow for highlights, cornflower blue for tags and selections, and a strip of colour beside each folder.

![Natural White with a project note, folder tabs and properties](output/paperback/community/assets/natural-white.png)

<details>
<summary>See Pencil Charcoal, Graph, Canvas and Bases</summary>

![Pencil Charcoal](output/paperback/community/assets/pencil-charcoal.png)
![Graph](output/paperback/community/assets/graph.png)
![Canvas](output/paperback/community/assets/canvas.png)
![Bases](output/paperback/community/assets/bases.png)

</details>

## Install

1. Download `manifest.json` and `theme.css` from the latest GitHub release. If you're building from source, use the two files at the root of this repository.
2. In your vault's configuration folder, create `themes/Paperback/`. The default path is `.obsidian/themes/Paperback/`.
3. Place both files directly inside `Paperback`. Reopen Obsidian and choose **Settings → Appearance → Themes → Paperback**.

To update, replace both files together. Paperback works without community plugins.

The previews use [Atkinson Hyperlegible](https://www.brailleinstitute.org/freefont/). Paperback looks for the original family, then Atkinson Hyperlegible Next, then the system sans serif. Fonts are optional and downloaded separately. You can also choose your own text and interface fonts in Appearance.

## Make it yours

The optional **Style Settings** plugin adds eight controls under **Paperback**.

| Group | Choices |
| --- | --- |
| Writing | Choose a reading width of 60, 68 or 84 characters, dim peripheral controls while typing, or mark the current line. |
| Filing | Choose accent tabs, coloured text or neutral folders. Keep subfolders neutral or adjust colour intensity. |
| Details | Change desktop spacing or show ribbon bookmarks on pinned tabs. Hover over a ribbon to reveal the pin. |

Turn on **Readable line length** in Appearance to use reading widths. The default is 68ch. Folder colours follow top-level folder order and repeat every eight folders. Reordering folders can change their colours.

## Give a note its own layout

Add a `cssclasses` list to a note's properties. For example, a journal with dotted paper starts like this.

```yaml
---
cssclasses:
  - paperback-journal
  - paperback-dotted
---
```

Choose one layout and optionally one guide. These work without Style Settings.

| Layout | Reading width |
| --- | --- |
| `paperback-journal` | 68ch |
| `paperback-essay` | 64ch with extra line spacing |
| `paperback-manuscript` | 58ch with generous line spacing |
| `paperback-literature` | 80ch with compact properties |
| `paperback-wide` | 96ch for tables and collections |

For guides, use `paperback-ruled`, `paperback-dotted`, `paperback-grid` or `paperback-plain`. Guides are hidden in print.

## Annotate a page

Use `==highlighted text==` for a butter-yellow mark. For a short aside, try a margin callout.

```markdown
> [!margin] Second edition
> Compare the map on the inside cover.
```

Research notes also support `[!source]`, `[!hypothesis]`, `[!method]`, `[!result]` and `[!limitation]`.

### Task marks

Type a symbol between the brackets, as in `- [?] Check the publication date`.

| Mark | Meaning | Mark | Meaning |
| --- | --- | --- | --- |
| `[/]` | In progress | `[-]` | Cancelled |
| `[>]` | Forwarded | `[?]` | Question |
| `[!]` | Important | `[*]` | Favourite |
| `[i]` | Information | `[x]` | Done |

These marks change how a task looks. Obsidian may count any nonblank mark as checked, and clicking a checkbox can replace the symbol. Use `[ ]` for tasks that must count as open.

## Compatibility and development

The previews are browser renderings. Earlier builds were tried in Obsidian on macOS. Native mobile behaviour and the oldest supported installer still need confirmation.

Edit the CSS modules in `src/` and run `python3 scripts/build.py --css-only` from the repository root with Python 3.9 or later. No packages are required. The build regenerates `theme.css`.

[Change history](CHANGELOG.md) · [MIT licence](LICENSE) · Paperback contributors
