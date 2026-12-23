"""Read the final numbers of a CP2K output."""
import re


def read(path):
    """Return a dict with energy (Ha), moment, electrons, steps, converged, ended."""
    result = dict(energy=None, moment=None, abs_moment=None, electrons=None, steps=None, converged=False, ended=False)
    try:
        with open(path) as f:
            text = f.read()
    except FileNotFoundError:
        return result

    def last(pattern):
        found = re.findall(pattern, text)
        return found[-1] if found else None

    e = last(r"ENERGY\| Total FORCE_EVAL.*?(-?\d+\.\d+)\s*\n")
    m = last(r"Integrated spin density:\s+(-?\d+\.\d+)")
    a = last(r"Integrated absolute spin density:\s+(-?\d+\.\d+)")
    n = last(r"Electronic density on regular grids:\s+(-?\d+\.\d+)")
    s = last(r"SCF run converged in\s+(\d+) steps")
    result.update(energy=float(e) if e else None, moment=float(m) if m else None, abs_moment=float(a) if a else None,
                  electrons=-float(n) if n else None, steps=int(s) if s else None, converged=s is not None,
                  ended="PROGRAM ENDED AT" in text)
    return result
