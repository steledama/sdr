---
status: proposed
---

# 0010 — Secrets: Bitwarden

- **Area:** secrets, configuration repositories

## Context

The NixOS configurations that follow these records (see
[0004](0004-nixos.md)), one for the home machines and one for the work
machines, need secrets: keys, tokens, passwords that a host or a service
reads at runtime. A repository declares *that* a secret exists and where
it lands on a host; the value must live somewhere else.

Without a shared rule, each repository grows its own habit: names that
drift, values that stay in the vault after the host that used them is
gone, a note that belongs to one repository filed next to another's. The
vault fills with entries nobody can account for, and the only way to
know what a repository needs is to read its code. That is knowledge in
the head, not in the world, and a mistake that is found only when a host
fails to start (see [0000](0000-human-centered-design.md)).

This record is the contract. Each configuration repository implements it
with its own tool and declares where it diverges. Here a *repository* is
always the git repository of a configuration; a restic repository, where
a backup lands, is not one, and its secrets follow the grammar below like
any other.

## Decision

**Bitwarden is the vault, and each configuration repository keeps its
secrets under one contract: a folder as the boundary, a grammar for the
names, an inventory in its knowledge base, and a check that the custodian
runs.** Home and work are separate Bitwarden accounts, so personal and
work secrets never share a vault (**declared**, by the custodian).

### The vault

- **The folder is the boundary.** Inside each account, every repository
  has one folder with the repository's own name, which holds every secret
  that repository uses, and nothing else. What a repository owns is what
  is in its folder.
- **The grammar of the names.** A name is `<host>/<what>` for a secret
  that belongs to one machine, or `<service>/<what>` for one that belongs
  to a service, whichever host runs it. The repository's prefixes are the
  hosts and services that its inventory declares, not a fixed string.
  There is no scope prefix such as "home/" or "work/": the account and
  the folder already say it, and a prefix would repeat them and drift
  from them.
- **The shape of a note.** A secret made of distinct values, such as an
  ID and a secret, is one note, and each value is a Bitwarden custom
  field of the hidden type. A copy of a file goes in the body of the
  note, byte for byte, so it can be compared by hash, even when the file
  joins several parts (a certificate followed by its key). A file too
  large for one note is split into numbered parts, joined back in order.
- **A password that a browser or an app fills is a login item.** It is a
  Bitwarden login item, with the user and the address, not the body of a
  secure note, so the browser can fill it; the same names, folder and
  inventory apply. Where the host keeps a reference file, the check
  compares the item's password with the first line of that file;
  otherwise the item is verified by name. This is the fourth shape,
  beside a copy of a file, its parts and hidden fields (**measured**, work
  configuration repository, conforming on 2026-12-10; **declared**, home
  configuration repository, whose login items are verified by name).
- **Organization collections are out of scope.** The contract covers the
  folders of a personal account only.

### The inventory

- **It is in the knowledge base, and it is the only list.** The
  repository's knowledge base node about secrets holds every name the
  repository expects. The code and the tool read it; there is no second
  list to keep in sync.
- **A marker says what the vault must hold.** The record defines the
  marker's meaning: a name that the vault must contain. Each repository
  declares the marker's form; both configurations use a line `Seed: sì`
  followed by the name in backticks. A marker without a name is an error
  of the inventory, not an entry to skip.
- **Placeholders expand from the node.** A name may contain placeholders
  for a host or for another set the node declares (for example, backup
  repositories); the node lists the members of each set and the rules of
  the expansion, so the full list of names is read from the node alone.
- **It says where a value can be compared.** Whether a host keeps a
  reference file for a name is a separate attribute of the entry, used
  only by the content check. It depends on the host, so the same note
  can be *conforming* on one host and *name only* on another: full
  coverage takes one run on every host that keeps a reference file.

### The check

- **The names are checked both ways.** The check compares the inventory
  with the vault and gives each name one outcome:
  - *conforming*: in the inventory and in the folder, and, where a
    reference file exists, with the same value;
  - *different*: in both, but the value differs from the reference file;
  - *missing*: in the inventory, with no entry in the folder;
  - *orphan*: an entry in the folder, with no name in the inventory;
  - *stray*: an entry outside every folder of the account whose name
    carries one of the repository's prefixes; an entry in any folder,
    another repository's included, is not reported, because one host can
    serve several repositories;
  - *name only*: in both, with no reference file to compare the value
    with;
  - *marker without a name*: an error of the inventory itself.
- **Exit codes.** 0 when everything conforms, 1 when there is any
  difference or an error of the inventory, 2 for a usage error or a missing
  prerequisite. A missing
  repository folder is a missing prerequisite: the tool exits with 2, and
  never reports the whole vault as orphan.
- **The custodian runs it.** Only the custodian runs the check, with the
  vault unlocked by the custodian. An agent does not run it and does not
  hold a session. The check starts with `bw sync` and ends with at least
  `bw lock`; a repository may also require `bw logout`.
- **Values never leave the pipe.** Values pass only through pipes: never
  in a command's arguments, never in a file. The report shows each name
  and its outcome; for a value it shows at most a fingerprint or a
  truncated hash.
- **Creating is separate from checking.** A repository may offer a mode
  that creates the missing notes. It is a separate mode, run on purpose
  by the custodian like the check, which itself stays read-only. The mode
  keeps four rules (**measured**, home configuration repository, which
  offers it since 2026-12-20):
  - it creates a note only for a name that the inventory marks as one
    the vault must hold, and only when the folder has no entry with that
    name;
  - it never overwrites or edits an entry that exists: a *different*
    value is the custodian's to resolve;
  - the value comes only through a pipe, from standard input or from the
    entry's reference file, never from the command's arguments;
  - after writing, it reads the note back and compares it with what it
    was given, and reports the outcome as the check does.

### Where the tool lives

This repository holds the contract, not the tool. Each configuration
repository writes its own implementation and declares in its knowledge
base where it diverges from this record.

This record names no host, service or note: the repository is public, and
a list of names is a map of the machines behind it.

## Alternatives

- **LastPass:** used, and left when it became paid (**measured**, from
  memory).
- **Chrome's password manager:** the most widespread, but an unacceptable
  vendor lock-in.
- **1Password:** excluded by the free-tier criterion (**derived**).
- **KeePassXC:** evaluated at the time, with clear advantages: a local
  file, `keepassxc-cli`, no service to trust. Dropped because it moves
  backup, sync, the phone app and the browser integration onto me, on
  the part of the setup that holds up all the rest of security; with
  Bitwarden that work is done by whoever maintains the service
  (**declared**, by the custodian).
- **pass, gopass:** built on GPG and git, with the same weakness on the
  phone and in the browser (**declared**, by the custodian).
- **sops-nix, agenix:** not an alternative to the vault but a tool of
  another layer. They encrypt secrets inside the repository to deliver
  them to the hosts, and they still need a seed outside it: a recovery
  key, a credential to clone. agenix was adopted in August 2025 and
  retired at the end of September 2025: the key to clone the private
  repository was encrypted inside the repository itself. The flaw was the
  design, a missing external seed, not the tool (**measured**). For now
  nothing is encrypted in the repository: the secrets are few and
  static, and the cost of age keys and re-encryption is higher than
  restoring them by hand (**declared**, home configuration repository,
  secrets management node).
- **Bitwarden's SSH key item:** not adopted for now. The item holds a
  private key, its public key and its fingerprint; the key cannot be
  edited after creation, import takes only OpenSSH or PKCS#8, and
  Bitwarden generates only Ed25519 keys (**measured**, Bitwarden help,
  «About SSH», read 2026-12-08). It exists for the SSH agent of the
  desktop app, so that ssh and git sign through the vault with no key on
  disk. Import re-serializes the key in OpenSSH format and stores a
  key protected by a passphrase decrypted: what comes back matches the
  file only for a key already in OpenSSH format, line endings aside
  (**derived**, from the import code of the Bitwarden SDK, not verified
  end to end). The contract wants a copy of a file byte for byte,
  compared by hash, and a secure note keeps it; the home configuration
  does not use the desktop agent (**declared**, home configuration
  repository). How to create the item with `bw` is not documented.
- **A scope prefix in the names** ("home/", "work/"): dropped, because
  separate accounts and folders already carry the scope.
- **A fixed prefix per repository:** dropped, because one host can serve
  several repositories; the prefixes are the hosts and services the
  inventory declares.
- **A second list next to the code** (a separate secrets file read by the
  tool): dropped, because two lists drift; the knowledge base node is the
  one list.
- **One shared tool in this repository:** dropped, because the two
  configurations are maintained apart and their hosts differ; the
  contract is shared, the implementation is not.

Bitwarden is chosen because it brings together a free tier, a lighter
lock-in and a complete command-line client, which the check needs. One
more criterion weighs on the choice: the same vault has to serve people
who are not technical, because I recommend it to others and have brought
it to work in place of passwords on paper. Mature clients for the phone
and the browser matter as much as the command line (**declared**, by
the custodian). Today Bitwarden is the balanced choice, and the one that
works at once.

## Consequences

- The vault is not the desktop's keyring. GNOME's own is
  `gnome-keyring`, the secret service for the secrets that applications
  store on their own (Chromium's encryption key, for one), and the login
  unlocks it: the password typed in GDM reaches PAM (**measured** by the
  `nixos` session in the journal of `luna`, `deck` and `game`,
  2027-01-02). It was the same keyring under COSMIC. Seahorse ("Passwords and Keys"), its graphical manager, left the home on
  2026-12-25 (`nixos` commit e15f339): the keyring works without it, and
  the rare look inside it is `nix run nixpkgs#seahorse`. If it is needed
  often, it comes back.
- Each configuration repository gains a knowledge base node with the
  inventory, a tool that implements the check, and its divergences
  declared.
- Moving a secret means moving its entry into the folder and its name
  into the inventory; dropping a host means its orphans show up at the
  next check.
- The content check covers only the secrets that a host keeps a reference
  file for: the rest is verified by name, not by value.
- A note of the repository filed in a personal folder is not seen: the
  stray check looks only outside every folder. An accepted limit.
- The check depends on the custodian's unlocked vault, so it runs when
  the custodian decides, not on a schedule.

## Revisit when

- Both configuration repositories pass the check with no divergence left
  undeclared, each in its alignment with these records (see the README,
  «Decisions, not a list»): the record moves to `accepted`.
- A secret has to be read by a machine without the custodian (a
  bootstrap, an unattended host): the rule that only the custodian
  unlocks the vault no longer holds.
- There are more hosts, reinstalls become frequent, or new static secrets
  appear: encrypting them in the repository with sops-nix or agenix,
  seeded from the vault, comes back on the table.
- Another option brings together a free tier, a lighter lock-in, a
  complete command-line client and mature clients for the phone and the
  browser.
- Hosting the vault at home becomes worth it: Vaultwarden, a compatible
  server, keeps the same clients and the same contract.
- Bitwarden changes its terms or its command-line client in a way that
  breaks the check.
- SSH keys should leave the disk and be used through an agent, or the
  SSH key item gives back a file byte for byte and can be created from
  the command line: the item comes back on the table.

Connections:

- [0004 — NixOS, with flakes and Home Manager](0004-nixos.md)
- [0000 — Human-centered design as the criterion](0000-human-centered-design.md)
