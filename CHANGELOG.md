# Changelog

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
