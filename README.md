# nadi-stimuli

Audio files that the Nadi Listen apps can play as test material.
The apps read the files directly from this repository; no sign-in is needed.

## Folders

| Folder | Contents |
|---|---|
| `speech/` | Speech |
| `speech-in-noise/` | Speech in noise |
| `noise/` | Noise |
| `music/` | Music |
| `car-talk/` | Car talk |
| `test-signals/` | Tones and sweeps |

## Rules for adding a file

1. **Licence first.** This repository is public: anyone can download every file.
   Add a file only if we have the right to share it publicly.
2. **Format:** FLAC or WAV, 48 kHz.
3. **Name:** lower case, no spaces, words joined by hyphens, e.g. `pink-noise-60s.flac`.
4. **Size:** under 50 MB per file.
5. **List it** in `manifest.json` with its title, source and licence.
   The apps only show files that are listed there.
6. **Run** `python tools/update_hashes.py` before you commit. It records each file's
   fingerprint (sha256), which the apps use to check that a download arrived intact
   and that a saved copy is still current.
