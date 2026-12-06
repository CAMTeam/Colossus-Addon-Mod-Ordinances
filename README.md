<div align="center">

# Colossus Addon Mod — Ordinances

**Readable source of the Colossus Addon Mod (CAM) Ordinances package for SimCity 4**

[![License: LGPL v2.1](https://img.shields.io/badge/License-LGPL_v2.1-blue.svg)](LICENSE)
[![Game: SimCity 4](https://img.shields.io/badge/Game-SimCity%204-orange.svg)](#requirements)
[![Version: 1.1.641](https://img.shields.io/badge/SC4-1.1.641%20(digital)-green.svg)](#requirements)
[![Release](https://img.shields.io/github/v/release/CAMTeam/Colossus-Addon-Mod-Ordinances?label=Release)](../../releases/latest)
[![Build](https://github.com/CAMTeam/Colossus-Addon-Mod-Ordinances/actions/workflows/build.yml/badge.svg)](../../actions/workflows/build.yml)

</div>

---

## Table of contents

- [About](#about)
- [Packages](#packages)
- [Ordinances](#ordinances)
- [Repository structure](#repository-structure)
- [File format](#file-format)
- [Building the .dat files](#building-the-dat-files)
- [Releases](#releases)
- [Changelog](CHANGELOG.md)
- [Requirements](#requirements)
- [Installation](#installation)
- [Contributing](#contributing)
- [Credits](#credits)
- [License](#license)

## About

**Colossus Addon Mod – Ordinances** is the essential mod that enhances the original SimCity 4 ordinances and expands them with new ones. It is a dependency for CAM players, but it can also be used by SPAM and pure vanilla players to enhance their gameplay.

The mod changes the Maxis ordinances by introducing new effects and revising the existing ones, giving ordinances a more influential role in the growth of the city. It also adds new ordinances that let you steer development through the ordinances you choose: some promote urban development, others earn you money at the expense of influence.

The player and modder documentation is online at **[camteam.github.io](https://camteam.github.io/docs/feature-guides/ordinances/)**; the readme in the release archive opens it.

This repository stores the content of the mod's `.dat` files as **plain text**, so every change can be reviewed, compared and tracked with Git instead of being hidden inside a binary package. The release archive is built automatically from these sources.

## Packages

The mod is made of three `.dat` files and one locale `.dat` per language, all installed together:

| Package | `.dat` file | Entries | Description |
|---|---|:---:|---|
| [CAM Ordinance](CAM_Ordinance) | `CAM_Ordinance.dat` | 20 | New CAM ordinances and the Exemplar Patch cohorts that apply the CAM effects to the Maxis ordinances. |
| [Maxis Ordinance Overhaul](CAM_Maxis_Ordinance_Overhaul_Mod) | `CAM_Maxis_Ordinance_Overhaul_Mod.dat` | 19 | Revised Maxis ordinance exemplars (costs, income, availability and effects), based on the Ordinance Overhaul Mod. |
| [CAM Ordinance Locale](CAM%20Ordinance%20Locale) | `CAM Ordinance Locale/CAM_Ordinance_Locale_<code>.dat` | 40 each | Names and descriptions of every ordinance, with the updated costs and effects, in every language of the game (see [Languages](#languages)). |

## Ordinances

| Ordinance | Type | Changed by |
|---|---|---|
| Paying Parking | **New** – income ordinance | `CAM_Ordinance.dat` |
| Car Smogging · Carpool Incentive · Clean Air · CPR Training · Free Clinics · Junior Sports · Landfill Gas Recovery · Neighborhood Watch · Nuclear Free Zone · Paper Reduction · Power Conservation · Pro-reading Campaign · Shuttle Service · Smoke Detectors · Tire Recycling · Tourist Promotion · Trash Presorting · Water Conservation · Youth Curfew | Maxis – revised | `CAM_Maxis_Ordinance_Overhaul_Mod.dat` + Exemplar Patch in `CAM_Ordinance.dat` |

## Repository structure

Each `.dat` file is stored as a folder with the same name, with one subfolder per entry type. [`package/`](package) holds the files shipped as-is in the release archive, and [`tools/`](tools) contains the build script.

```text
.
├── CAM_Ordinance/                         → a_CAM/CAM_Ordinance.dat
│   ├── Cohort/                              Exemplar Patch cohorts
│   └── Exemplar/                            new ordinances
├── CAM_Maxis_Ordinance_Overhaul_Mod/      → a_CAM/CAM_Maxis_Ordinance_Overhaul_Mod.dat
│   └── Exemplar/
├── CAM Ordinance Locale/
│   ├── CAM_Ordinance_Locale_en/           → a_CAM/CAM Ordinance Locale/CAM_Ordinance_Locale_en.dat
│   │   └── LTEXT/                           default text (English)
│   └── CAM_Ordinance_Locale_<code>/       → a_CAM/CAM Ordinance Locale/CAM_Ordinance_Locale_<code>.dat
│       └── LTEXT/                           one folder per language
├── package/                               → copied unchanged into the release archive
│   └── readme_Colossus_Addon_Mod_Ordinances.html   opens the online documentation
├── tools/
│   ├── build_dat.py                       builds the .dat files
│   └── make_package.py                    assembles the release folder
├── VERSION                                release version (MAJOR.MINOR.PATCH)
└── .github/
    ├── workflows/                         build, release and sc4pac workflows
    └── dependabot.yml
```

Entry files are named `<Name> (0xGROUP-0xINSTANCE).txt`. Exemplar Patch cohorts have no name of their own, so they are named after the ordinance they patch (for example `Patch - Clean Air (0xB03697D1-0x31E92C55).txt`).

## File format

### Exemplars and cohorts

Exemplars and cohorts are stored as SC4 **text exemplars** (`EQZT1###` / `CQZT1###`), the format used by Reader and iLive's Reader:

```text
EQZT1###
ParentCohort=Key:{0x00000000,0x00000000,0x00000000}
PropCount=0x00000010
0x00000010:{"Exemplar Type"}=Uint32:0:{0x0000000E}
0x00000020:{"Exemplar Name"}=String:1:{"Ordinance - Paying Parking"}
0x28EBBC36:{"Monthly Chance"}=Float32:0:{0.005}
0x28EBBC3C:{"Income Ordinance"}=Bool:0:{True}
0x6A416B21:{"Name Key"}=Uint32:3:{0x2026960B,0x6A231EAA,0x119E3854}
```

The `ParentCohort` key is written in **Group, Instance, Type** order (as in Reader and other SC4 tools), not the usual Type, Group, Instance; `tools/build_dat.py` reorders it to Type, Group, Instance when writing the binary header.

Each property line follows the pattern `0xPROPERTYID:{"Name"}=Type:Reps:{values}`, where `Reps` is `0` for a single value and the number of values for a list.

- Property names come from [New_Properties.xml-patches](https://github.com/UlisseWolf/New_Properties.xml-patches).
- All values are written losslessly: converting a text file back to binary gives exactly the original entry, byte for byte.

### Exemplar Patch

The cohorts in `CAM_Ordinance/Cohort` use the **Exemplar Patch Targets** property (`0x0062E78A`) to list the Group/Instance pairs of the ordinance exemplars they modify. At load time the [Resource Loading Hooks DLL](https://github.com/0xC0000054/sc4-resource-loading-hooks) merges their properties into the target exemplars, so the CAM effects are applied without replacing the whole ordinance.

### LTEXT

LTEXT entries (localized strings) are stored as UTF-8 text. Some descriptions use Windows (CRLF) line breaks, which are part of the game data: [`.gitattributes`](.gitattributes) disables line-ending conversion so they are preserved exactly.

#### Languages

SC4 picks the LTEXT for the game's language by adding a language offset to the Group ID of the pointer; the Instance ID stays the same. If there is no LTEXT at the offset of the game's language, it uses the one at offset `0x00`. The exemplars point to Group `0x6A231EAA`, so every language has its own TGIs and all the locale `.dat` files are installed together.

The offsets are the language IDs of the game: `SimCity 4.exe` (1.1.641) maps each ID to its name, language code and locale folder (for example `0x11` Simplified Chinese, `zh`, `SChinese`), and they match the table documented on [SC4 Devotion](https://www.sc4devotion.com/forums/index.php?topic=532.0) and used by [SC4LTEXTT](https://github.com/noah-severyn/SC4LTEXTT). The game knows 44 IDs; the mod covers all of them except the regional variants, which fall back to the default English text:

| Language | Offset | Group | Folder |
|---|:---:|---|---|
| Default (English) | `0x00` | `0x6A231EAA` | `CAM_Ordinance_Locale_en` |
| French | `0x03` | `0x6A231EAD` | `CAM_Ordinance_Locale_fr` |
| German | `0x04` | `0x6A231EAE` | `CAM_Ordinance_Locale_de` |
| Italian | `0x05` | `0x6A231EAF` | `CAM_Ordinance_Locale_it` |
| Spanish | `0x06` | `0x6A231EB0` | `CAM_Ordinance_Locale_es` |
| Dutch | `0x07` | `0x6A231EB1` | `CAM_Ordinance_Locale_nl` |
| Danish | `0x08` | `0x6A231EB2` | `CAM_Ordinance_Locale_da` |
| Swedish | `0x09` | `0x6A231EB3` | `CAM_Ordinance_Locale_sv` |
| Norwegian | `0x0A` | `0x6A231EB4` | `CAM_Ordinance_Locale_no` |
| Finnish | `0x0B` | `0x6A231EB5` | `CAM_Ordinance_Locale_fi` |
| Hebrew | `0x0C` | `0x6A231EB6` | `CAM_Ordinance_Locale_he` |
| Russian | `0x0D` | `0x6A231EB7` | `CAM_Ordinance_Locale_ru` |
| European Portuguese | `0x0E` | `0x6A231EB8` | `CAM_Ordinance_Locale_pt-PT` |
| Japanese | `0x0F` | `0x6A231EB9` | `CAM_Ordinance_Locale_ja` |
| Polish | `0x10` | `0x6A231EBA` | `CAM_Ordinance_Locale_pl` |
| Simplified Chinese | `0x11` | `0x6A231EBB` | `CAM_Ordinance_Locale_zh-CN` |
| Traditional Chinese | `0x12` | `0x6A231EBC` | `CAM_Ordinance_Locale_zh-TW` |
| Thai | `0x13` | `0x6A231EBD` | `CAM_Ordinance_Locale_th` |
| Korean | `0x14` | `0x6A231EBE` | `CAM_Ordinance_Locale_ko` |
| Hindi | `0x15` | `0x6A231EBF` | `CAM_Ordinance_Locale_hi` |
| Arabic | `0x16` | `0x6A231EC0` | `CAM_Ordinance_Locale_ar` |
| Bulgarian | `0x17` | `0x6A231EC1` | `CAM_Ordinance_Locale_bg` |
| Cyrillic | `0x18` | `0x6A231EC2` | `CAM_Ordinance_Locale_cyrillic` |
| Ukrainian | `0x19` | `0x6A231EC3` | `CAM_Ordinance_Locale_uk` |
| Czech | `0x1A` | `0x6A231EC4` | `CAM_Ordinance_Locale_cs` |
| Greek | `0x1B` | `0x6A231EC5` | `CAM_Ordinance_Locale_el` |
| Hungarian | `0x1C` | `0x6A231EC6` | `CAM_Ordinance_Locale_hu` |
| Icelandic | `0x1D` | `0x6A231EC7` | `CAM_Ordinance_Locale_is` |
| Romanian | `0x1E` | `0x6A231EC8` | `CAM_Ordinance_Locale_ro` |
| Latin | `0x1F` | `0x6A231EC9` | `CAM_Ordinance_Locale_la` |
| Slovak | `0x20` | `0x6A231ECA` | `CAM_Ordinance_Locale_sk` |
| Albanian | `0x21` | `0x6A231ECB` | `CAM_Ordinance_Locale_sq` |
| Turkish | `0x22` | `0x6A231ECC` | `CAM_Ordinance_Locale_tr` |
| Brazilian Portuguese | `0x23` | `0x6A231ECD` | `CAM_Ordinance_Locale_pt-BR` |
| Tagalog | `0x2B` | `0x6A231ED5` | `CAM_Ordinance_Locale_tl` |
| Vietnamese | `0x2C` | `0x6A231ED6` | `CAM_Ordinance_Locale_vi` |

Not translated (default English text): US and UK English (`0x01`, `0x02`) and the regional variants Swiss, Canadian and Belgian French, Swiss German, Swiss Italian, Belgian Dutch and Mexican Spanish (`0x24`–`0x2A`).

- Only 18 of these languages had an official edition of the game (English, UK English, French, German, Italian, Spanish, Dutch, Danish, Swedish, Norwegian, Finnish, Japanese, Polish, Simplified and Traditional Chinese, Thai, Korean, Brazilian Portuguese). The others are shown only by a game set to that language ID, with a `SimCityLocale.dat` in the matching folder (as in fan translations).
- `0x18` "Cyrillic" has the language code `ru` in the game, so it uses the Russian text.
- Hebrew and Arabic are written right to left and Hindi needs complex text shaping: the game's text renderer may not display them correctly.
- The Simplified Chinese text is a translation by a contributor; Traditional Chinese is converted from it. The other languages are machine translations made from the English text, with the same numbers and layout: corrections by native speakers are welcome.

### TGI files

Next to every entry there is a `.TGI` file with three lines: the **Type**, **Group** and **Instance** IDs of the entry inside the `.dat` package.

```text
05342861
B03697D1
31E92C55
```

## Building the .dat files

### With the build script (recommended)

The [`tools/build_dat.py`](tools/build_dat.py) script assembles the `.dat` packages from the text sources. It needs only **Python 3.8+** and no extra modules.

```bash
# Build every .dat into ./build
python tools/build_dat.py

# Build a single .dat
python tools/build_dat.py "CAM_Ordinance"

# Build a single .dat to a custom path
python tools/build_dat.py "CAM_Ordinance" -o "out/CAM_Ordinance.dat"
```

The output goes to `build/a_CAM/`, the same layout as the release archive, so the `a_CAM` folder can be copied straight into the Plugins folder:

```text
build/a_CAM/
├── CAM Ordinance Locale/CAM_Ordinance_Locale_<code>.dat   (one per language)
├── CAM_Maxis_Ordinance_Overhaul_Mod.dat
└── CAM_Ordinance.dat
```

To assemble the complete release folder (`a_CAM` plus the files of `package/`) in `release-package/`, run:

```bash
python tools/make_package.py
```

The script checks every file while building: a malformed line, a wrong `PropCount`, a value count that does not match `Reps` or a duplicate TGI stops the build with the file name and line number. Packages built from the unmodified sources contain exactly the same entries as the released `.dat` files.

### Manually with Reader

1. Open **Reader** (or **iLive's Reader**) and create a new, empty file.
2. Right-click in the entry list and choose **Import File**.
3. Select an entry `.txt` file and give it the Type, Group and Instance listed in the matching `.TGI` file.
4. Repeat for every entry in the `.dat` folder.
5. Save the package with the original `.dat` name.

## Releases

The workflows in `.github/workflows` run only for the `master` branch:

- `build.yml` builds the `.dat` files and the release folder with `tools/make_package.py` on every push to `master`
  and every pull request into `master`, and keeps the folder as a workflow artifact. Work on `staging` is built when
  it is merged or proposed into `master`.
- `release.yml` runs for a `vMAJOR.MINOR.PATCH` tag (or `v3.4.0-rc.1` for a prerelease). It refuses tags on commits
  that are not in `master`, tags that do not match the [`VERSION`](VERSION) file and a release readme that does not
  show the same version. Then the reusable workflow of [sc4-dll-actions](https://github.com/memo33/sc4-dll-actions)
  builds `Colossus_Addon_Mod_-_Ordinances_V_<version>.zip`, with the same layout as the hand-made archives
  (`Colossus Addon Mod - Ordinances (V <version>)/` with `a_CAM/` and the readme), attests the zip and
  the `.dat` files, and leaves them in a draft release. A `.0` patch is left out of the names: `3.3.0` gives `V 3.3`.

To release, bump `VERSION` and the version in `package/readme_Colossus_Addon_Mod_Ordinances.html`, merge `staging`
into `master`, then tag the merge commit and push the tag:

```sh
git checkout master && git merge staging && git push origin master
git tag v3.3.2 && git push origin v3.3.2
```

Anyone can check a download:

```sh
gh attestation verify Colossus_Addon_Mod_-_Ordinances_V_3.3.2.zip --repo CAMTeam/Colossus-Addon-Mod-Ordinances \
  --deny-self-hosted-runners --signer-repo memo33/sc4-dll-actions \
  --signer-digest c7aa3d2d748a9bd52a573a79f1f6ba78dde6f25f
```

Publishing the draft starts `sc4pac.yml`, which updates the package in an
[sc4pac](https://memo33.github.io/sc4pac/) channel with
[sc4pac-release-action](https://github.com/caspervg/sc4pac-release-action). It skips prereleases and is off until:

1. a fork of the channel exists (default `sebamarynissen/simtropolis-channel`),
2. the environment `sc4pac` (tags `v*` only) has the secret `SC4PAC_FORK_TOKEN`, a fine-grained token with
   *Contents: Read and write* on that fork,
3. the repository variable `SC4PAC_ASSET_ID` names the release zip's asset in the channel (`SC4PAC_CHANNEL` for
   another channel).

Dependabot proposes updates of the actions to `master` once a month.

## Requirements

> [!WARNING]
> From version 2.5 onward, Colossus Addon Mod works **only with the digital version (1.1.641) of SimCity 4** on Microsoft Windows and Linux. On other systems the mod may malfunction and no support is provided.

| Dependency | Purpose |
|---|---|
| [Custom Ordinance Exemplar Host DLL](https://community.simtropolis.com/files/file/36860-custom-ordinance-exemplar-host-dll/) | Required for the new ordinances to work |
| [Resource Loading Hooks DLL](https://github.com/0xC0000054/sc4-resource-loading-hooks) | Required to run Exemplar Patch |

No other dependencies are required.

## Installation

1. Download the latest archive from [Releases](../../releases/latest), or build the files with `python tools/make_package.py` (see [Building the .dat files](#building-the-dat-files)).
2. Extract (or copy) the `a_CAM` folder into `Documents\SimCity 4\Plugins\140-ordinances` (or the equivalent folder if you use a custom Plugins location).
3. Remove any previous version of the mod from your plugins. Using [SC4 Cleanitol](https://community.simtropolis.com/files/file/35790-sc4-cleanitol/) is highly recommended.

## Contributing

Bug reports and suggestions are welcome through [Issues](../../issues). For changes:

1. Fork the repository and create a branch from `staging`.
2. Edit the text exemplars, keeping the `EQZT1###` / `CQZT1###` format and the matching `.TGI` files. If you change costs or effects, update the matching LTEXT descriptions too.
3. Run `python tools/build_dat.py` to make sure everything still builds, and test the result in game.
4. Open a pull request against `staging` that describes what changes in the game and why.

## Credits

Colossus Addon Mod is developed by the **CAM Team**. The following SimCity 4 community members contributed models, textures and modding support:

Ulisse Wolf · Tyberius06 · Cyclone Boom · CorinaMarie · InvisiChem · Indisguise · BarbyW · Wouanagaine · JMyers2043 · Shoreman905 · Rayden · MAS71 · Jplumbley · Andreas · Callagrafx · Tropod · RippleJet · Tag one · Memo33 · Dragonsteincole · xBlaze89x · paeng · Pegasus

Special thanks to **MasterDwaine**, original author of the Ordinance Overhaul Mod.

Package assembled by **Ulisse Wolf**. Special thanks to the staff of SC4Evermore, Simtropolis and SC4 Devotion, to the SimCity 4 community and to Maxis.

## License

This project is licensed under the **GNU Lesser General Public License v2.1** — see the [LICENSE](LICENSE) file for details.

SimCity 4 is a trademark of Electronic Arts Inc. This project is not affiliated with or endorsed by Electronic Arts or Maxis.
