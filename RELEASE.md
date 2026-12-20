# NX2-SpaceRangersHD 0.5

Play Space Rangers HD: A War Apart on Switch 2 with an ARM64 homebrew build that includes the campaign and MatrixGame planetary battles.

**Download `NX2-SpaceRangersHD-v0.5.zip` from the release assets.** You need a Switch 2 homebrew environment that supports libounce and your own Steam installation of app 214730, build 20648864. The ZIP contains the NRO and setup tools. It does not contain Steam game data.

[Installation and controls](https://github.com/byizmysh/NX2-SpaceRangersHD/blob/v0.5/README.md) · [Build guide](https://github.com/byizmysh/NX2-SpaceRangersHD/blob/v0.5/BUILD.md) · [Authors and libraries](https://github.com/byizmysh/NX2-SpaceRangersHD/blob/v0.5/README.md#authors-and-libraries)

## Included in 0.5

- One NRO with Sokol GLES3, OunceVK and MatrixGame. SDL2 handles the window, audio and input.
- Read-only access to installed game archives. MatrixGame opens the robot archive directly and records the first rendered frame in the log.
- Save protection during slot replacement. If renaming fails, the game tries a verified copy. Russian save titles remain visible in game while new manual saves use transliterated filenames.
- English documentation and setup messages. The installer checks the application and 36 Steam files by SHA-256.
- The homebrew menu now displays **NX2-SpaceRangersHD** and version **0.5**.

## Upgrading

Back up `switch/SpaceRangersHD/user/` and the old NRO. If your Steam files already match the supported build, replace only `switch/SpaceRangersHD/SpaceRangersHD.nro`. Keep the existing folder name and your profile.

## Testing and limitations

A previous console build started a campaign and displayed the training battle's first frame after about six seconds. The revised save code passed desktop tests for manual saves, loading, repeated quick saves, rename failures and insufficient space. Check a new save slot on your console before continuing an important campaign. Long sessions, sleep and resume, docked play, audio output and the Joy-Con 2 mouse sensor still need broader device testing.
