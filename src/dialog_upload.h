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
