<p align="center"><img src="assets/icon.png" width="128" alt="Bubie Pack"></p>

# Bubie Pack - Tech, Magic & Robot Helpers

A tech and magic kitchen-sink modpack for **Minecraft 1.21.1 / NeoForge 21.1.265**, made to play with friends.

- Create, Mekanism, Applied Energistics 2, Ars Nouveau, Mystical Agriculture, Apotheosis and more than 200 mods.
- All the Ores ores in smaller veins, with no Mekanism duplicates.
- Bigger and more frequent villages (ChoiceTheorem's Overhauled Village), **Terralith** biomes, vanilla structures redesigned by YUNG's, and bosses from **L_Ender's Cataclysm**.
- 276 quests across 22 chapters (6 groups), in English and Portuguese.
- Mods made for the pack: Voltaic Dynamics (FE-based tech), Base Blueprint (builds your base in one go), Bubie (a little helper robot), Just Reactors (multiblock reactors and turbines) and Skuld (CS2-style console).
- Flux Networks without wireless jetpack charging.

The change history is in [CHANGELOG.md](CHANGELOG.md).

## Install

Download the pack through the **CurseForge App**. For a server, use the **Server Pack** from the project's Files tab (see `server/LEIA-ME_README.txt`).

## Layout

| Folder | What's in it |
|---|---|
| `pack/` | `manifest.json` (CurseForge mod list), `overrides/` (configs, KubeJS, quests) and the icon |
| `server/` | Server start scripts and the list of client-only mods |
| `tools/gen_quests.py` | Generates the FTB Quests quests and their pt_br and en_us text |
| `tools/build.sh` | Builds the zips in `dist/` |
| `.github/workflows/release.yml` | Publishes to CurseForge and GitHub when the version changes |

## Building the zips

Needs bash and Python 3.8+. On Windows, use Git Bash and install Python with `winget install Python.Python.3.12`.
The scripts find `python3`, `python` or `py` on their own. Publishing from your PC also needs `jq` and `gh`.

```bash
# Quests (after editing tools/gen_quests.py)
rm -rf pack/overrides/config/ftbquests
python tools/gen_quests.py pack/overrides/config/ftbquests

# Pack for the CurseForge App
tools/build.sh

# Pack + server pack (downloads the mods from CurseForge)
tools/build.sh --server
```

## Publishing a version

The `.github/workflows/release.yml` workflow publishes on its own when the version in `pack/manifest.json` changes:

1. Write the `## <version>` section in `CHANGELOG.md`. For English CurseForge notes, create `release-notes/<version>.md`.
2. Change `"version"` in `pack/manifest.json`.
3. `git push`.

It builds both zips, uploads the pack to CurseForge (with the server pack as an additional file) and creates the tag and the GitHub Release.
It needs the `CURSEFORGE_TOKEN` secret. The `CF_RELEASE_TYPE` variable (`alpha`, `beta` or `release`) sets the release type; the default is `beta`.

When you add a mod, `tools/build.sh --server` updates `pack/mod-files.json` (each file's name). Commit that file along with it.

## License

[MIT](LICENSE) for the contents of this repository: quests, scripts, configs and tools.
The mods belong to their authors and follow their own licenses. The repository only keeps the mod list, and no mod jar is committed.
