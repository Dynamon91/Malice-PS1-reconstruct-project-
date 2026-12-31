"""Lossless palette-index compression of exact native 16-bit texture words."""
def write_indexed(out,name,words):
 if not words or any(not 0<=w<=65535 for w in words):raise ValueError('invalid VRAM words')
 palette=sorted(set(words))
 if len(palette)>256:raise ValueError('texture needs more than 256 indexed words')
 lookup={w:i for i,w in enumerate(palette)}
 indices=[lookup[w] for w in words]
 out.write(f'static const uint16_t {name}_palette[{len(palette)}] __attribute__((aligned(4)))={{\n')
 for i in range(0,len(palette),16):out.write(','.join(f'0x{v:04x}' for v in palette[i:i+16])+',\n')
 out.write('};\n')
 out.write(f'static const uint8_t {name}_indices[{len(indices)}] __attribute__((aligned(4)))={{\n')
 for i in range(0,len(indices),24):out.write(','.join(f'0x{v:02x}' for v in indices[i:i+24])+',\n')
 out.write('};\n')
