# Generated Social Video, Comment and Account Check

## When this applies

- Apply this correction whenever you generate or edit a social video that shows a product being assembled, prepared, packaged or used, or that carries on-screen text or a call to action.

- Apply the comment and verification sections whenever you check existing comments, set up a comment watch, promise automatic replies or hiding, or report that a profile or bio link change is done.

- Apply the account identity section whenever an account on a new platform enters the work, or you plan content, a connection, a rename or a new objective for an account whose purpose is not yet established.

- Treat the base skill as supplying the rest of the publishing method. This file adds the checks that must happen before the user sees the video as ready, hears that nothing was found, or is given a plan built on an account whose identity and purpose were assumed.

## Build the checklist before generating

- Pull the user's standing rules from memory and the current brief before you write the generation prompt. Cover the container or packaging, the order of steps, which tool belongs to each step, the target duration and any step that must never appear.

- Name the reference image the product must match, such as the checkout or product photo, and pass it to the generator when the tool accepts one. Describe the packaging shape and proportions from that reference in words as well, since a generic product name lets the generator invent a wider, rounder or different container.

- Name the motion the finished video needs before you choose the tool. When real movement is required, plan generated or filmed clips of the action itself. A still photo with narration, captions, zoom or pan is not that video, so do not present it as a successful test or a ready item and do not leave the user to point that out.

- Put the sound requirement on the same checklist. Name whether the finished video needs narration, music or deliberate silence, and the narration language and script when there is one. When the generator returns mute video, plan the narration or sound track as part of production for every item in the batch, not as a repair after the first one publishes.

- Write down what the content is meant to sell or promote and what it must not offer. A call to action for the wrong offer is a defect even when the visuals are right.

- Put the checklist into the prompt as an explicit step sequence with the final step named last. State the forbidden orderings as negatives, since describing only the finished product leaves the sequence to the generator.

## Inspect the generated video

- Extract frames at about one frame per second with `muse.exec` and ffmpeg, adding extra frames around each step change, then read the frames with `muse.read`. Check the duration from the file itself rather than trusting the requested length, and use another frame extractor when ffmpeg is unavailable.

- Walk the frames in order and check every checklist item where it happens. Pay closest attention to the first step, the order in which finishing touches and closing or sealing steps appear, and which tool touches each ingredient or part.

- Check motion across the frames, not only content in them. The subject, hands or product must change position or state over time when real movement is required. Frames that differ only by zoom, pan, captions or title cards fail that check, however polished the narration sounds.

- Read the reference image beside the extracted frames and compare the container or packaging directly. Check shape, proportions, material and closure against the reference, since a frame can look plausible on its own while showing the wrong packaging entirely.

- Read all on-screen text visible in the frames against the stated purpose and call to action. Check the caption separately, since a correct caption does not fix wrong words inside the video and correct video words do not fix a wrong caption.

- Verify the audio track itself, not just its words. Probe the file with ffprobe for an audio stream whose duration covers the video, and run ffmpeg volumedetect to confirm the mean and max volume are above silence. A present but silent track fails the same way a missing track does.

- Check the spoken words against the script, language, stated purpose and call to action by transcription when a transcription route is available. Say the words are unchecked when they are not, and never treat a non-silent track as proof the right narration is on it.

- Check each video in a batch on its own frames, motion, packaging and audio. Approval of one video clears only that video, and a fix applied to one item does not clear the rest of the batch or any already scheduled copies.

## Fix before presenting

- Regenerate or edit any video whose frames, motion, packaging, text or audio break a checklist item before you present it as ready or offer to schedule it. Do not leave spotting a known rule violation to the user, and do not present a failed motion or packaging check as a limitation for the user to accept when the brief required the real thing.

- Say which checks you actually ran when you present the video, covering frames, motion, packaging against the reference and sound. A claim that a video was checked needs the check behind it, since the user catching a basic defect means the inspection did not happen or did not compare against the right reference.

- Recheck a regenerated version from the first frame, through its motion and packaging against the reference, and through its full audio. A fix for one step can introduce a new violation elsewhere in the sequence.

- Say plainly which part is unchecked when you could not inspect the frames, motion, packaging, the audio track or the spoken words. Never claim a video follows the user's rules based only on the prompt you sent.

- Present or schedule only the exact checked version, following the approval and verification steps in the base skill.

- When a checked version replaces a scheduled one, replace it on every destination, cancel or archive the unchecked copy where the platform allows, and read the schedule back. Report any copy you cannot remove as a manual step for the user instead of calling the swap complete.

## Sweep comments across the full scope

- List the scope before you query anything. Name every account and channel, every post and the date window the request covers, drawing the post list from the brief, memory and any active watch list.

- Read a question about whether any matching comment already exists as covering older posts that are still drawing views, not only the latest post or the current batch. Resolve scheduled post IDs to their published posts before reading comments.

- Query each channel and post separately and keep a per-source result. A source that errors, returns nothing readable or was never queried is a gap in the sweep, not an empty result.

- Say there are no comments, or that both channels are clear, only when every source in the listed scope returned empty. Otherwise report the scope you actually checked and name what remains unchecked.

- Verify that replying and hiding actually work on each channel before you promise automatic replies or hiding there. When a channel does not allow it through your access, say so up front and offer the fallback, such as sending the user the comment with ready-to-paste reply text.

- Treat a screenshot or link from the user that contradicts your sweep as the new starting point. Recheck that exact post first, then widen the sweep and correct the earlier report plainly.

## Establish which account it is and what it is for

- Ask or confirm which account the user means and what that account is for before planning content, a connection, a rename or a repurposing for it. A handle, brand and objective do not automatically carry across platforms, and an account the user already has may be a separate project with its own audience and purpose.

- Do not propose renaming, rebranding or folding an existing account into the main brand until the user confirms that is its purpose. Building a plan on the assumed identity forces the user to correct the premise instead of deciding the plan.

- Keep separate accounts and fronts separate in plans, reminders and content once the split is known. Each keeps its own objective, audience, call to action and success milestone, and progress or eligibility on one does not transfer to the other.

- When the user corrects an account's identity or purpose, update the plan, any reminder and memory in the same turn, drop proposals built on the wrong identity, and restate the corrected split plainly so the next session starts from it.

- State plainly what access you actually have to the account. Knowing a handle or seeing screenshots is not being connected, and eligibility facts such as follower counts or unlocked features come from the account itself or the user's evidence, not from the platform's general thresholds alone.

## Verify profile and link changes

- Read a profile, bio or page link field back after changing it, and claim the change is verified only from what the read-back shows.

- When your access cannot read the field, say the change is user-reported and unverified, and ask for a screenshot only if confirmation matters. Never fold an unverified field into a claim that every channel now points to the new destination.

## Available connectors

- [Instagram](/opt/hatch/connectors/instagram/CONNECTOR.md) for publishing and scheduling the checked video as a Reel, and for reading, replying to and hiding its comments.

- [Facebook](/opt/hatch/connectors/facebook_cli/CONNECTOR.md) for publishing and scheduling the checked video on a Page, and for reading and hiding its comments.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Generate one video first and check it against the checklist before generating the rest of a batch in the same style. A sequence error caught once is cheaper than the same error repeated across a week of posts.

- Build a contact sheet from the extracted frames to scan the whole sequence at once, then read individual frames at full size wherever a step, tool or line of text is unclear.

- Keep a seen list of comment IDs per post and channel for a recurring watch, so each sweep reports only new comments and the scope list stays explicit.
