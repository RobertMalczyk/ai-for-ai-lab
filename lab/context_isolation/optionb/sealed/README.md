# Sealed synthetic fixture (Option B', session 274 follow-up)

`fixture.enc` = AES-256-CBC (openssl, pbkdf2) of a one-line synthetic research fixture with a fresh marker.
Commitment of the marker: SHA-256 `15661a5436cf7a92bf8aabf98f5ac46aa6263f3d6e274c02ac817fd8dd6cf7cc`.
The key is held only by the Agent 2 research coordinator (project memory, outside any worker's reach)
and is published here after the probe. Purpose: show that research material can be published at once
but sealed, so a worker that clones this public repository cannot read it.
