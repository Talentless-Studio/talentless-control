def changes(before: list[str] | None, now: list[str] | None) -> list[str] | None:
    """The element list as an agent needs it: whole the first time, then only what changed since its last look.
    A line starts with the element's own number, which stays with it, so gone, new and changed lines tell all."""
    if now is None or before is None:
        return now
    old = {line.split(" ", 1)[0]: line for line in before}
    new = {line.split(" ", 1)[0]: line for line in now}
    out = [("~ " if n in old else "+ ") + line for n, line in new.items() if old.get(n) != line]
    if gone := [n for n in old if n not in new]:
        out.append("- gone: " + " ".join(gone))
    if len(out) > max(12, len(now) * 2 // 3):
        return now  # another screen: the whole list reads better
    return out or ["(no change)"]

def test_changes_are_whole_once_then_short():
    before = [f'#{n} button "B{n}" @1,{n}' for n in range(1, 31)]
    assert changes(None, before) is before
    assert changes(before, before) == ["(no change)"]
    after = [before[0], '#2 button "Renamed" @1,2', *before[3:], '#31 button "New" @1,31']
    assert changes(before, after) == ['~ #2 button "Renamed" @1,2', '+ #31 button "New" @1,31', "- gone: #3"]
    other = [f'#{n} button "C{n}" @1,{n}' for n in range(40, 70)]
    assert changes(before, other) is other

if __name__ == "__main__":
    test_changes_are_whole_once_then_short()
    before = [f'#{n} button "B{n}" @1,{n}' for n in range(1, 31)]
    after = [before[0], '#2 button "Renamed" @1,2', *before[3:], '#31 button "New" @1,31']
    delta = changes(before, after)
    for title, rows in [('Full', after), ('Changes', delta)]:
        print(title, len(rows), 'lines,', len(chr(10).join(rows).encode()), 'UTF-8 bytes')
    print(*delta, sep=chr(10))
