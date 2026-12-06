# Changelog

## 4.0.0

The ordinance names and descriptions are now available in every language of SimCity 4. `CAM_Ordinance.dat`, `CAM_Maxis_Ordinance_Overhaul_Mod.dat` and `CAM_Ordinance_Locale_en.dat` are the same as in 3.3.2.

### Added

- **Languages:** one `CAM_Ordinance_Locale_<code>.dat` per language in `a_CAM/CAM Ordinance Locale/`, 35 new files in all. The game shows the text of its own language and falls back to English. Each language uses the Group ID offset of its language ID in the game, so all the files are installed together. See [Languages](README.md#languages).
  - The 16 other languages of the official editions: French, German, Italian, Spanish, Dutch, Danish, Swedish, Norwegian, Finnish, Japanese, Polish, Simplified Chinese, Traditional Chinese, Thai, Korean and Brazilian Portuguese.
  - The other language IDs of the game, for fan translations: Hebrew, Russian, European Portuguese, Hindi, Arabic, Bulgarian, Cyrillic (Russian text), Ukrainian, Czech, Greek, Hungarian, Icelandic, Romanian, Latin, Slovak, Albanian, Turkish, Tagalog and Vietnamese.
  - US and UK English and the regional variants (Swiss, Canadian and Belgian French, Swiss German, Swiss Italian, Belgian Dutch, Mexican Spanish) keep the English text.
- The Simplified Chinese text is a translation by Frenda and Traditional Chinese is converted from it. The other languages are machine translations with the same numbers as the English text; corrections by native speakers are welcome.

### Fixed

- **Build script:** `tools/build_dat.py` read the `ParentCohort` key of text exemplars as Type, Group, Instance, but the text format lists it as Group, Instance, Type. No exemplar or cohort of the mod uses a parent cohort, so the built files are unchanged.

## 3.3.2

No change to the mod's files: the `.dat` files are the same as in 3.3.1.

### Changed

- The sc4pac workflow pins every action to a full commit SHA, including the ones the sc4pac release action calls inside, as the organization requires. Releases now update the [sc4pac](https://memo33.github.io/sc4pac/) package automatically.

## 3.3.1

Data fixes found by the [data check](https://camteam.github.io/docs/tech-specs/ordinances/data-check/) of 3.3.0.

### Fixed

- **Youth Curfew Act:** Flammability Effect was `110`, which multiplied flammability by 110. It is now `1.1` (+10%), as the description says.
- **Clean Air and Water Act:** Retractment Income was `+350`, so repealing the ordinance paid the city 350 simoleons. It is now `-350`, a repeal cost like the other ordinances.
- **Descriptions:** the in-game descriptions now show the values the game uses:
  - the enactment and repeal costs of every ordinance (they all read 10 or 20 simoleons);
  - Youth Curfew: crime 0.35 (-65%), mayor rating -20, Health Capacity Effect instead of Health Quotient Boost Effect, flammability 1.1;
  - Automobile Emission Reduction Act: traffic air pollution 0.9 (-10%);
  - Carpool Incentive: R$$ travel strategy +15 for mass transit;
  - Tire Recycling: monthly cost 20 + 0.001 per person;
  - Community CPR Training: monthly cost and effects (they were missing);
  - Junior Sports: School EQ Boost Effect 103 (+3%);
  - Water Conservation: typo "Effetcs".

### Changed

- The Exemplar Patch dependency is now the [Resource Loading Hooks DLL](https://github.com/0xC0000054/sc4-resource-loading-hooks) instead of the Submenus DLL.
- The readme in the archive now opens the [online documentation](https://camteam.github.io/docs/feature-guides/ordinances/); the Word readme in `~Documents` is removed. The mod is released under the LGPL-2.1.
- The source is kept as text on GitHub, and releases are built and attested by GitHub Actions.

## 3.3.0

First version imported into this repository, identical in content to the released `Colossus Addon Mod - Ordinances (V 3.3)` archive.
