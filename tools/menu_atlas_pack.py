"""Pack the existing 256x256 menu RGB555 words into bounded lossless strips.
The original pixel values (including bit 15), row order and UVs are untouched.
"""
import re,sys
from pathlib import Path
from pack_texture import write_packed

MENU_ROWS=(56,56,56,56,32)
def write_menu_atlas(f,pixels):
    pixels=list(map(int,pixels))
    assert len(pixels)==256*256 and all(0<=word<=65535 for word in pixels)
    f.write('/* Existing native menu atlas, lossless VRAM-word strips; unchanged art/UVs. */\n')
    offset=0
    for i,rows in enumerate(MENU_ROWS):
        n=256*rows
        write_packed(f,f'menu_atlas_strip{i}',pixels[offset:offset+n]);offset+=n
    assert offset==len(pixels)
    f.write('static const PackedTexture menu_atlas_strips[5]={\n')
    for i in range(len(MENU_ROWS)):f.write(f' PACKED_TEXTURE(menu_atlas_strip{i}),\n')
    f.write('};\nstatic const uint8_t menu_atlas_rows[5]={56,56,56,56,32};\n')

def raw_atlas(s):
    m=re.search(r'static const uint16_t menu_atlas_tex\[65536\].*?\{(.*?)\};',s,re.S)
    assert m
    words=[int(v,16) for v in re.findall(r'0x[0-9a-fA-F]{4}',m.group(1))]
    assert len(words)==65536
    return words,s[m.end():].lstrip('\n')

if __name__=='__main__':
    source,dest=map(Path,sys.argv[1:]);words,macros=raw_atlas(source.read_text())
    with dest.open('w') as f:
        write_menu_atlas(f,words);f.write(macros)
