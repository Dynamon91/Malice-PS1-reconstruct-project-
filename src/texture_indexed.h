#ifndef TEXTURE_INDEXED_H
#define TEXTURE_INDEXED_H
#include <stdint.h>
#include <stddef.h>
/* Lossless 8-bit dictionary of exact 16-bit VRAM words. */
typedef struct {
 const uint16_t *palette;
 const uint8_t *indices;
 size_t palette_count, index_count;
} IndexedTexture;
#define INDEXED_TEXTURE(x) {x##_palette,x##_indices,sizeof(x##_palette)/sizeof((x##_palette)[0]),sizeof(x##_indices)/sizeof((x##_indices)[0])}
static int texture_unpack_indexed(uint16_t *dst,size_t pixels,IndexedTexture src){
 if(!src.palette||!src.indices||!src.palette_count||src.palette_count>256||src.index_count!=pixels)return 0;
 for(size_t i=0;i<pixels;i++){
  unsigned k=src.indices[i];
  if(k>=src.palette_count)return 0;
  dst[i]=src.palette[k];
 }
 return 1;
}
#endif
