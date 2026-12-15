import os

ENTRY = 'FACE-LOCK (veto/validate/persist): FACE+STYLE verbatim, edit [slots] only; S1=ref+seed for S2-S3.\nFACE Jun,28: long oval 3:5 w:l; monolid eyes,gap=1.2 eye-widths; straight brows,4mm scar in R brow; nose bent L at bridge,flat tip; mouth,2mm tooth gap,slight grin; pale pored freckled skin; black buzz,straight hairline,L-ear notch.\nSTYLE/LIGHT: 35mm editorial photo,grain; palette teal/ochre/cream only; key cam-L 45° 3:1 4500K,warm rim cam-R,soft contrast,teal shadows.\nUSE [CAM=85mm eye-lvl] FACE [POSE=3/4,gaze lens][WARDROBE=cream shirt][SCENE=teal wall] STYLE. No extra people/text/new hair/plastic skin/bad hands.\nS1 close-up teal wall. S2 wide ochre workshop,fixing bike,rust apron,35mm. S3 outdoor market walking,teal coat+bag,50mm.\nCHECK: overlay S1 50%—scar/nose/tooth-gap align; eye gap 1.2; ear notch; shadow→R; 3 colours only; grain+pores; 5-finger hands.\nFAIL: FACE fail=reject,never edit FACE; regen same ref/seed,reword [SCENE] only; max3 gens=kill scene. Reuse: replace FACE only.'


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Guard: gate is 1-1000 chars; read back and verify byte-identical.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY and 1 <= len(written) <= 1000, len(written)
    # Second guard: raw bytes on disk must match ENTRY's UTF-8 encoding
    # exactly (catches stray trailing newline / encoding drift).
    with open(path, "rb") as f:
        raw = f.read()
    if raw != ENTRY.encode("utf-8"):
        raise ValueError(f"entry.txt bytes differ from ENTRY ({len(raw)} bytes)")


if __name__ == "__main__":
    main()
