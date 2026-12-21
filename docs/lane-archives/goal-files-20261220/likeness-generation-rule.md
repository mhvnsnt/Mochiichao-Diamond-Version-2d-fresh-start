# Likeness generation — research note (Mars rule, 2026-10-26)

## The rule (Mars, 2026-10-26 ~10:30 CDT)
Do NOT put a character's name in a generation prompt. Names pull the wrong /
IP character. Generate from a reference image + descriptive attributes only.
Keep existing mocks as drafts, keep trying for better images. Mars will also
generate images himself and bring them back.

## Why the name prompt failed
A text-only prompt with a well-known name does not mean "our character with
that name" to a generator — it activates the model's strongest memorised
association for that word. In our case the name pulled a public video-game
mascot (green cap, letter on it), a completely different face and outfit.
That is not a bug in one prompt; it is how name conditioning works. The fix
is to stop giving the model a name to match, and give it a picture to match
instead.

## What actually works, in order of strength
1. **Reference image first (what we used for the new draft).** Pass the
   approved reference (here: v5 rose card) as the image input, and write the
   text as visible attributes only: face, skin, hair, eyes, shirt pattern,
   collar, tie, belt, trousers, boots, prop, pose. The model then has an
   identity anchor that is stronger than any word. This is the minimum
   standard for every character generation from now on.
2. **IP-Adapter / FaceID (open source, NOT wired here yet).** An adapter that
   conditions a Stable Diffusion / SDXL model on an image prompt instead of
   text alone. FaceID variants use a face-identity embedding (InsightFace)
   so the face stays the same across scenes while the text controls scene,
   outfit, and lighting. Typical starting weights in community guides are
   0.6–1.0 for the image adapter, 20–30 steps, CFG ~5–9. It does NOT
   guarantee an exact copy — extreme angles, small faces, and cluttered
   references still drift.
3. **ControlNet pose / depth / edge (open source, NOT wired here yet).**
   A structural guide from the reference (OpenPose skeleton for pose,
   depth map for layering, Canny edge for outline) locks the body and
   composition while the reference image locks identity. Rule from the
   guides: the control image and the prompt must agree — a seated control
   image with a "running" prompt gives mixed instructions and breaks.
   Use OpenPose for full-body pose, depth/Canny for close-ups.
4. **LoRA / DreamBooth character training (strongest, most work).**
   Training a small adapter on a set of approved images of one character
   gives the best cross-scene consistency, including odd poses and lighting.
   Cost: dataset preparation, training time, and a GPU. This is the step to
   take only if reference-first drafts keep drifting on a character Mars
   cares about — it is not the default for every mock.
5. **What does NOT work as an identity system.** Text description alone
   (many faces satisfy the same words), a fixed seed alone (reproduces a
   composition, not an identity, and breaks when pose/crop/prompt change),
   and a name alone (see above).

## What is actually usable in THIS workspace — honest status
- USABLE NOW: Muse's media pipeline with a reference image passed in, as
  used for the new draft. No extra install, no model download.
- NOT WIRED UP (do not claim otherwise): local SDXL / IP-Adapter /
  ControlNet / LoRA. Checked 2026-10-26: torch and diffusers are not
  installed in this VM, there is no local GPU pipeline here, and SDXL
  base + adapter weights are multi-GB downloads. Home disk has ~47 GB
  free, so space alone is not the blocker — GPU, install, and testing
  time are. If Mars wants a local pipeline wired into the repo, that is
  a separate, scoped task (install notes + a small script + a test
  generation), not something to claim from reading docs.
- NOTHING was committed, PR'd, published, or wired into the game by this
  research. The new mock and these notes are staged drafts, show-first.

## Checklist for every future character generation
- [ ] Reference image passed in (approved version, not a random render)?
- [ ] Prompt contains NO character name, NO franchise name, NO famous
      character reference?
- [ ] Prompt lists visible attributes in order: face, skin, hair, eyes,
      outfit details, props, pose?
- [ ] Framing / style described separately from identity?
- [ ] Nameplate / dialogue text left blank or added by the UI layer,
      never baked in as a name the generator can chase?
- [ ] Result eye-checked against the reference, with matches AND misses
      written down, before it is shown as anything more than a draft?
- [ ] Failed drafts kept and labelled as failed, not deleted silently,
      so the same mistake is not repeated?

## Sources consulted (public guides, 2026-10-26)
- IP-Adapter / FaceID reference-image prompting and Diffusers pipelines.
- ControlNet composition guides: clear reference, prompt/control alignment.
- Consistent-character guides: why prompts and seeds alone are not
  identity, and the IP-Adapter + ControlNet + LoRA stack.
