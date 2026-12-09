"""Run the fictional introduction rounds used in the report (Python 3)."""


def solve(domains, viewer_order):
    """Return the first complete assignment, its trace and candidate checks."""
    assigned = {}
    trace = []
    checks = 0

    def search(index):
        nonlocal checks
        if index == len(viewer_order):
            return True
        viewer = viewer_order[index]
        for candidate in domains[viewer]:
            checks += 1
            if candidate in assigned.values():
                trace.append(f"Skip {viewer} -> {candidate} (already used)")
                continue
            assigned[viewer] = candidate
            trace.append(f"Try  {viewer} -> {candidate}")
            if search(index + 1):
                return True
            del assigned[viewer]
            trace.append(f"Undo {viewer} -> {candidate}")
        return False

    found = search(0)
    return (assigned if found else None), trace, checks


if __name__ == "__main__":
    domains = {"V1": ("A", "B"), "V2": ("A",)}
    cases = [
        ("Fixed order", domains, list(domains)),
        ("Smallest initial domain first", domains, sorted(domains, key=lambda v: len(domains[v]))),
        ("Both require A", {"V1": ("A",), "V2": ("A",)}, list(domains)),
    ]
    for index, (name, options, order) in enumerate(cases):
        if index:
            print()
        assignment, steps, checks = solve(options, order)
        print(f"{name} | {checks} candidate checks")
        for step in steps:
            print(step)
        if assignment is None:
            print("Result: no complete assignment")
        else:
            print("Result:", ", ".join(f"{v} -> {assignment[v]}" for v in sorted(assignment)))
