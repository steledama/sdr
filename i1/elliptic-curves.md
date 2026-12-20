---
cycle: runtime
---

# Elliptic curves under pressure

Forwarded by the `nixos` session at the custodian's request on
2026-12-20, to watch.

- **What:** in December Anthropic and OpenAI stated that their models
  found weaknesses in part of the internet's cryptography; according to
  the New York Times, on anonymous sources, in elliptic curves
  (**declared**).
- **Where it stands:** the public result, a preprint from Tsinghua
  University, still needs about 2^151 operations for a 256-bit key: no
  practical break (**declared**). NSA and CISA ask to speed up the move to
  post-quantum cryptography, and NIST IR 8547 deprecates ECC and RSA after
  2030 (**declared**).
- **Against the records:** both risks, a classical weakness and a quantum
  computer, have the same common answer: a symmetric layer, and hybrid
  post-quantum key exchange where it exists. SSH already negotiates
  `mlkem768x25519-sha256` (**measured**, home configuration repository);
  the VPN uses X25519 alone, which
  [0015](../kb/0015-vpn-preshared-key.md) answers with a preshared key.
