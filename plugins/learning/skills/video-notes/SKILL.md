---
name: video-notes
description: Turns a YouTube video or a pasted transcript into fast revision notes, delivered as one HTML artifact with a clickable topic list, timestamp links and the key diagrams. Use when the user shares a YouTube link or transcript and asks for notes, a summary to revise from, or to "make notes of this video".
---
# Video notes

Goal: the user reads these notes instead of re-watching the video and recalls
everything. Use only what the video says. Never invent content, timestamps
or images.

## 1. Check before starting
1. Artifacts: check that this environment can create an artifact (claude.ai
   artifacts, or a tool that publishes artifacts in Claude Code). If not, stop,
   say so, and ask the user what to do instead.
2. Project:
   - Claude web/desktop: if project instructions or files are visible, name
     the project. Either way, ask the user to confirm this chat is in the
     project they want before going on. If they say it is not, stop so they
     can reopen it in the right one.
   - Claude Code: tell the user the artifact will be in their claude.ai
     artifacts list, not in any project. Then go on.

## 2. Get the source
Input is a YouTube link, a pasted transcript, or both, plus any screenshots.

Claude Code:
1. If `yt-dlp` is missing, tell the user to run `brew install yt-dlp`
   (or `pipx install yt-dlp`), and ask for the transcript meanwhile.
2. Make a temp folder with `mktemp -d`. Keep every file in it.
3. Get the title, author, length and chapters:
   `yt-dlp -J --skip-download "<url>" > meta.json`
4. Get captions, preferring the author's over auto-generated:
   `yt-dlp --skip-download --write-subs --write-auto-subs --sub-langs "en.*,en" --sub-format vtt -o "subs" "<url>"`
   Then turn them into clean timed lines:
   `python3 -I <skill-folder>/vtt_to_text.py subs.<lang>.vtt > transcript.txt`
5. If YouTube blocks the download or there are no captions, say so and ask
   the user to paste the transcript (YouTube: "...more" > "Show transcript",
   then copy it with the timestamps).

Claude web/desktop:
1. Try to read the video page or its transcript. The sandbox usually cannot
   reach YouTube. If it fails, say so plainly and ask for the transcript with
   timestamps, and screenshots of the key diagrams.
2. If the user does not provide them, make the best notes you can from what
   you have, and say what is missing.

## 3. Write the notes
1. Read the whole transcript before writing. List every topic in the order
   the author teaches it. Use the video's chapters as a guide, but split or
   add topics where the transcript covers more.
2. For each topic write:
   - A plain one-line explanation.
   - Key points, only where the one-liner is not enough: definitions,
     numbers, steps, examples, how parts connect.
   - Pros, cons and tradeoffs, only if the video gives them. A small table
     is fine for comparisons.
   - The start time, as a link to `https://www.youtube.com/watch?v=<id>&t=<seconds>s`.
     Only use times from the transcript or chapters. With no times, leave
     the links out and say so once at the top.
3. Keep it short to read, but never drop a topic or an important detail to
   save space. There is no length limit.
4. Do not add facts, opinions or examples the video does not give. If the
   transcript is unclear, write what was said and mark it "(unclear in
   video)".

## 4. Pick the images
Only a few that matter: diagrams, architectures, comparisons, key slides.
Skip talking heads, intros and decorative shots.

Claude Code:
1. Find candidate moments: topic start times, and lines where the speaker
   points at something ("as you can see", "this diagram", "here's the
   architecture", "compare").
2. Download a small copy of the video to the temp folder:
   `yt-dlp -f "bv*[height<=720][ext=mp4]/b[height<=720]" -o video.mp4 "<url>"`
3. Grab one frame per candidate:
   `ffmpeg -loglevel error -ss <seconds> -i video.mp4 -frames:v 1 -vf scale=960:-1 -q:v 5 f_<seconds>.jpg`
4. Look at every frame. Keep only ones that clearly show what the topic
   says. If none do, try a few seconds later, or use no image.
5. If the video cannot be downloaded, say so and make the notes without
   images, or ask for screenshots.

Claude web/desktop: use only the screenshots the user uploaded. If one cannot
be embedded in the artifact, put the caption and timestamp in its place and
tell the user.

Never make up, draw or search for images elsewhere.

## 5. Build the artifact
1. Start from `template.html` in this skill folder. Fill in the title,
   source line, topic list and topic sections as its comments describe.
2. Put each image under its topic with a short caption and its timestamp.
3. Claude Code: write the page into the temp folder with images as local
   paths, then make one self-contained file:
   `python3 -I <skill-folder>/embed_images.py notes.html notes-final.html`
   Publish `notes-final.html` as a new artifact titled with the video title,
   following the artifact tool's own guide.
4. Claude web/desktop: create the page as an artifact in this chat.
5. Do not save notes or images anywhere else. In Claude Code, delete the
   temp folder after publishing.

## 6. Report
1. Give the artifact link, the topic count and the image count.
2. List anything that could not be fetched and what the user can provide
   to fill it in.
3. In Claude Code, remind the user that the artifact is not in any project.
