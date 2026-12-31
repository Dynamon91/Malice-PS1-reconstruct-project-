#ifndef TEXTURE_RLE_H
#define TEXTURE_RLE_H
#include <stdint.h>
#include <stddef.h>
/* Raw 16-bit VRAM words (RGB555 or packed indices). Lossless and bounded. */
typedef struct { const uint16_t *words; size_t length; } PackedTexture;
#define PACKED_TEXTURE(x) {x,sizeof(x)/sizeof((x)[0])}
static int texture_unpack(uint16_t *dst,size_t pixels,PackedTexture src){
 size_t i=0,o=0;
 while(i<src.length){
  unsigned packet=src.words[i++], n=packet&0x7fff;
  if(!n||n>pixels-o)return 0;
  if(packet&0x8000){
   if(i>=src.length)return 0;
   uint16_t v=src.words[i++];
   for(unsigned k=0;k<n;k++)dst[o++]=v;
  }else{
   if(n>src.length-i)return 0;
   for(unsigned k=0;k<n;k++)dst[o++]=src.words[i++];
  }
 }
 return o==pixels;
}
#endif
