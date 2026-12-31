/* Host verification of the same bounded decoder compiled for native PS1. */
#include <assert.h>
#include <stdio.h>
#include <string.h>
#include "texture_indexed.h"
#include "sand_textures.h"
#include "sand_late_textures.h"
int main(void){
 static uint16_t pixels[8192];
 IndexedTexture a=INDEXED_TEXTURE(sand_tex),b=INDEXED_TEXTURE(sand_late_tex);
 assert(texture_unpack_indexed(pixels,8192,a));
 for(size_t i=0;i<8192;i++)assert(pixels[i]==a.palette[a.indices[i]]);
 assert(texture_unpack_indexed(pixels,8192,b));
 for(size_t i=0;i<8192;i++)assert(pixels[i]==b.palette[b.indices[i]]);
 uint16_t guard[5]={0xbeef,0,0,0,0xcafe};
 uint16_t pal[]={0,0xffff};uint8_t indices[]={0,1,0};
 IndexedTexture valid={pal,indices,2,3};
 assert(texture_unpack_indexed(guard+1,3,valid));
 assert(guard[0]==0xbeef&&guard[1]==0&&guard[2]==0xffff&&guard[3]==0&&guard[4]==0xcafe);
 IndexedTexture bad=valid;bad.palette_count=0;assert(!texture_unpack_indexed(guard+1,3,bad));
 bad=valid;bad.palette_count=257;assert(!texture_unpack_indexed(guard+1,3,bad));
 bad=valid;bad.index_count=2;assert(!texture_unpack_indexed(guard+1,3,bad));
 bad=valid;bad.index_count=4;assert(!texture_unpack_indexed(guard+1,3,bad));
 bad=valid;bad.indices=NULL;assert(!texture_unpack_indexed(guard+1,3,bad));
 bad=valid;bad.palette=NULL;assert(!texture_unpack_indexed(guard+1,3,bad));
 indices[2]=2;assert(!texture_unpack_indexed(guard+1,3,valid));
 assert(guard[0]==0xbeef&&guard[4]==0xcafe);
 puts("PASS native indexed decoder: exact two 8,192-word surfaces, bounded malformed inputs and canaries");
 return 0;
}
