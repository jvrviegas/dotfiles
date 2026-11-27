# Dotfiles

Cross-platform dotfiles organized as shared home configuration plus explicit deployment profiles.

## Install

```bash
./install --profile macos
./install --profile fedora-gnome
./install --profile omarchy
```

Install only one phase when needed:

```bash
./install --profile omarchy --config-only
./install --profile omarchy --packages-only
```

Legacy entry points remain as thin wrappers:

```bash
./install.sh       # macos
./fedora.sh        # fedora-gnome
./omarchy.sh       # omarchy
```

## Fedora runtimes

Fedora uses mise for Node LTS, Bun, Lua 5.4, and pnpm. Defaults live in
`profiles/fedora-gnome/home/.config/mise/config.toml`; project `mise.toml` files
can override them. LuaJIT and LuaRocks remain Fedora packages.

To migrate an existing Fedora setup, run:

```bash
./install --profile fedora-gnome
exec zsh
mise ls
```

The package phase installs mise and deploys its runtime configuration before
installing the runtimes and global npm helpers. The config phase enables mise
in zsh instead of nvm/asdf. Old `~/.nvm`, `~/.asdf`, and `~/.bun` directories
are left untouched for rollback. Reinstall any additional global npm packages
you need using the mise-managed Node. Fedora LuaRocks still targets its distro
Lua; it is not automatically configured for mise's Lua.

Run migration checks with `bash tests/fedora-runtimes.sh`.

## macOS theme

The macOS profile defaults to [Golden Gate After Dark](profiles/macos/GOLDEN-GATE-AFTER-DARK.md),
including terminal, Neovim, prompt and Herdr palettes. Obsidian Glass variants
remain available through `theme-switch`. Linux profiles are unchanged.

## Claude Code mods

`claude-mods/` is a local plugin marketplace, deployed to `~/.claude/mods` by every
profile. `issue-row` shows the Linear issue for the current branch above the prompt,
with its PR and CI state. Install it once per machine, after the config phase:

```bash
claude plugin marketplace add ~/.claude/mods
claude plugin install issue-row@dotfiles-mods
```

It reads issues through the claude.ai Linear connector, so allow that tool in
`~/.claude/settings.json` (`permissions.allow`): `mcp__claude_ai_Linear__get_issue`.
After editing a mod, rerun the config phase and `/reload-plugins`. Run its tests with
`claude plugin test claude-mods/issue-row`.

## Herdr app

The macOS profile deploys the Herdr desktop app's settings, keys, themes,
backgrounds, layouts, and custom mods to `~/.config/herdr-app`. The app reloads
them live, with no restart needed. App-managed mods, generated SDK files,
backups, caches, and session state are not tracked.

All `theme-switch` palettes have a matching desktop theme. Select one with
`herdr-app do app.theme '{"name":"<theme>"}'`. Themed layouts set their own palette.

| Key | Mod | What it does |
|---|---|---|
| ctrl+f | `projects` | Search folders under `~/Projects` and Git repos in `$HOME`, then go to or create that folder's space |
| ctrl+b w | `space-picker` | Search your spaces and go to one |

Layouts include Office, Glass, World of Codecraft, the standard Main,
Terminals and Win98 layouts, and the themed layouts below.
Switch to one with cmd+shift+l or
`herdr-app do layout.switch '{"name":"<layout>"}'`:

| Layout | Theme | Agents panel | Claude Code is |
|---|---|---|---|
| `death-star` | `darth-vader` | Imperial Fleet | a Star Destroyer |
| `the-witcher` | `the-witcher` | Notice Board | a Wolf School medallion |
| `hallownest` | `hollow-knight` | Hunter's Journal | the Knight |
| `horseshoe-overlook` | `red-dead-redemption-2` | The Gang | the Gunslinger |
| `the-mandalorian` | `the-mandalorian` | Bounty Board | Din Djarin |
| `longship-armory` | `viking` | Longship Armory | Mjölnir |

Use `theme-switch viking` for the shell palette and switch to `longship-armory`
in Herdr for the matching layout. Omarchy users can use `omarchy theme set viking`.
See the [Viking palette and roster preview](previews/viking.png).

The agents panel is one mod, `agent-roster`, with a pack per layout in `packs.js`
(words, fonts, characters). Its pixel-art SVGs live in `art/<pack>/`, with separate
status overlays. Most packs use a 16×12 grid and can be regenerated with
`tools/draw-imperial.py` or `tools/draw-packs.py`. Viking uses detailed 32×32
source art fitted into the same roster slot. Witcher's five school medallions use
hand-authored, straight-on 64×48 pixel art, fitted into the same slot. All five
share Wolf's frontal viewpoint. `witcher-frontal` is the
pack/art namespace (separate from the `the-witcher` desktop theme).
Silhouettes, metal facets, mouths, fangs and eye clusters are authored in
`tools/witcher_art.py`; photos are visual references only, never sampled or
filtered into sprites. Regenerate SVGs offline with `tools/draw-packs.py`
(Python standard library only). Photo credits live in
`tools/witcher_sources/references.json`.
Wolf/Cat reference official CDPR replicas; Griffin/Viper/Bear reference third-party
replicas. Viper uses the pictured open-jaw design, not Letho's twin-serpent variant.
These are adaptations of particular replicas, not exact in-game assets.
See the [Witcher medallion preview](previews/witcher.png): rows are Wolf, Cat,
Griffin, Viper and Bear; columns are working, blocked, done and idle.
Its eyes pulse while hunting; the medallion trembles subtly.
The desktop palette uses cold steel, amber focus and muted potion-green success,
with darker terminal surfaces for readability. Shell palettes are unchanged.
Run its asset-regeneration, status-mask and contrast checks with
`python3 profiles/macos/tests/test_witcher_roster.py`.

The app writes `jsconfig.json` and `gpui-kit.d.ts` into each mod folder, so they
are not tracked. Check a mod after editing it with
`herdr-app check ~/.config/herdr-app/mods/<name>`.

## Layout

```text
home/common/                 Shared files, mirroring paths below $HOME
profiles/macos/              macOS home overlay, packages, and system settings
profiles/fedora-gnome/       Fedora GNOME overlay, packages, and desktop setup
profiles/omarchy/            Omarchy overlay, packages, and safe configuration
claude-mods/                 Claude Code mods marketplace, deployed to ~/.claude/mods
lib/deploy.sh                Shared backup and deployment module
install                      Unified installer interface
```

Profile `home/` directories mirror their destination. For example:

```text
profiles/omarchy/home/.config/hypr/input.lua
                           → ~/.config/hypr/input.lua
```

Replaced files are backed up under:

```text
~/.local/state/dotfiles-backups/<profile>-<timestamp>/
```

The retired generic Arch/Hyprland profile is intentionally unsupported. Use the `omarchy` profile for an Omarchy installation.
