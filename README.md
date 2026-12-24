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

Import examples/little-seed.json as a 23-second warm storybook sample. Render with captions. It is a silent creator preview unless authorized narration is supplied.

## Child-directed production quality
Use a calm, consistent adult voice, understandable vocabulary, clear cause/effect, space to think, and short, purpose-driven scenes. Use gentle sound cues and music at lower levels than speech; silence is also useful. No flashing, fear, manipulative engagement tactics, unsafe imitation, brand pressure, or requests from children for personal details. Generated content still requires adult review for accuracy, licensing, age appropriateness and accessibility.

Review [YouTube kids/family quality principles](https://support.google.com/youtube/answer/10774223), [made-for-kids audience guidance](https://support.google.com/youtube/answer/9528076), [restricted features and ads](https://support.google.com/youtube/answer/9632097), and [YouTube Audio Library rights guidance](https://creatoracademy.youtube.com/page/lesson/manage-copyright-permissions_tools-to-manage-music-in-your-videos_list?hl=en-GB-5). Child-directed videos need the appropriate audience setting and personalized ads are restricted. Content quality matters for monetization. This is not legal advice or a compliance guarantee.

For music, see docs/AUDIO_DESIGN.md. For open-source development, start with AGENTS.md and docs/CODE_MAP.md. The engine is a starter, not a finished product.
