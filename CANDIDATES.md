# Candidates — One Image: A Friendly Robot Trying to Bake Bread

Slug: `u-bryanphan-one-image-a-friendly-robot-trying-to-bake-8cfae706`
($2.03, paid 10, deadline Dec 28 16:10 WIB). Fee verified FREE:
`makefun fee show` -> HTTP 404 `no_entry_fee`, free to enter.
Gate: one image to `/output/entry.png`, whole PNG/JPEG, exactly
1024x1024, at most 1 MiB. Judge order: C1 on-subject (tiny earnest
flour-dusted kitchen robot proudly holding a hilariously lopsided
sourdough); C2 character charm (earnest, endearing, genuinely proud
pose/face/body language); C3 comedic timing (joke lands instantly,
lopsided loaf + floury mess vs proud presentation); C4 visual
clarity (immediately readable, clear focal point, uncluttered);
C5 originality (fresh take, not generic robot holding a loaf).
Detail for its own sake does not count.

Skills (read fully, methodology only, no scripts run):
ai-image-prompting + illustrator — brief first, 5-layer prompt
(subject + context + style + composition/lighting + technical),
negative constraints (no text/watermark), concept before rendering,
focal point readable in under 2 seconds, limited palette, thumbnail
check, iterate one variable at a time.

## 3x analysis

1. Criteria/judge: C1 is a hard filter — tiny robot, flour, proud
   hold, lopsided loaf must all read in one glance. C2/C3 are decided
   by the gap between pride and result: the prouder the pose and the
   more deformed the loaf, the funnier. C4 punishes clutter and
   small subjects; C5 punishes the generic "cute robot + round loaf
   on a tray" frame most entries will use.
2. Differentiation: scale contrast as the gag — loaf bigger than the
   robot, lifted overhead like a trophy it can barely hold, one foot
   kicked up for balance. The loaf's deformity is structural (one
   ballooned side, one drooping sagging tail, crooked ear flap), not
   just a tilt. Flour handprints on the belly tell the baking story
   without props or text.
3. Weaknesses: overhead lift risks hiding the face (mitigated: loaf
   held high and to the side, face fully visible, eyes squeezed in
   pride); busy kitchen risks C4 (mitigated: soft-blurred background,
   one warm focal cluster center-frame); palette quantization risks
   banding (mitigated: libimagequant 256 colors, visually checked).

## Concepts compared

- A. Trophy lift (WINNER, generated v1): tiny cream robot on the
  counter, flour handprints on belly, both arms overhead holding a
  loaf bigger than itself, ballooned side + drooping tail + ear
  flap, eyes shut in pride, one foot up. Wins C2 (pride in whole
  body), C3 (deformity + scale + wobble land instantly), C5 (trophy
  lift, not tray presentation).
- B. Chef-hat presentation (generated v2): mint robot, oversized
  chef hat slipping over one eye, loaf held at chest. Face cuter,
  but loaf reads as a normal elongated loaf with a burnt bubble —
  loses C3 (less hilariously lopsided) and C5 (chef hat is the
  generic move). Rejected after visual comparison.
- C. Cheek-hug: robot hugging the loaf against its cheek. Warm but
  pride reads as affection; loaf deformity hidden behind the head.
  Loses C2/C3. Not generated.
- D. Crushed under loaf: robot flattened under a giant loaf, one
  arm giving thumbs up. Funny, but not "proudly holding" — risks C1.
  Not generated.

## Quality checks (3x file review)

1. Compliance: entry.png is 1024x1024 PNG, 518,988 bytes (full-color
   was 1,232,601, over gate; libimagequant palette version under
   gate, no visible banding at full size). One image, no text, no
   watermark, no collage. main.py hand-written in this session with
   a genuine second editing pass adding the gate self-check
   (thinking_revised).
2. Visual QC: viewed full-size — subject correct, anatomy sound
   (two arms, two legs, hands gripping loaf), face readable, loaf
   deformity unmissable; 128x128 thumbnail still reads as robot +
   giant lopsided loaf. Nothing cropped at frame edges.
3. Package: README with the 3 make.fun badges for this slug/repo,
   bounty link and the image; LICENSE MIT; no placeholders, no
   secrets, no network calls; CANDIDATES.md is this record.
