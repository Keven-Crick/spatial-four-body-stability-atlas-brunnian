#!/usr/bin/env python3
"""Offline stdlib verifier for the spatial four-body stability atlas & non-Borromean Brunnian w^3 link."""
import hashlib, json, pathlib, sys

REPRO = pathlib.Path(__file__).resolve().parent

def sha256_file(p: pathlib.Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()

def matmul(A, B):
    return (
        (A[0][0]*B[0][0] + A[0][1]*B[1][0], A[0][0]*B[0][1] + A[0][1]*B[1][1]),
        (A[1][0]*B[0][0] + A[1][1]*B[1][0], A[1][0]*B[0][1] + A[1][1]*B[1][1]),
    )

def main() -> int:
    sums = REPRO / "SHA256SUMS"
    checked = 0
    for ln in sums.read_text(encoding="utf-8").splitlines():
        if not ln.strip():
            continue
        digest, name = ln.split(None, 1)
        target = REPRO / name.lstrip("./")
        assert target.is_file(), f"Missing {name}"
        assert sha256_file(target) == digest, f"SHA-256 mismatch: {name}"
        checked += 1
    # Independently verify SL(2,Z) modular representation & determinant 1296 of w^3
    gens = {
        "s1":  ((1, 1), (0, 1)),
        "s1i": ((1, -1), (0, 1)),
        "s2":  ((1, 0), (-1, 1)),
        "s2i": ((1, 0), (1, 1)),
    }
    w = ["s1","s2","s1i","s2i","s1","s2i","s1i","s2","s1","s2i"]
    M = ((1, 0), (0, 1))
    for g in w:
        M = matmul(M, gens[g])
    assert M == ((7, 3), (9, 4)), f"Unexpected rho(w): {M}"
    M3 = matmul(matmul(M, M), M)
    assert M3 == ((829, 360), (1080, 469)), f"Unexpected rho(w^3): {M3}"
    det_link = abs((M3[0][0] + M3[1][1]) - 2)
    assert det_link == 1296, f"Expected det 1296, got {det_link}"
    # Verify region.json & cells.json load cleanly
    assert json.loads((REPRO / "region.json").read_text(encoding="utf-8"))
    assert json.loads((REPRO / "cells.json").read_text(encoding="utf-8"))
    print(f"PASS verify_all (spatial-four-body-stability-atlas-brunnian): {checked} repro files verified, rho(w^3) det=1296 confirmed.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
