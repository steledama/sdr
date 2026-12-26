---
status: accepted
---

# 0015 — VPN: a preshared key per WireGuard peer

- **Area:** network, secrets, configuration repositories

## Context

The machines that follow these records reach home, and work, through
WireGuard VPNs; at home the VPN is the only service exposed to the
internet, and the home server is its endpoint (see
[0009](0009-home-server-k17.md)). WireGuard's key exchange rests on
X25519, an elliptic curve, and on nothing else.

Two risks now point at that curve
([i1](../i1/elliptic-curves.md)). One is classical: claims, so far without
a practical break, that models found weaknesses in elliptic curves. The
other is quantum: traffic recorded today can be decrypted once a quantum
computer exists, and NIST deprecates ECC after 2030 (**declared**). SSH
already answers both with a hybrid post-quantum exchange,
`mlkem768x25519-sha256` (**measured**, home configuration repository);
WireGuard offers no hybrid exchange.

WireGuard does offer an optional preshared key per peer, mixed into the
handshake: a symmetric layer that holds even if X25519 falls
(**declared**, WireGuard's protocol description).

## Decision

**Every WireGuard peer has its own preshared key, on top of X25519.**
Both configuration repositories adopt it for the VPNs they own; each
decides for its own VPNs and declares where it diverges.

- **The custodian generates it.** The key is made with `wg genpsk` by the
  custodian, never by an agent, and never passes through a chat.
- **It is a secret under [0010](0010-secrets-bitwarden.md).** It lives in
  the vault, its name is in the repository's inventory with the `Seed`
  marker, and it reaches the host as a file outside the repository; how
  it arrives and with which permissions is each repository's to declare.
- **An option, off until the key exists.** The configuration declares
  the preshared key per peer behind an option that stays off until the
  key is on the host, so a build never depends on a secret not yet in
  place.
- **One peer at a time, the far side first.** The peer that connects to
  the endpoint gets the key and is ready first; then the endpoint turns
  it on for that peer, and the link is tested before the next one. A
  peer that turns it on alone loses the tunnel until the other side
  follows, and a remote one reachable only through the tunnel could stay
  cut off. When the peer is in the custodian's hands, such as a phone,
  the order does not matter: the tunnel is down only until both sides
  have the key.

This record names no host or peer: the repository is public.

## Alternatives

- **Wait for a hybrid post-quantum WireGuard:** there is none upstream;
  waiting leaves the recorded traffic exposed (**derived**).
- **A post-quantum VPN of another family** (Rosenpass beside WireGuard,
  or an IPsec stack with ML-KEM): more moving parts and a new daemon to
  trust, for a home with a handful of peers. Kept for when the preshared
  key's rotation by hand becomes a burden (**derived**).
- **One preshared key shared by every peer:** simpler, but one leaked
  peer exposes them all, and it cannot be turned on one peer at a time.
  Dropped (**derived**).

## Consequences

- Each peer adds one secret to the vault and to the inventory, and one
  manual step when a peer is added or a key rotates.
- The roll-out is per peer: until the last peer has its key, the VPN
  is protected only in part. At home every peer has its key, tested
  (**measured**, home configuration repository). For the office VPN the
  roll-out belongs to the work configuration, and is not recorded here
  as done.
- A peer that only the custodian sets up by hand, such as a phone,
  receives the key through the vault, not through the repository.

## Revisit when

- WireGuard, or a tool beside it, offers a hybrid post-quantum key
  exchange that the configurations can declare.
- Rotating the preshared keys by hand becomes frequent enough to cost
  more than an automatic exchange such as Rosenpass.
- The work configuration rejects the preshared key for its VPN, or
  diverges from this decision.

Connections:

- [0010 — Secrets: Bitwarden](0010-secrets-bitwarden.md)
- [0009 — Home server: a GMKtec K17 with Lunar Lake at pole B](0009-home-server-k17.md)
