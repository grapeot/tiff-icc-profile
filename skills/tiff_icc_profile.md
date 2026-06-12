# TIFF ICC Profile Skill

## Purpose

Embed the correct ICC profile tag into untagged DaVinci Resolve TIFF stills so color-managed apps (Photoshop, Photomator, Preview) interpret HDR pixels correctly.

This skill is mainly a **pitfall guide** for a legacy path. In the preferred workflow, Resolve **Deliver** already writes a correct ICC profile and 16-bit TIFF data, so manual tagging should not be needed.

## When This Skill Applies

Use when a user has a Resolve-exported TIFF that looks gray, flat, or color-shifted (often red skin tones) in photo software, and asks to assign, embed, or verify an ICC profile.

Do **not** jump straight to embedding. First inspect the TIFF and classify the export path.

## First Step: Always Inspect

```bash
tiff-icc inspect input.tiff
```

Read these fields in order:

1. `bits_per_sample` — `8 8 8` vs `16 16 16`
2. `has_icc_profile` — `true` or `false`
3. `icc_profile_description` — if present
4. `file_size_bytes` — rough sanity check (16-bit RGB is about 2× an 8-bit file at the same resolution)

Optional cross-check with exiftool:

```bash
exiftool -BitsPerSample -ProfileDescription -ColorPrimaries -TransferCharacteristics input.tiff
```

## Decision Tree

### A. 16-bit TIFF with ICC already embedded

Typical of **Deliver → TIFF** exports.

- Resolve usually embeds a profile such as `Display P3` with **P3 primaries + ST 2084 PQ**.
- **Do not re-assign ICC** unless the user confirms a mismatch with their project Output Color Space.
- Tell the user Deliver is the recommended path and this skill is not needed for tagging.
- Proceed to Photoshop / Photomator / export as-is.

### B. 8-bit TIFF, often without ICC (or wrong ICC)

Typical of **Color → Gallery → Grab Still → Export TIFF**.

- Gallery still export is **8-bit** in practice (~100 MB for ~37 MP RGB vs ~220 MB for 16-bit Deliver).
- Pixels are still encoded for the project output space, but the container loses bit depth and often lacks a usable ICC tag.
- **Warn the user:** Grab Still is fine for quick previews, not for a 16-bit HDR master.
- **Recommend:** re-export via **Deliver** (single frame, In/Out on the same frame, TIFF 16-bit). That export should include ICC automatically.
- If the user still needs a fix on the existing 8-bit file, embed the matching bundled profile (see profile map below).

### C. Untagged TIFF from other tools

If not from Resolve, ask which color space the pixels target, pick the matching bundled profile, embed, verify.

## DaVinci Resolve Workflow Context

Resolve is often used as a photo finishing tool:

- Input: DNG stills or timeline video (Insta360, cinema camera, etc.)
- Grade in Color page
- Export still for Photoshop / Photomator / print

Two export paths behave very differently:

| Path | Bit depth | ICC | Skill needed? |
|------|-----------|-----|---------------|
| **Deliver → TIFF** (In/Out single frame) | 16-bit | Embedded by Resolve | Usually **no** |
| **Gallery → Grab Still → Export** | 8-bit | Missing or wrong | **Yes** (legacy fix) |

### Deliver single-frame export (recommended)

1. Park playhead on the target frame in Edit.
2. Press `I` then `O` on the **same frame** (one-frame In/Out range).
3. Deliver → Format **TIFF** → 16-bit, Data Levels **Full**.
4. Render range: **In/Out Range**.
5. Inspect output — expect `bits_per_sample=16 16 16` and `has_icc_profile=true`.

### Grab Still (legacy / not recommended for masters)

Color → Grab Still → Gallery → Export TIFF. Treat as preview-only unless the user explicitly accepts 8-bit output.

## ICC Profile Map (must match Project Output Color Space)

The embedded ICC tag must match **Project Settings → Color Management → Output Color Space**, not a generic HDR default.

| Resolve Output Color Space | Bundled profile | CLI alias |
|----------------------------|-----------------|-----------|
| **P3-D65 ST.2084** (e.g. 1000 nits) | `assets/profiles/Display-P3-D65-PQ-Display-Full.icc` | `p3-pq` |
| **Rec.2020 ST.2084 / BT.2100 PQ** (cinema / RED-style) | `assets/profiles/BT2100-PQ-Display-Full.icc` | `bt2100-pq` |

Common mistake: tagging **BT.2100 (Rec.2020)** on a **P3-D65 ST.2084** export causes red / sunburn skin tones. These share PQ transfer function but **different primaries**.

If Output is P3-D65 ST.2084, use `p3-pq`. Do not use the BT.2100 default.

Ask the user for Output Color Space when unknown. Do not guess from camera brand alone.

## Embed Workflow (when inspection says it is needed)

From repository root:

```bash
uv venv
source .venv/bin/activate
uv pip install -r requirements.txt
uv pip install -e .
```

Inspect:

```bash
tiff-icc inspect input.tiff
```

Embed P3-D65 PQ (Insta360 / P3 output example):

```bash
tiff-icc input.tiff output.tiff --profile p3-pq
```

Embed BT.2100 PQ (Rec.2020 output example):

```bash
tiff-icc input.tiff output.tiff --profile bt2100-pq
```

Verify:

```bash
tiff-icc inspect output.tiff
```

## Constraints

- Embed tags only. Do not color-convert pixel values unless the user explicitly asks.
- Do not overwrite the input file by default. Write a new output or use `--overwrite` only when asked.
- Do not assume `.drx` sidecars contain the missing ICC profile.
- Do not add private sample media to the project.
- If Deliver already produced a correct 16-bit tagged TIFF, say the skill is unnecessary — that is success.

## Success Criteria

- User understands Deliver vs Grab Still tradeoffs.
- Wrong-profile color casts (especially red skin) are explained and fixed when needed.
- Ideally the user migrates to Deliver and never needs manual ICC embedding again.
