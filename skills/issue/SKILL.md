---
name: issue
description: Find matching issues in the current GitHub repository or file a requested bug or feature there. Check open and closed issues and include supplied screenshots when authorized.
---

Confirm the target with `gh repo view --json nameWithOwner`. If the current directory has no clear target, ask for the repository.

1. Search with `gh issue list --state all --search 'keywords' --limit 50 --json number,title,state,url`. Try alternative wording if the first search is inconclusive. Use short phrases and omit sensitive details.
2. Check likely matches with `gh issue view NUMBER`. Report a clear match with its number, title, state and URL. Avoid duplicates. Leave existing issues unchanged unless asked to comment or reopen.
3. For a lookup alone, report the search result and stop. If filing was requested and no match exists, write a concise title and body. Include known reproduction steps, expected and actual behavior for bugs, or the use case and requested change for features. Omit private data and unverified assumptions.
4. Create with `gh issue create --title 'TITLE' --body-file BODY.md` using a fresh temporary body file. Report the resulting URL. Check for an existing submission before retrying an ambiguous failure.

For screenshots supplied for publication, check for sensitive content first. Use an authenticated GitHub browser session if available. In Orca, load the orca-cli skill and follow its current browser guide. On the newly created issue, upload the intended files through the comment editor, wait for the upload to finish, submit once and verify with `gh issue view NUMBER --comments`. If upload is unavailable, report which attachments are missing. Never publish local paths or use third-party file hosts.
