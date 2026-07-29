import os
import sys
import tempfile
import json
from PIL import Image
sys.path.insert(0, r'c:\Users\Jaakko\Desktop\.jakke\MC2CS')
from textures.pack_reader import TexturePackReader
from textures.material_generator import MaterialGenerator

outdir = tempfile.mkdtemp(prefix='mctocs_test_')
packdir = os.path.join(outdir, 'pack')
os.makedirs(os.path.join(packdir, 'assets', 'minecraft', 'textures', 'block'), exist_ok=True)
with open(os.path.join(packdir, 'pack.mcmeta'), 'w', encoding='utf-8') as f:
    json.dump({'pack': {'pack_format': 12, 'description': 'test pack'}}, f)
for name in ['grass_block_side', 'grass_block_side_overlay', 'lever', 'cobblestone']:
    img = Image.new('RGBA', (16, 16), (255, 0, 0, 255))
    if name == 'grass_block_side_overlay':
        img = Image.new('RGBA', (16, 16), (0, 0, 0, 128))
    img.save(os.path.join(packdir, 'assets', 'minecraft', 'textures', 'block', name + '.png'))
reader = TexturePackReader(packdir)
reader.load()
used_blocks = {'minecraft:grass_block_side', 'minecraft:lever'}
out = os.path.join(outdir, 'out')
os.makedirs(out, exist_ok=True)
mat_gen = MaterialGenerator(reader)
mat_map = mat_gen.export_to_addon(out, 'testmap', used_blocks=used_blocks, texture_size=16)
print('texture_names:', sorted(reader.texture_names))
print('exported materials:', sorted(mat_map.items()))
print('grass_block_side_overlay exported?', 'grass_block_side_overlay' in mat_map)
print('grass_block_side material:', mat_map.get('grass_block_side'))
print('lever material:', mat_map.get('lever'))
print('generated files:', sorted(os.listdir(os.path.join(out, 'materials', 'testmap'))))
print('test output dir:', out)
