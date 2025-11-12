from pathlib import Path
import subprocess
import json
import sys

# ===== CONFIG =====
ROOT_PATH = Path.cwd()                      # Script is in RevilToolset root
MOD_TO_GLTF = ROOT_PATH / "mod_to_gltf.cmd"
LMT_TO_GLTF = ROOT_PATH / "lmt_to_gltf.cmd"

# ===== GET TARGET FOLDER =====
if len(sys.argv) > 1:
    folder_path = Path(sys.argv[1]).resolve()
else:
    folder_path = Path(input("Enter path to folder containing .mod and .lmt files: ").strip()).resolve()

if not folder_path.is_dir():
    raise FileNotFoundError(f"Folder not found: {folder_path}")

# ===== PROCESS ALL .mod FILES =====
mod_files = sorted(folder_path.glob("*.mod"))
if not mod_files:
    raise FileNotFoundError("No .mod files found in the folder.")

for mod_path in mod_files:
    glb_path = mod_path.with_suffix('.glb')

    print(f"\n=== Processing {mod_path.name} ===")

    # STEP 1: Convert .mod -> .glb
    print(f"Converting {mod_path.name} to GLB...")
    subprocess.run([str(MOD_TO_GLTF), str(mod_path)], check=True)

    if not glb_path.is_file():
        print(f"Failed to find GLB for {mod_path.name}, skipping.")
        continue
    print(f"Found GLB: {glb_path.name}")

    # STEP 2: Find all .lmt files for this model
    lmt_files = sorted(folder_path.glob("*.lmt"))
    if not lmt_files:
        print(f"No .lmt files found for {mod_path.name}, skipping LMT batch.")
        continue

    # Generate nested batch.json
    batch_data = [[glb_path.name] + [f.name for f in lmt_files]]
    batch_json_path = folder_path / f"{glb_path.name}_batch.json"

    with batch_json_path.open("w", encoding="ascii") as f:
        json.dump(batch_data, f, separators=(',', ':'))
    print(f"Generated batch.json with {len(lmt_files)} LMT files.")

    # STEP 3: Run LMT batch conversion
    print("Running LMT batch conversion...")
    subprocess.run([str(LMT_TO_GLTF), str(batch_json_path)], check=True)

    # Check output
    out_path = glb_path.with_name(glb_path.stem + "_out.glb")
    if out_path.is_file():
        print(f"Success! Output file created: {out_path.name}")
    else:
        print(f"LMT conversion finished but output file not found for {mod_path.name}.")

print("\n=== All done! ===")