import sys
from textures.pack_reader import TexturePackReader

if len(sys.argv) < 2:
    print("Usage: check_pack.py <path-to-pack.zip>")
    sys.exit(2)

path = sys.argv[1]
print(f"Checking pack: {path}")
reader = TexturePackReader(path)
reader.load()
print("Is bedrock pack:", reader.is_bedrock)
print("Total textures:", reader.texture_count)

candidates = ["redstone_dust_dot", "redstone_dust_line0", "redstone_dust_line", "redstone_dust_cross", "redstone_dust_cross_on", "redstone_dust_dot_on"]
for n in candidates:
    print(n, "->", "present" if reader.has_texture(n) else "missing")

# Show any textures that contain 'redstone' or 'redstone_dust'
found = [n for n in reader.texture_names if 'redstone' in n]
print('\nAll textures containing "redstone":')
for n in found:
    print(' -', n)
