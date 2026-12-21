---
title: .gitconfig Format
genre: dev-tools
---

## File Locations

| Scope    | Path                          | Flag         |
|----------|-------------------------------|--------------|
| System   | `/etc/gitconfig`              | `--system`   |
| Global   | `~/.gitconfig` or `~/.config/git/config` | `--global` |
| Local    | `.git/config` (per repo)      | `--local`    |
| Worktree | `.git/config.worktree`        | `--worktree` |

Lower scopes override higher ones.

## Syntax

```ini
[section]
    key = value

[section "subsection"]
    key = value
```

- Section names are case-insensitive; subsection names are case-sensitive.
- Values are separated from keys by `=`.
- Indentation is conventional (tabs), not required.
- Comments: `#` or `;` to end of line.

## Common Sections

### `[user]`

```ini
[user]
    name        = Your Name
    email       = you@example.com
    signingkey  = <GPG key ID>
    useConfigOnly = false   # forbid guessing user from system when true
```

### `[core]`

```ini
[core]
    editor           = vim
    pager            = less
    autocrlf         = input      # true | false | input
    eol              = lf         # lf | crlf | native
    whitespace       = fix        # warn | error | fix | trailing-space,space-before-tab
    filemode         = true
    symlinks         = true
    ignorecase       = false
    quotepath        = true       # quote non-ASCII paths
    longpaths        = false      # Windows: enable >260-char paths
    excludesfile     = ~/.gitignore_global
    attributesfile   = ~/.gitattributes_global
    hooksPath        = .githooks
    compression      = -1         # zlib level: -1 (default) … 9
    loosecompression = 0
    abbrev           = 7          # minimum SHA abbreviation length
    logallrefupdates = true       # true | false | always
    trustctime       = true
    checkstat        = default    # default | minimal
    preloadindex     = true
    untrackedcache   = true
    fsmonitor        = true       # path to fsmonitor hook, or true for built-in
    bare             = false
    worktree         = <path>     # override GIT_WORK_TREE
```

### `[init]`

```ini
[init]
    defaultBranch = main
```

### `[alias]`

```ini
[alias]
    st  = status
    co  = checkout
    br  = branch
    lg  = log --oneline --graph --decorate --all
    unstage = reset HEAD --
```

### `[pull]`

```ini
[pull]
    rebase     = true     # true | false | merges
    ff         = true     # true | false | only
    octopus    = false    # allow octopus merges on pull
    twohead    = ort      # merge strategy: ort | recursive | resolve
```

### `[push]`

```ini
[push]
    default           = current   # nothing | current | upstream | simple | matching
    autoSetupRemote   = true
    followTags        = false     # push annotated tags reachable from pushed commits
    recurseSubmodules = check     # check | on-demand | only | no
    gpgSign           = if-asked  # true | false | if-asked
```

### `[fetch]`

```ini
[fetch]
    prune              = true
    pruneTags          = false
    parallel           = 0        # 0 = use submodule.fetchJobs; N = N parallel fetches
    recurseSubmodules  = on-demand  # yes | on-demand | no
    showForcedUpdates  = true
    writeCommitGraph   = false
    negotiationAlgorithm = consecutive  # consecutive | skipping | noop | default
    output             = full     # full | compact
```

### `[merge]`

```ini
[merge]
    tool          = vimdiff
    ff            = false        # true | false | only
    conflictstyle = diff3        # merge | diff3 | zdiff3
    stat          = true         # show diffstat after merge
    log           = 20           # N commits in merge message, or false
    verbosity     = 2            # 0–5
    renameLimit   = 1000
    renormalize   = false        # re-apply clean filter on three-way merge
    branchdesc    = false        # add branch descriptions to merge message
```

### `[rebase]`

```ini
[rebase]
    autoStash              = true
    autoSquash             = true
    updateRefs             = true
    stat                   = false    # show diffstat after rebase
    missingCommitsCheck    = warn     # ignore | warn | error
    instructionFormat      = %s       # todo-list line format
    abbreviateCommands     = false    # use short command names in todo list
    rescheduleFailedExec   = false    # re-insert failed exec commands
    backend                = merge    # apply | merge
```

### `[diff]`

```ini
[diff]
    tool            = vimdiff
    algorithm       = histogram     # myers | minimal | patience | histogram
    colorMoved      = default       # no | default | plain | blocks | zebra | dimmed-zebra
    colorMovedWS    = no            # no | ignore-space-at-eol | ignore-space-change | ...
    mnemonicprefix  = false         # a/ b/ → i/ w/ c/ o/ prefixes
    renames         = true          # true | false | copy (detect copies too)
    renameLimit     = 1000
    wordRegex       = <regex>       # word boundary for --word-diff
    submodule       = short         # short | log | diff
    indentHeuristic = true
    context         = 3             # lines of context
    orderFile       = <path>        # reorder diff output by file pattern
    external        = <cmd>         # external diff driver
    ignoreSubmodules = none         # none | untracked | dirty | all
    noprefix        = false
    relative        = false
    statGraphWidth  = 0             # width of --stat graph column
```

### `[color]`

```ini
[color]
    ui          = auto    # always | never | auto (master switch)
    diff        = auto
    status      = auto
    branch      = auto
    interactive = auto
    grep        = auto
    pager       = true    # pipe color codes to pager
    advice      = true
    remote      = auto
```

### `[commit]`

```ini
[commit]
    template    = ~/.gitmessage
    gpgSign     = false
    verbose     = false     # show diff in editor when composing message
    cleanup     = default   # default | whitespace | verbatim | scissors | strip
    status      = true      # include status in editor
```

### `[tag]`

```ini
[tag]
    sort              = -version:refname   # sort order for git tag -l
    gpgSign           = false
    forceSignAnnotated = false
```

### `[log]`

```ini
[log]
    date           = iso         # relative | local | iso | iso-strict | rfc | short | raw
    decorate       = short       # short | full | no
    abbrevCommit   = true
    follow         = false       # follow renames with single-file log
    showSignature  = false
    mailmap        = true
    graphColors    = blue,yellow,cyan,magenta,green,red
```

### `[status]`

```ini
[status]
    short              = false
    branch             = true
    showUntrackedFiles = normal   # no | normal | all
    submoduleSummary   = false
    aheadBehind        = true
    showStash          = false
    relativePaths      = true
    renames            = true     # true | false | copies
```

### `[stash]`

```ini
[stash]
    showPatch           = false
    showStat            = true
    showIncludeUntracked = false
```

### `[rerere]`

```ini
[rerere]
    enabled    = true    # reuse recorded resolution of conflicts
    autoupdate = false   # auto-stage rerere-resolved files
```

### `[gpg]`

```ini
[gpg]
    program = gpg      # path to GPG binary
    format  = openpgp  # openpgp | x509 | ssh
```

### `[submodule]`

```ini
[submodule]
    recurse    = false
    fetchJobs  = 0       # 0 = number of CPUs
    alternateLocation = no  # no | superproject
```

### `[gc]`

```ini
[gc]
    auto             = 6700   # loose object threshold before auto-gc; 0 = off
    autoPackLimit    = 50
    pruneExpire      = 2.weeks.ago
    worktreePruneExpire = 3.months.ago
    aggressiveDepth  = 50
    aggressiveWindow = 250
    writeCommitGraph = false
```

### `[pack]`

```ini
[pack]
    threads       = 0         # 0 = number of CPUs
    deltaCacheSize = 256m
    windowMemory  = 0         # 0 = unlimited
    compression   = -1        # -1 = core.compression
    indexVersion  = 2         # 1 | 2
    useBitmaps    = true
    writeBitmaps  = true
```

### `[transfer]`

```ini
[transfer]
    fsckObjects      = false   # verify object integrity on receive/send
    unpackLimit      = 100
    advertiseSID     = false
```

### `[receive]`

```ini
[receive]
    denyNonFastForwards = false
    denyDeletes         = false
    denyDeleteCurrent   = refuse   # refuse | warn | ignore
    denyCurrentBranch   = refuse   # refuse | warn | updateInstead | ignore
    fsckObjects         = false
    unpackLimit         = 100
    maxInputSize        = 0        # 0 = unlimited
```

### `[credential]`

```ini
[credential]
    helper      = osxkeychain   # store | cache | osxkeychain | manager
    username    = your-username
    useHttpPath = false          # use full URL as credential key when true
```

### `[http]`

```ini
[http]
    proxy           = http://proxy.example.com:8080
    noProxy         = localhost,127.0.0.1
    sslVerify       = true
    sslCert         = ~/.ssl/client.crt
    sslKey          = ~/.ssl/client.key
    sslCAInfo       = /etc/ssl/certs/ca-bundle.crt
    sslCAPath       = /etc/ssl/certs/
    sslBackend      = openssl    # openssl | schannel
    cookieFile      = ~/.gitcookies
    postBuffer      = 524288000  # bytes; increase for large pushes
    lowSpeedLimit   = 1000       # bytes/sec below which transfer is considered slow
    lowSpeedTime    = 10         # seconds at lowSpeedLimit before aborting
    maxRequestBuffer = 10m
    followRedirects = true       # true | false | initial
    version         = 2          # HTTP version: 1 | 2
    extraHeader     = Authorization: Bearer <token>
    userAgent       = git/2.x.y
```

### `[url]` (rewrite)

```ini
[url "git@github.com:"]
    insteadOf = https://github.com/
```

### `[include]` / `[includeIf]`

```ini
[include]
    path = ~/.gitconfig_work

[includeIf "gitdir:~/work/"]
    path = ~/.gitconfig_work

[includeIf "onbranch:main"]
    path = ~/.gitconfig_main
```

`includeIf` conditions: `gitdir:`, `gitdir/i:` (case-insensitive), `onbranch:`, `hasconfig:`.

### `[remote "<name>"]`

```ini
[remote "origin"]
    url     = git@github.com:user/repo.git
    pushurl = git@github.com:user/repo.git   # separate URL for push
    fetch   = +refs/heads/*:refs/remotes/origin/*
    tagOpt  = --no-tags   # --tags | --no-tags (default: auto)
    prune   = false       # auto-prune stale remote refs on fetch
    mirror  = false       # true = mirror mode (bare repos)
```

### `[branch]` (global defaults)

```ini
[branch]
    autoSetupMerge   = true    # true | false | always
    autoSetupRebase  = never   # never | local | remote | always
    sort             = -committerdate
```

### `[branch "<name>"]` (per-branch)

```ini
[branch "main"]
    remote  = origin
    merge   = refs/heads/main
    rebase  = true
    pushRemote = origin       # override push.default remote for this branch
    description = "…"
```

### `[advice]`

```ini
[advice]
    pushUpdateRejected    = true
    pushNonFFCurrent      = true
    pushNonFFMatching     = true
    pushAlreadyExists     = true
    pushFetchFirst        = true
    pushNeedsForce        = true
    statusAheadBehind     = true
    statusHints           = true
    statusUoption         = true
    commitBeforeMerge     = true
    resolveConflict       = true
    implicitIdentity      = true
    detachedHead          = true
    checkoutAmbiguousRemoteBranchName = true
    amWorkDir             = true
    rmHints               = true
    addEmbeddedRepo       = true
    ignoredHook           = true
    waitingForEditor      = true
    nestedTag             = true
    submoduleAlternateErrorStrategyDie = true
    addIgnoredFile        = true
    skippedCherryPicks    = true
```

### `[apply]`

```ini
[apply]
    whitespace      = fix      # nowarn | warn | fix | error | error-all
    ignoreWhitespace = false
```

### `[blame]`

```ini
[blame]
    ignoreRevsFile      = .git-blame-ignore-revs
    markIgnoredLines    = false   # mark lines attributed to ignored commits with '?'
    markUnblamableLines = false   # mark uninferrable lines with '*'
    coloring            = repeatedLines  # highlightRecent | repeatedLines
    date                = iso
```

### `[checkout]`

```ini
[checkout]
    defaultRemote           = origin
    guess                   = true    # guess remote branch on checkout
    workers                 = 0       # parallel workers for sparse checkout; 0 = CPUs
    thresholdForParallelism = 100
```

### `[clean]`

```ini
[clean]
    requireForce = true   # refuse to run without -f, -i, or -n
```

### `[clone]`

```ini
[clone]
    defaultRemoteName    = origin
    filterSubmodules     = false
    rejectShallow        = false
```

### `[column]`

```ini
[column]
    ui      = never    # always | never | auto — lay out output in columns
    branch  = never
    status  = never
    tag     = never
```

### `[format]`

```ini
[format]
    pretty          = oneline   # format string or named format
    suffix          = .patch
    numbered        = auto      # auto | always | never
    headers         =           # extra mail headers
    subjectprefix   = PATCH
    outputDirectory =           # default output dir for format-patch
    coverLetter     = auto      # auto | always | never
    coverFromDescription = auto
    signOff         = false
    thread          = shallow   # shallow | deep | false
    signature       = Git v2.x.y
    signatureFile   =
    notes           = false
    to              =
    cc              =
```

### `[grep]`

```ini
[grep]
    lineNumber    = true
    column        = false
    extendedRegexp = false
    patternType   = default   # default | basic | extended | perl | fixed
    threads       = 0         # 0 = CPUs
    fullName      = false
    fallbackToNoIndex = false
```

### `[help]`

```ini
[help]
    browser      = firefox
    format       = web         # man | info | web | html
    autoCorrect  = 0           # 0 = off; N = wait N tenths of a second then run
    htmlPath     =             # override built-in HTML path
```

### `[interactive]`

```ini
[interactive]
    diffFilter = delta --color-only   # pipe diff through this command in interactive mode
    singleKey  = false                # no need to press Enter after single-char input
```

### `[mailmap]`

```ini
[mailmap]
    file = .mailmap
    blob = HEAD:.mailmap
```

### `[notes]`

```ini
[notes]
    displayRef  = refs/notes/commits   # extra refs shown by git log
    rewriteRef  = refs/notes/commits   # refs rewritten during rebase/amend
    rewriteMode = concatenate          # concatenate | overwrite | cat_sort_uniq
```

### `[protocol]`

```ini
[protocol]
    version = 2    # wire protocol version: 0 | 1 | 2 (2 is fastest)
    allow   = always  # per-protocol: always | never | user
```

### `[sendemail]`

```ini
[sendemail]
    smtpServer      = smtp.gmail.com
    smtpServerPort  = 587
    smtpEncryption  = tls      # ssl | tls
    smtpUser        = you@example.com
    smtpPass        = <password>
    from            = Your Name <you@example.com>
    to              = patches@lists.example.org
    cc              =
    signedOffByCc   = true     # auto-cc addresses in Signed-off-by lines
    chainReplyTo    = false    # send as a flat series, not nested replies
    thread          = true
    suppressCc      = self     # self | author | sob | cc | cccmd | body | bodycc | all
    suppressFrom    = false
    annotate        = false
    confirm         = auto     # always | never | cc | compose | auto
    transferEncoding = auto    # 7bit | 8bit | quoted-printable | base64 | auto
```

### `[uploadpack]`

```ini
[uploadpack]
    allowFilter         = false   # enable partial clone / lazy fetch
    allowAnySHA1InWant  = false
    allowReachableSHA1InWant = false
    allowTipSHA1InWant  = false
    hideRefs            =         # hide refs from ls-remote / fetch
    packObjectsHook     =         # wrap git pack-objects with this command
```

### `[versionsort]`

```ini
[versionsort]
    suffix           = -pre -rc   # space-separated; treated as pre-release markers
    prereleaseSuffix = -pre -rc   # alias for suffix
```

### `[web]`

```ini
[web]
    browser = firefox   # browser for git web--browse (help, instaweb)
```

### `[worktree]`

```ini
[worktree]
    guessRemote = false   # guess remote branch when adding a worktree
```

## Value Types

| Type    | Examples                        |
|---------|---------------------------------|
| bool    | `true`, `false`, `yes`, `no`, `on`, `off` |
| int     | `0`, `1024`, `1k`, `1m`, `1g`   |
| color   | `normal`, `black`, `red`, `green`, `yellow`, `blue`, `magenta`, `cyan`, `white`, `bold`, `dim`, `ul`, `blink`, `reverse` |
| path    | `~/foo`, `/abs/path`            |

## CLI Quick Reference

```sh
git config --global user.name "Your Name"
git config --global --edit          # open in editor
git config --list --show-origin     # show all values + source file
git config --get section.key
git config --unset section.key
```

```sh
export GIT_EDITOR=nvim
export GIT_PAGER=less
```
