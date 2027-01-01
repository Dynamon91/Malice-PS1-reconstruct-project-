/* One aligned scratch surface for both areas. Do not overwrite during GPU DMA. */
#include "texture_rle.h"
#include "texture_indexed.h"
static uint16_t dialog_pixels[256*56] __attribute__((aligned(4)));
static void dialog_upload(RECT *r,PackedTexture page){
 size_t pixels=(size_t)r->w*r->h;
 DrawSync(0);
 if(pixels>sizeof dialog_pixels/sizeof dialog_pixels[0])return;
 if(!texture_unpack(dialog_pixels,pixels,page))
  for(size_t j=0;j<pixels;j++)dialog_pixels[j]=0;
 LoadImage(r,(const uint32_t*)dialog_pixels);
 DrawSync(0);
}

/* Share the existing aligned surface; no extra static pixel buffer. */
static void dialog_upload_indexed(RECT *r,IndexedTexture page){
 size_t pixels=(size_t)r->w*r->h;
 DrawSync(0);
 if(pixels>sizeof dialog_pixels/sizeof dialog_pixels[0])return;
 if(!texture_unpack_indexed(dialog_pixels,pixels,page))
  for(size_t j=0;j<pixels;j++)dialog_pixels[j]=0;
 LoadImage(r,(const uint32_t*)dialog_pixels);
 DrawSync(0);
}

/* Large lossless indexed pages use the same DMA-safe staging surface.
 * Split only along complete rows. The palette is shared by every stripe. */
static void dialog_upload_indexed_strips(const RECT *r,IndexedTexture page){
 size_t pixels=(size_t)r->w*r->h;
 if(r->w<=0||r->h<=0||pixels!=page.index_count)return;
 unsigned rows=(sizeof dialog_pixels/sizeof dialog_pixels[0])/(unsigned)r->w;
 if(!rows)return;
 for(unsigned y=0;y<(unsigned)r->h;){
  unsigned n=(unsigned)r->h-y;if(n>rows)n=rows;
  RECT part={r->x,r->y+y,r->w,n};
  IndexedTexture stripe={page.palette,page.indices+(size_t)y*r->w,page.palette_count,(size_t)n*r->w};
  dialog_upload_indexed(&part,stripe);y+=n;
 }
}
