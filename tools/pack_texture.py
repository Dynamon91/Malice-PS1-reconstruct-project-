"""Lossless 16-bit pixel RLE, shared by native texture generators.
Packet count in low 15 bits; high bit = repeat next pixel, else literal pixels.
"""
def pack_words(pixels):
    p=list(map(int,pixels)); out=[]; i=0
    def run(i):
        j=i+1
        while j<len(p) and j-i<32767 and p[j]==p[i]:j+=1
        return j-i
    while i<len(p):
        n=run(i)
        if n>=3:
            out.extend((0x8000|n,p[i])); i+=n
        else:
            start=i; i+=n
            while i<len(p) and i-start<32765:
                n=run(i)
                if n>=3:break
                i+=n
            out.append(i-start);out.extend(p[start:i])
    return out

def write_packed(f,name,pix):
    w=pack_words(pix)
    f.write(f'static const uint16_t {name}[{len(w)}] __attribute__((aligned(4)))={{\n')
    for i in range(0,len(w),16): f.write(','.join('0x%04x'%v for v in w[i:i+16])+',\n')
    f.write('};\n')
