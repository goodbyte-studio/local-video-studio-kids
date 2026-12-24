# Little Video Studio
A separate MIT-licensed kids edition of [Local Video Studio](https://github.com/goodbyte-studio/local-video-studio), copied from upstream commit 4a442172e6881594264b19c01ed0ba95a8a4351a. Built for **adult creators** making original educational and story videos for ages 3–5 and 6–9. The general studio remains independent.

## First start
Install Python 3.11+ and FFmpeg/FFprobe, run start.bat on Windows or create a Python venv, install requirements.txt and run studio.py. Open http://127.0.0.1:8766 (customize KIDS_VIDEO_PORT). The loopback-only tool has no public hosting or child accounts. Configure your own chat-compatible local LLM gateway and model; keep API keys local via VIDEO_LLM_KEY. Optional narration service uses VIDEO_SPEECH_KEY and the URL/model/voice fields. No external service is required to import an example and render silently.

## What is different
- Separate age bands and lesson/story/sing-along draft modes, with audience-aware prompts applied to director, writer, cinematographer and editor.
- Original storybook mascot, seed/plant/rain/sun/butterfly artwork, warm palette, simpler language, fewer simultaneous animated objects, slower transitions and reduced camera movement.
- Adult review confirmation, no automatic publishing, no child-targeted trend metrics, no data collection or personalization for children.
- Authorized music, narration and timed sound-effects imports, per-project provenance notes, quiet background mix and limiter. Analyze an **existing** recording's approximate energy onsets, then optionally snap visual entrances to nearby markers. This is audio editing, not music synthesis.
- Singing, original music and sound generation are not bundled; import material you have permission to use. An original generation service can be connected when available; do not create copies of protected songs. No promise that an AI-generated track is legally cleared.
- Source-linked storyboard, project saving, A/B-roll, MP4 and caption export. Actual personal gateway and speech services require configuration/testing. The mascot's mouth motion is not true lip sync.

Import examples/little-seed.json as a 30-second warm storybook sample. Render with captions. It is a silent creator preview unless authorized narration is supplied.

## Child-directed production quality
Use a calm, consistent adult voice, understandable vocabulary, clear cause/effect, space to think, and short, purpose-driven scenes. Use gentle sound cues and music at lower levels than speech; silence is also useful. No flashing, fear, manipulative engagement tactics, unsafe imitation, brand pressure, or requests from children for personal details. Generated content still requires adult review for accuracy, licensing, age appropriateness and accessibility.

Review [YouTube kids/family quality principles](https://support.google.com/youtube/answer/10774223), [made-for-kids audience guidance](https://support.google.com/youtube/answer/9528076), [restricted features and ads](https://support.google.com/youtube/answer/9632097), and [YouTube Audio Library rights guidance](https://creatoracademy.youtube.com/page/lesson/manage-copyright-permissions_tools-to-manage-music-in-your-videos_list?hl=en-GB-5). Child-directed videos need the appropriate audience setting and personalized ads are restricted. Content quality matters for monetization. This is not legal advice or a compliance guarantee.

For music, see docs/AUDIO_DESIGN.md. For open-source development, start with AGENTS.md and docs/CODE_MAP.md. The engine is a starter, not a finished product.

### Narrative and editorial bookends
Storyboards now label the hook, development, payoff and closing takeaway. The optional gentle opening/closing adds neutral fades and short frame holds, preserves the existing audio with silence padding, fades supplied background music and retimes exported captions. Disable this for a clip that must cut immediately. This is a concise, story-specific opening and closure, not a generic intro or forced filler.

### Continuous story environment
The seed example now uses a persistent illustrated garden rather than unrelated cutout icons. A scene can explicitly choose the Garden environment and Seed / Rain / Root / Sprout / Bloom action. The same soil, sky and plant location carry across the story; cloud/seed proportions are intentional, actual raindrops move toward the soil, a root grows down, a shoot grows up, and a flower blooms. The mascot is an occasional narrator, not a required overlay on each shot. This first continuous environment is topic-specific; more environments and a general visual continuity system are planned. Default stage remains available for other topics.

Playback compatibility: every final MP4 is verified for H.264 4:2:0 pixel format and remuxed with fast-start metadata. Avoid H.264 High 4:4:4 exports, which may fail on common phone/browser players.

The garden camera can automatically push toward the damp seed, hold a root close-up, and pull back as the shoot reaches daylight; choose Wide or Detail to override. Typography is not affected by the crop. The updated sample follows Bunny’s question, water absorption, downward root growth, upward shoot growth, and a flower reveal. Captions use balanced phrase groups; timings still need real narration alignment.

### Directed storybook worlds and sample library
Load **The little seed** or **Bunny's shadow** from the example selector. The second is a square, source-linked science story illustrating how shadows form and change when the Sun appears higher in the sky ([Smithsonian Science in Pre-K](https://scienceinprek.si.edu/science-light-and-shadows), [Smithsonian shadow activities](https://hte.si.edu/Activities/shadows_activities.pdf)).

The director can choose **Directed storybook world** with layered data-only vector shapes, a full-frame scene backdrop, reusable original mascot and matching flattened mascot silhouette, object keyframes, and gentle camera focus. Scene preview shows the actual renderer at a selected second, including garden scenes. Bounds restrict animation rates and camera zoom by age band; they do not guarantee educational or sensory quality. Adult review is required. No arbitrary code, SVG scripts, network assets or file paths are executed. World compositions are illustrative; not physics simulation. The original garden and stage layouts remain available. The examples require no API key.

### Character acting
The **Bunny and the butterfly** example is an original four-beat fictional story for ages 3–5. Unlike the legacy mascot gesture loop, directed worlds can specify named acting cues: rest, notice, curious, reach, wait, delighted, goodbye. The rabbit blends its head, gaze, posture, smile and hand positions while its feet stay grounded; the director moves the character only when the story calls for it. Butterfly layers optionally animate their wings via a bounded `flutter` value (0 = resting, 1 = flying). The storyboard can animate this value to stop wing motion as the butterfly lands. The same artwork and pose continue from one shot to the next; the camera moves only to reveal the landing. See the example JSON for editable cues. This is an illustrative 2D rig, not automatic character animation or lip-sync.

### Shared storybook worlds and portrait framing
The storyboard may contain up to 40 named vector/canvas definitions under top-level `artwork`. Use an item `"ref":"meadow-id"` to reuse a drawing without repeating its shapes in every scene. Position, size, timing and age-bounded motion remain per-shot; a missing reference produces an explicit error. **Shared storybook artwork** edits the registry and retains it when saving, reopening and previewing a project. Built-in mascots and props are unchanged.

Specify a world's authored `frame_format` as square, short or wide. Switching export format fits that authored composition without stretching the characters, their shadows or the background; titles/captions remain in screen-space. A dedicated **Bunny’s shadow · portrait** example extends the meadow into a vertical stage and preserves the characters' relative positions and sizes, rather than letterboxing the square export. It includes gradual paired character/shadow acting cues. Rebuild both versions with `python examples/build_storybook_formats.py`. The square original is pixel-identical across 20 sampled frames; compact normalized JSON shrank from 25,261 to 13,273 bytes for that sample (about 47%, not an API token measurement). No narration or music is bundled.

### Rights-aware audio and editable caption timing
An adult creator must attest to rights and record track-specific source/license/attribution notes before analyzing or exporting uploaded voice, music or effects. The app clears the attestation when a recording or project changes. Each export includes an **Audio rights and timing** JSON record with roles, original filenames, content hashes, permission notes and the timing method for each scene. This documents the creator's attestation, not legal clearance or a license verification. The quiet background gain is adjustable from 0 to 0.20; imported sound effects remain separately timed and limited. Preview authorized narration locally with its audio player.

Open a scene's **Caption timing** panel. Leave it blank for estimated phrase timing within the actual duration of an imported narration clip (otherwise the scene length). Click **Fill estimated cues** to produce editable rows, `start | end | text`, with times relative to the scene start. Listen and edit the times or leave intentional gaps. Manual cues must be ordered, non-overlapping and within the final scene duration. The exporter includes the opening fade offset and produces SRT and optional burned captions. This is explicit creator timing, not forced word alignment or speech recognition. Use **Bunny counts three flowers** for a gentle silent draft with intentional manual-caption pauses. No audio is synthesized by this feature.

To test wiring with no speech/music generation, use `python -m tests.run_audio_smoke EXISTING_SILENT_WAV OUTPUT_DIR` with a short (0.5–2 second) authorized existing silent audio fixture. It tests permission failures, approximate onset analysis, physical clip duration, actual local rendering, hashes and timing export; it does not evaluate audible sound quality.
