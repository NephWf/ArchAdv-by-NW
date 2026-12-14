# Archaeology Advancements (ArchAdv by NW)

A Fabric mod for Minecraft 26.4 that adds an **Archaeology** advancement tab: one advancement for every rare archaeology item, grouped by the structure it comes from, plus a final "collect all".

- **Trail Ruins:** Relic music disc, 4 armor trim templates (Wayfinder, Shaper, Raiser, Host), 7 pottery sherds.
- **Cold Ocean Ruins:** 4 pottery sherds.
- **Warm Ocean Ruins:** 3 pottery sherds and the Sniffer Egg.
- **Desert Pyramid:** 4 pottery sherds.
- **Desert Well:** 2 pottery sherds.
- English and Russian translations.

Advancements are data-driven, so the mod works in singleplayer and on servers that have it installed.

**Requirements:** Minecraft 26.4, Fabric Loader 0.19.5+, Java 25.

## Building

```
./gradlew build
```
The jar is written to `build/libs/`.

`gen.py` regenerates the advancement and language JSON files.

## License

GPL-3.0-or-later. See [LICENSE](LICENSE).
