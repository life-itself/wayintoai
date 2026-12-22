# Sending Way Into AI Weekly

The canonical issue is `weekly/YYYY-wWW.md`. Drafting follows the
[weekly-roundup skill](../.agents/skills/weekly-roundup/SKILL.md); delivery uses
the [CRM project guide](../../crm/guides/send-newsletter.md).

An authorized operator or agent can prepare the issue and create an unsent
Resend draft. Every send needs explicit human approval of the final rendered
message, sender, audience (everyone opted in to Way Into AI when Resend sends)
and immediate timing. Editorial
`status: approved` alone does not authorize a broadcast.

**Show the preview, then stop and wait for Rufus's yes.** "Send it when it's
ready", "schedule it to go out now" or being in a hurry is not approval: it
means prepare the draft, show the rendered preview and ask. The only exception
is Rufus explicitly saying to skip approval for this issue. Agents never write
an approval receipt without one or the other. (Week 52 of 2026 went out
without sign-off because an agent read "once it is ready" as approval.)

## Installed operator setup

Run from `/Users/rgrp/src/life-itself/wayintoai` on the existing operator machine.
The private profile is `~/.config/crm/newsletter-profiles/way-into-ai.json`.
It uses the existing production audience and sender
`Way Into AI Weekly <wayintoai@lifeitself.org>` (the sender name carries the brand, so subjects stay unbranded). Credentials,
authorization records and the issue ledger stay outside Git. The profile's
authorization reference records the scope; it is not final send approval.

These profiles trust processes running as the same OS user. Another operator
using this machine can follow this workflow after authorization. Do not copy
credentials or start an independent ledger on another machine; arrange CRM
operator access and shared recovery state first.

## Prepare and review

For the late week-40 issue, the stable issue key is `weekly-2026-w40`:

```sh
newsletter_cli=/Users/rgrp/src/life-itself/crm/services/mailer/scripts/newsletter.mjs
node "$newsletter_cli" prepare --newsletter way-into-ai \
  --markdown weekly/2026-w40.md --issue-key weekly-2026-w40 \
  --subject 'Opus 5.5: top-tier AI for 40% less' \
  --canonical-url https://wayintoai.com/weekly/2026-w40
node "$newsletter_cli" draft --newsletter way-into-ai --issue-key weekly-2026-w40
```

For another issue, take the subject from its frontmatter and derive the path,
canonical URL and stable issue key from its filename. Verify `status: approved`,
that `publish: false` has been removed, and that the canonical URL is live
(push first) before preparing. Keep the same key through revisions and recovery. For an
existing issue, inspect `status` before restarting; a sent or uncertain send
must not be treated as a new draft. Re-running `prepare` and `draft` with the
same key updates the same Resend draft in place. Every copy edit (subject,
lead, tables) must be final first: approval binds to the whole file, so any
later edit means prepare, draft and approve again. Push only with the editor's
explicit go-ahead; never route around a blocked push.

To schedule instead of sending on approval, add
`--scheduled-at 2026-10-07T07:00:00Z` (RFC 3339, explicit offset, UTC; 07:00Z is
09:00 in Copenhagen in summer time, which runs to late October, so 11:00
there in October is 09:00Z) to `prepare`. Approval then covers that time, and `status`
shows `scheduled` until it goes out. Run `send` at least a minute before the
scheduled time. Resend picks the recipients when the email goes
out. Cancelling after `send` is final for the issue key, so
pick the time before approving. See the CRM guide for details.

Review the returned private `preview.html`, neighboring `email.txt` and
`review.json`. Check links resolve (including the public issue page), any
table at 375px phone width, caveats survive, the body is in the word range,
and in `review.json` the sender, subject, `audience` Topic (Way Into AI)
and `scheduledAt` (`null`, or the intended time). A local preview does
not prove inbox rendering. Resend filters by opt-in, unsubscribe and suppression
itself, so there is no recipient list or count to check.

## Approval, send and recovery

After the human explicitly approves that bundle, follow the receipt creation
snippet in the CRM guide. Record the actual approver and approval timestamp;
copy binding fields exactly from the current private review. Then:

```sh
node "$newsletter_cli" approve --newsletter way-into-ai \
  --issue-key weekly-2026-w40 --approver 'Actual human name' \
  --approval-ref /absolute/private/path/to/approval.json
node "$newsletter_cli" send --newsletter way-into-ai --issue-key weekly-2026-w40
node "$newsletter_cli" status --newsletter way-into-ai --issue-key weekly-2026-w40
```

Any content, mapping or timing change requires fresh review and
approval. If Resend refuses a send, the CLI prints
the reason and keeps the approval: fix the cause and run `send` again. Broadcasts
are blocked for the whole account when it has more contacts than the Resend plan
allows (1,000 as of 2026-12-16). On timeout or unknown outcome, use `status` for the same issue and
retain the ledger. Never create a new key or repeat a provider send to recover.
Provider acceptance and broadcast `sent` are distinct from recipient delivery.

After confirmed sending (for a scheduled issue, once `status` shows it has
actually gone out, not at `send`), set the weekly issue's `status: sent` and actual
`sent: YYYY-MM-DD`; retain its original week/date identity for a late issue.
Mark every canonical source in `items` and `try` with `newsletter_sent` and
`newsletter_url`. Record the result in Beads and close the issue's bead. Follow active Git authorization
for committing and publishing these updates.

## Current automation limits

Way Into AI issues render through the CRM's Way Into AI email template; its
look and rules are in [newsletter-email-design.md](newsletter-email-design.md).
Other publications retain their existing template. The CRM currently omits the frontmatter preheader. It also binds approval to
the entire original source file, including frontmatter. Keep that file unchanged
from preparation through sending; update sent metadata afterward. Follow-up
`wayintoai-94n.6` tracks preheader support and the editorial hash contract.

The routine can automate preparation, unsent drafting, checks, receipt recording
after real approval, sending and bookkeeping. Human approval of the exact
message remains the send gate.
