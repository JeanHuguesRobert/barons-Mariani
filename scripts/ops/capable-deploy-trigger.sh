#!/bin/bash
# Existing restricted CI SSH entry point. After owner cutover, use the common
# unprivileged publication client. The fixed selection is local configuration;
# neither the SSH command nor environment chooses an executable or a book.
set -euo pipefail
export PATH=/usr/local/bin:/usr/bin:/bin
repo=/srv/cogentia/repos/barons-Mariani
git -C "$repo" fetch --no-tags origin main >&2
# The canonical consumer loads checked-out implementation/profiles as well as
# committed content. Never execute a mixed or dirty tracked revision.
git -C "$repo" diff --quiet
git -C "$repo" diff --cached --quiet
test "$(git -C "$repo" symbolic-ref --short HEAD)" = main
git -C "$repo" merge --ff-only origin/main >&2
test "$(git -C "$repo" rev-parse HEAD)" = "$(git -C "$repo" rev-parse origin/main)"
# Preserve the existing GitHub workflow's receipt interface. A typed common
# receipt, not a second publisher, establishes the public release identity.
exec /usr/bin/python3 -B - "$repo" <<'PY'
import json,pathlib,subprocess,sys
repo=pathlib.Path(sys.argv[1])
raw=subprocess.check_output(['/usr/bin/python3','-B',str(repo/'scripts/ops/prepare-living-book-ci-releases.py'),
    '--repo',str(repo),'--latest-successful','--book','capable','--publish'],cwd=repo)
r=json.loads(raw)
assert len(r['books'])==len(r['publication_attempts'])==1
book,attempt=r['books'][0],r['publication_attempts'][0]
assert book['book_id']==attempt['book_id']=='capable' and attempt['ok'] is True
site=pathlib.Path('/srv/www/capable/current').resolve(strict=True)
assert site.name==book['release']
public=json.loads((site/'candidate-deploy.json').read_bytes())
assert public['schema']=='capable.canonical-working-deploy.v2' and public['release']==book['release']
# Existing CI performs independent HTTPS checks against this receipt.
print(json.dumps({**public,'outcome':'DEPLOYED_VERIFIED','common_publication':attempt}))
PY
