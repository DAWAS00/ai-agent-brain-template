---
name: render-review
description: "Review a 3D render or screenshot for realism and say what to fix, ranked, in the words Blender artists use. Use when someone asks why a render looks fake, CG, plastic, flat or too clean, asks for a critique or realism check of a Blender render, a three.js or web 3D screenshot, or a film frame of a 3D place, or wants to know what to improve before export. Checks exposure with a script, runs a 12-point checklist, ties each fault to its physical cause, and says whether the fix survives export to a web page (GLB) or must be baked. Not for 2D graphics, UI screenshots, or mesh topology alone (use a mesh QA skill for that)."
metadata:
  author: the authors of this repository
  version: "1.0.0"
---

# Render review

A review that names what is wrong, shows where, says why it happens in the real world, and gives the fix in Blender, with what that fix costs on the web. The values are working thresholds; where one is a rule of thumb, this file says so.

## 0. Before looking

1. **The target.** An offline film or still (Cycles or EEVEE, everything Blender can do counts) or a web page (only baked images, applied geometry, normals, vertex colours and tone mapping arrive). Ask once if unclear; for a three.js screenshot it is the web.
2. **The project's rules.** Read its `AGENTS.md` or `CLAUDE.md`. In a script-built project the fix goes into the build script, never into the shape by hand.
3. **A reference.** A photo of the same place, angle and light. Without one, say so: every finding about colour and wear is then a judgement, and the review is weaker.

## 1. Measure

```sh
python -I scripts/image_stats.py RENDER.png              # exposure, clipping, contrast, saturation
python -I scripts/image_stats.py --albedo BASECOLOR.png  # a base colour texture against 30-240 sRGB
```

Run it from this skill's folder or pass the full path. It needs numpy and Pillow, and changes nothing. Read its numbers before your eyes: eyes adapt, the numbers do not.

| Reading | Means | Usual cause |
|---|---|---|
| clipped > 2 % outside the sky and the sun | blown highlights | view transform Standard; exposure too high |
| crushed > 5 % | black holes in shadows | no bounce light, no fill, too few diffuse bounces |
| midtone share < 30 % | flat or all-extreme picture | exposure set by eye, not by a grey reference |
| contrast p90/p10 under about 1.5 stops in sunlight | no daylight contrast | light too soft or too much fill; sun and shade should be about 2.5 stops apart |
| saturation mean > 0.45 | toy look | albedo too saturated; real stone and sand are muted |
| albedo outside 30-240 sRGB | colour no material has | painted colour with light in it, or pure black or white |

## 2. Look

Open the image at full size, then crops of the focal point, a far area and the ground line. Then:

- **Squint test:** blur or shrink to about 256 px. Does the main shape still read, and where does the eye go first?
- **Values before colour:** in greyscale, is there a clear light-to-dark structure, with rest areas around one focal cluster?

## 3. The twelve checks

Go through all twelve. For each: pass, fault (with where) or cannot tell.

| # | Check | Ask |
|---|---|---|
| 1 | Reference matching | Does it match the photo in light direction, colour and wear? |
| 2 | Scale and scale cues | Is there a person, step or door to judge size? Do blocks, joints and texture grain have real sizes? |
| 3 | Bevels / edge highlights | Does every hard edge catch a thin highlight? Razor edges are the first CG sign |
| 4 | Exposure and view transform | AgX or Khronos PBR Neutral in Blender, AgX or Neutral tone mapping in three.js; numbers from step 1 |
| 5 | Values / squint | Does the focal point win in greyscale? |
| 6 | Roughness variation | Does any surface reflect with one even sheen? |
| 7 | Tiling / repetition | Is a grid or the same stain repeated at a distance? Identical blocks or seats? |
| 8 | Too clean / storytelling | Is there wear, and is it where real causes act (table below)? |
| 9 | Contact / grounding | Does anything float, show a bright gap under it, or meet the ground in a hard straight line? |
| 10 | Lens and camera | Real focal length (24-35 mm for buildings), eye height 1.5-1.7 m, verticals upright (lens shift), no miniature-like depth of field on a wide view |
| 11 | Atmospheric perspective | Do far things lose contrast and shift toward the sky or dust colour? |
| 12 | Silhouette / read at a distance | Does the outline say what it is, against the sky? |

Values 24-35 mm, 1.5-1.7 m and the 2 % and 5 % thresholds are rules of thumb, not measurements. Say so if a finding rests on one.

## 4. Find the cause

Wear is right only where something caused it. Name the cause with the fault.

| Wear | Cause | Mask in Blender | Wrong when |
|---|---|---|---|
| Rounded, lighter edges | knocks, erosion on convex edges | Pointiness, or Bevel node vs normal, times noise | every edge worn the same |
| Dirt in joints and hollows | dirt settles | inverted Pointiness, short-distance AO | black everywhere like AO |
| Dust and bleaching on tops | settling, sun | normal Z through Map Range, times noise | equally strong on walls |
| Streaks under ledges | rain run-off | noise stretched downward under each ledge | sideways, ignoring the building |
| Splash zone, lower 0.3-1 m | rain splash, rising damp, blown sand | world Z gradient | missing (the cheapest win) |
| Moss, lichen | damp shade | up-facing, low AO, north side, in clumps | lush moss in a desert |
| Dark varnish, soot | exposure, fire | exposure and streak masks, warm brown-black | neutral grey dirt |
| Polished treads | feet | the walked surface, lower roughness | wear in random places |

## 5. Will the fix arrive?

| Survives export as is | Only if baked or applied first | Never reaches the web |
|---|---|---|
| image Base Color, ORM (R occlusion, G roughness, B metallic), Normal; vertex colour as a multiplier; applied Bevel, Displace, Boolean; custom normals; tone mapping and exposure | every procedural node and mask (Noise, Voronoi, Color Ramp, Bump, Pointiness, AO node, Bevel node, Object Info Random): bake to images or vertex colour. Bounced light and AO: bake to a lightmap. Sky: bake to an environment map. Mist: rebuild as fog | shader displacement, adaptive subdivision, subsurface scattering, caustics, light portals, live Geometry Nodes |

For the web, every fix is a bake or an applied modifier. Base Color is sRGB; ORM and Normal are Non-Color. Never bake light into Base Color.

## 6. Report

Lead with one line: the biggest reason it looks fake. Then a table, ranked by realism gained for the effort:

| # | Fault (library term) | Where in the image | Cause | Fix in Blender | Web | Effort |
|---|---|---|---|---|---|---|

- **Web** is one of: arrives, bake first, film only.
- Mark each finding **seen** (it is in the image), **measured** (step 1) or **inferred** (from the cause or a rule of thumb). Never present an inferred one as seen.
- Then what already works, briefly, so it is not undone.
- Then what you could not judge without a reference or another angle.
- At most about eight findings. A long list hides the three that matter.

For an old stone site, check these first, in this order: stone albedo in range with broken-up roughness; sandstone bands continuous across carved rock (world or object coordinates, not per block); tint varying from block to block, column drum to drum and seat to seat; rounded edges with dirt in the joints; splash and sand zone at the foot of walls; haze on long views; warm bounce light from the rock in shadows. Stone colours taken from memory are estimates; say so when a finding rests on them.

## Common mistakes

- Judging colour on a screen without a reference, then calling it a fact.
- Fixing a Blender-only effect (Pointiness, AO node) and expecting it on the web page.
- Asking for more detail when the fault is light or exposure. Light first, then materials, then geometry.
- Reading the Blender preview of a web project as the web page. Its materials can differ; review the page's own screenshot for the web.
