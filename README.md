# Talentless Control

**An agent just checked 30 buttons. One got renamed, one disappeared and one appeared. What should the next message contain?**

This is a standalone example from our macOS fork of [Freefall](https://github.com/walidboulanouar/freefall), based on [67d3757](https://github.com/walidboulanouar/freefall/tree/67d375713405aab12cea4bc5eadab121d822af71). Run the same Python function we use to describe changes between two lists of controls.

## Try it

Use Python 3.11 or newer. No model, screen access or network connection required.

```sh
python3 demo.py
```

```text
Full 30 lines, 670 UTF-8 bytes
Changes 3 lines, 62 UTF-8 bytes
~ #2 button "Renamed" @1,2
+ #31 button "New" @1,31
- gone: #3
```

Change the second list in the script. An identical list yields a single line. A large change returns the entire list. The example measures the text of these fictional controls, including LF separators. Images, prompt overhead, inference cost and elapsed time are outside this measurement.

## A rename and a replacement look identical

Run `python3 identity.py`. Both examples start with `#1 Inbox` and `#2 Draft`. In the next snapshot the second button says “Review”.

| What happened to the record | Text diff | With a stable record key |
| --- | --- | --- |
| Same draft, new name | `~ #2 button "Review"` | Renamed at #2 |
| Another draft now occupies #2 | `~ #2 button "Review"` | Added at #2, removed from #2 |

A control reference tells you where the label appeared. To tell these histories apart the caller must supply an independent record key that is unique and stable within the same list. In [identity.py](identity.py), `compare` matches those keys before checking positions and labels. Missing or duplicate keys require a fresh read. Start a new baseline when the window, account or list changes.

The output describes observations. An “added” and a “removed” at the same slot describe one replacement. Treat them as a single observation when deciding what to do next. This example leaves the original [Freefall-derived function](demo.py) untouched. The [tests](test_identity.py) also cover a reorder and a replacement that keeps the label.

```sh
python3 -m unittest -v test_identity
```

See the same problem in a browser in [Snapshot lab](https://github.com/Talentless-Studio/talentless-browser).

The full Mac client, input controller and MCP server are outside this example. Credit to the Freefall contributors. See [MIT license](LICENSE).

## Inspect the fork

[control.patch](control.patch) contains the changes to the upstream app, protocol, Python package, tests and documentation. It keeps Freefall’s package and protocol names. The private Hub client is separate. Some features depend on a client advertising support. See [upstream contributions](CREDITS.md).

```sh
git clone https://github.com/walidboulanouar/freefall.git upstream
git -C upstream checkout --detach 67d375713405aab12cea4bc5eadab121d822af71
git -C upstream apply --check ../control.patch
```

These commands only check patch compatibility. Inspect the changes before enabling any screen, input or model integration. Use a disposable test account and synthetic screens.

---

[More open source from Talentless Studio](https://github.com/Talentless-Studio)
