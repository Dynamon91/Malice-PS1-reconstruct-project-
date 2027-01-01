#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
#include <stdarg.h>
#include <assert.h>
#include <dlfcn.h>
#include "libretro.h"
static enum retro_pixel_format fmt=RETRO_PIXEL_FORMAT_0RGB1555;
static unsigned W,H,keys,frame,video_frames;
static uint8_t rgb[1024*768*3]; 
static const char* sysdir="build/bios";
static void logcb(enum retro_log_level l,const char* f,...){va_list a;va_start(a,f);vfprintf(stderr,f,a);va_end(a);}
static bool env(unsigned cmd,void *data){
 switch(cmd){
 case RETRO_ENVIRONMENT_GET_SYSTEM_DIRECTORY: case RETRO_ENVIRONMENT_GET_SAVE_DIRECTORY: *(const char**)data=sysdir;return true;
 case RETRO_ENVIRONMENT_SET_PIXEL_FORMAT: fmt=*(enum retro_pixel_format*)data;return true;
 case RETRO_ENVIRONMENT_GET_CAN_DUPE: *(bool*)data=true;return true;
 case RETRO_ENVIRONMENT_GET_LOG_INTERFACE: ((struct retro_log_callback*)data)->log=logcb;return true;
 case RETRO_ENVIRONMENT_GET_VARIABLE:{struct retro_variable *v=data; if(!strcmp(v->key,"pcsx_rearmed_bios")){v->value="hle";return true;}return false;}
 case RETRO_ENVIRONMENT_GET_VARIABLE_UPDATE:*(bool*)data=false;return true;
 case RETRO_ENVIRONMENT_GET_AUDIO_VIDEO_ENABLE:*(int*)data=3;return true;
 case RETRO_ENVIRONMENT_GET_CORE_OPTIONS_VERSION:*(unsigned*)data=0;return true;
 case RETRO_ENVIRONMENT_SET_SUPPORT_NO_GAME: case RETRO_ENVIRONMENT_SET_VARIABLES:case RETRO_ENVIRONMENT_SET_INPUT_DESCRIPTORS:case RETRO_ENVIRONMENT_SET_CONTROLLER_INFO:return true;
 default:return false;
 }
}
static void video(const void*d,unsigned w,unsigned h,size_t pitch){
 if(!d)return;W=w;H=h;video_frames++;assert(w*h<=1024*768);
 for(unsigned y=0;y<h;y++)for(unsigned x=0;x<w;x++){
  unsigned r,g,b; if(fmt==RETRO_PIXEL_FORMAT_XRGB8888){uint32_t p=((const uint32_t*)((const uint8_t*)d+y*pitch))[x];r=(p>>16)&255;g=(p>>8)&255;b=p&255;}
  else{uint16_t p=((const uint16_t*)((const uint8_t*)d+y*pitch))[x];if(fmt==RETRO_PIXEL_FORMAT_RGB565){r=((p>>11)&31)*255/31;g=((p>>5)&63)*255/63;b=(p&31)*255/31;}else{r=((p>>10)&31)*255/31;g=((p>>5)&31)*255/31;b=(p&31)*255/31;}}
  unsigned i=(y*w+x)*3;rgb[i]=r;rgb[i+1]=g;rgb[i+2]=b;
 }
}
static void audio(int16_t l,int16_t r){(void)l;(void)r;}
static size_t batch(const int16_t*d,size_t n){(void)d;return n;}
static void poll(void){}
static int16_t input(unsigned port,unsigned device,unsigned index,unsigned id){if(port||device!=RETRO_DEVICE_JOYPAD||index)return 0;if(id==RETRO_DEVICE_ID_JOYPAD_MASK)return keys;return !!(keys&(1u<<id));}
static void shot(const char*path){FILE*f=fopen(path,"wb");assert(f&&W&&H);fprintf(f,"P6\n%u %u\n255\n",W,H);fwrite(rgb,1,W*H*3,f);fclose(f);}
#define LOAD(name,ret,args) ret (*name)args=dlsym(h,#name);assert(name)
typedef struct {uint32_t magic,frames;int x,y,z,vy,yaw;uint32_t polys,jumps,landings,collisions,pad,overflow,scene,warning,clipped,bmode,doublejumps,kicks,look,zoom,heading,first_age,peak,menustate,menurow,menusub,menulevel,menuarea,menuchoice,catmask,catpickups,catflips,nesttick,nestseen,nestreturns,witchpage,witchseen,witchdone,witchdemo,mushrooms,mushroomlandings,catstartles,catswipes,witchrepeat,pondseen,pondwet,watercontacts,lilylandings,daypage,daygems,dayhits,dayslashes,dayquakes,daymushlands,dayfalls,dayenemy,titlephase,titleelapsed,titlelabel,titleroute,dayinvited,dayriding,dayridetick,dayrides,dayislandlands,dayboosts,daykeys,daykeypickups,dayisland,dayneststate,daynesttick,daynestlands,daynestclears,dayhillseen,daykeymask,daybonelands,dayskullseen,dayintrotick,dayintroseen,dayclifflands,daycliffmask,daycliffseen,daybirdlands,daybirdseen,daybirdlower,dayexitseen,dayexitentered,dayexitland,dayhp,daydamage,dayinvuln,dayfoehp,dayfoehits,dayfoestate,dayfoephase,moonphase,moontick,moonzone,moonreached,moonwalls,moonlands,moonorbstate,moonorbhits,moonflash,moongold,moongoldflash,moonside,moonplatformmask,moonplatformlands,moonvoidreturns,moonlater,moonfinal,moongemmask,moongemflash,moonpurple,moonpurplejumps,moonsweep,moonend,moonendtick,wingpage,wingpages,wingrun,winghits,wingdown,wingcrouch,wingjumps,wingrecoveries,wingfinish,wingmask,winglate,winggems,winggemflash,wingheart,wingtunnel,wingtunnelexit,wingendtick,sandmask,sandflash,sandramp,sandrocks,sandplant,sandwalls,sandlands,sandlate,sandlamp,sandpale,sandshelf,sandlatelands,sandfeet,firemask,fireflash,firering,fireroom,fireshelf,firelands,firewalls,firedamage,firelate,firelatedamage,firepuff,firezeromoves,firezerojumps,fireleaf,firelateshelf,firelatering,firerecover,firereturnring,fireportal,fireportaltick,firereturns,firereturnhit,firebranch,escortroot,escortpillar,escorttiers,escortlands,escortwalls,escortdialog,escortseen,escortactive,escortmoves,escortnpcx,escortnpcz,escortlate,escortvoids,escortgold,escortgoldflash,escortfoestage,escortfoecontacts,escortfoehits,escortfoeflash,escortfoex,escortfoez,escortflowers,escortstone,escortinner,escortgreen,escortstem,escortlower,escortupper,escortnewlands,escortleafseen,escortlastlower,escortlastupper,escortlaststem,escortreturn,escortreturntick;int camx,camy,camz,camangle,camblocked,modelhair,modelblink;uint32_t dayclip,daylandclip,dayclipemit,dayscreenclip,dayhorizon,dayhorizonpackets,waterfadehash[4],waterfadestrips,islandsidehash,islandsupport,hazelevel,hazecutoff,hazecolumns,hazetiles,columnhash,flyhash,flypolys,flywings;int flyphase,flytip,flyspan,flygrip;uint32_t fernmask,fernpolys,farislets,packetbytes,packetpolys,packetdrops;} Trace;
static int angdiff(int a,int b){return abs(((a-b+2048)&4095)-2048);}
static double camera_clearance2(const Trace*t,int nominal){
 double x=t->x+490.0,z=t->z-570.0,dx=t->camx-t->x,dz=t->camz-t->z;
 double den=dx*dx+dz*dz;
 assert(den>(nominal-5.0)*(nominal-5.0)&&den<(nominal+5.0)*(nominal+5.0));
 double q=-(x*dx+z*dz)/den,lo=135.0/nominal;if(q<lo)q=lo;if(q>1)q=1;
 x+=q*dx;z+=q*dz;return x*x+z*z;
}
int main(int argc,char**argv){
 assert(argc>=4);void*h=dlopen(argv[1],RTLD_NOW);if(!h){fprintf(stderr,"%s\n",dlerror());return 2;}
 LOAD(retro_set_environment,void,(retro_environment_t));LOAD(retro_set_video_refresh,void,(retro_video_refresh_t));LOAD(retro_set_audio_sample,void,(retro_audio_sample_t));LOAD(retro_set_audio_sample_batch,void,(retro_audio_sample_batch_t));LOAD(retro_set_input_poll,void,(retro_input_poll_t));LOAD(retro_set_input_state,void,(retro_input_state_t));LOAD(retro_init,void,(void));LOAD(retro_deinit,void,(void));LOAD(retro_load_game,bool,(const struct retro_game_info*));LOAD(retro_unload_game,void,(void));LOAD(retro_run,void,(void));LOAD(retro_get_memory_data,void*,(unsigned));LOAD(retro_get_memory_size,size_t,(unsigned));LOAD(retro_get_system_info,void,(struct retro_system_info*));
 retro_set_environment(env);retro_set_video_refresh(video);retro_set_audio_sample(audio);retro_set_audio_sample_batch(batch);retro_set_input_poll(poll);retro_set_input_state(input);retro_init();
 struct retro_system_info inf={0};retro_get_system_info(&inf);printf("Core %s %s extensions %s\n",inf.library_name,inf.library_version,inf.valid_extensions);
 struct retro_game_info game={.path=argv[2]};assert(retro_load_game(&game));
 unsigned off=strtoul(argv[3],0,16)&0x1fffff;Trace*t=0;unsigned n;
 for(n=0;n<600;n++){retro_run();frame++;uint8_t*ram=retro_get_memory_data(RETRO_MEMORY_SYSTEM_RAM);if(ram&&retro_get_memory_size(RETRO_MEMORY_SYSTEM_RAM)>=off+sizeof(Trace)){t=(Trace*)(ram+off);if(t->magic==0x4d414c31&&t->frames>=10)break;}}
 if(!t||t->magic!=0x4d414c31||t->frames<10){fprintf(stderr,"FAIL boot n%u magic=%08x video %u %ux%u\n",n,t?t->magic:0,video_frames,W,H);shot("build/boot-fail.ppm");return 1;}
 printf("PASS boot after %u emu frames, trace %u initial %d,%d,%d polys%u video %ux%u\n",n,t->frames,t->x,t->y,t->z,t->polys,W,H);
 #define TICKS(n) do {unsigned end=t->frames+(n),budget=(n)*12+30;while(t->frames<end&&budget--)retro_run();assert(t->frames>=end);} while(0)
 #define WPATH_SHOT(tag) do{if(argc>4&&(!strcmp(argv[4],"witchpath")||!strcmp(argv[4],"witchpathdiag"))){char file[90];snprintf(file,sizeof file,"build/witchpath-%s.ppm",tag);shot(file);printf("WPATH %s frame %u yaw %d root %d %d %d heading %d page %u demo %u mask %x polys %u\n",tag,t->frames,t->yaw,t->x,t->y,t->z,t->heading,t->witchpage,t->witchdemo,t->catmask,t->polys);}}while(0)
 #define FONT_SHOT(tag) do{if(argc>4&&!strcmp(argv[4],"witchfont")){char file[96];snprintf(file,sizeof file,"build/wfont-%s.ppm",tag);shot(file);printf("WFONT %s frame %u root %d %d %d page %u demo %u mask %x overflow %u\n",tag,t->frames,t->x,t->y,t->z,t->witchpage,t->witchdemo,t->catmask,t->overflow);}}while(0)
 #define FONT_PAGE() do{char tag[16];snprintf(tag,sizeof tag,"page-%02u",t->witchpage);FONT_SHOT(tag);}while(0)
 #define POND_SHOT(tag) do{if(argc>4&&!strcmp(argv[4],"pondmodel")){char file[96];snprintf(file,sizeof file,"build/pondmodel-%s.ppm",tag);shot(file);printf("PONDMODEL %s frame %u root %d %d %d yaw %d heading %d zoom %u wet %u contacts %u landings %u mask %x overflow %u polys %u\n",tag,t->frames,t->x,t->y,t->z,t->yaw,t->heading,t->zoom,t->pondwet,t->watercontacts,t->lilylandings,t->catmask,t->overflow,t->polys);}}while(0)
 #define CAP_SHOT(tag) do{if(argc>4&&!strcmp(argv[4],"pondcap")){char file[96];snprintf(file,sizeof file,"build/pondcap-%s.ppm",tag);shot(file);printf("PONDCAP %s frame %u root %d %d %d yaw %d heading %d zoom %u wet %u contacts %u landings %u mask %x overflow %u polys %u\n",tag,t->frames,t->x,t->y,t->z,t->yaw,t->heading,t->zoom,t->pondwet,t->watercontacts,t->lilylandings,t->catmask,t->overflow,t->polys);}}while(0)





 if(argc>4){
  #define WI_TAP(mask) do{keys=(mask);TICKS(2);keys=0;TICKS(2);}while(0)
  #define WI_SHOT(tag) do{char file[96];snprintf(file,sizeof file,"build/wingedge-%s.ppm",tag);shot(file);printf("WINGEDGE %s frame %u root %d %d %d page %u heading %d run %u down %u crouch %u jumps %u recover %u hits %u hp %u packetbytes %u drop %u\n",tag,t->frames,t->x,t->y,t->z,t->wingpage,t->heading,t->wingrun,t->wingdown,t->wingcrouch,t->wingjumps,t->wingrecoveries,t->winghits,t->dayhp,t->packetbytes,t->packetdrops);assert(!t->overflow&&!t->packetdrops);}while(0)
  WI_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_B);assert(t->menustate==2);
  WI_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  for(int j=0;j<5;j++)WI_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT);
  WI_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);WI_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_LEFT);
  WI_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);WI_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_LEFT);
  WI_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  assert(t->menusub==6&&t->menulevel==3&&t->menuarea==5&&t->menurow==3);
  WI_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  unsigned eb=20;while(t->menuarea!=1&&eb--){WI_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT);}
  WI_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_DOWN);assert(t->menuarea==1&&t->menusub==6&&t->menulevel==3);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(2);keys=0;TICKS(3);assert(t->scene==5&&!t->menustate&&t->wingpage==1&&t->dayhp==5);
  TICKS(65);
  for(int pg=2;pg<=6;pg++){keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(1);keys=0;TICKS(65);assert(t->wingpage==(unsigned)pg&&!t->x&&!t->z);char tag[32];snprintf(tag,sizeof tag,"page-%d",pg);WI_SHOT(tag);}
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(1);keys=0;TICKS(4);assert(!t->wingpage&&t->wingrun>1&&t->z>0&&t->dayhp==5);

  int left=strcmp(argv[4],"right")==0?0:1, jump=strcmp(argv[4],"jump")==0;
  unsigned toward=1u<<(left?RETRO_DEVICE_ID_JOYPAD_LEFT:RETRO_DEVICE_ID_JOYPAD_RIGHT);
  unsigned away=1u<<(left?RETRO_DEVICE_ID_JOYPAD_RIGHT:RETRO_DEVICE_ID_JOYPAD_LEFT);
  unsigned tick=0,start=t->frames,peak=0,emu=0;
  while(t->z<7900&&!t->wingfinish&&tick<1300){
   keys=toward;
   if(jump && (t->z>=270&&t->z<284 || t->z>=3080&&t->z<3094 || t->z>=6000&&t->z<6014))keys|=1u<<RETRO_DEVICE_ID_JOYPAD_B;
   if(jump && ((t->z>=520&&t->z<630)||(t->z>=4380&&t->z<4490)))keys=away;
   unsigned prev=t->frames;while(t->frames==prev&&emu<15000){retro_run();emu++;}
   assert(t->frames==prev+1);
   if(t->packetbytes>peak)peak=t->packetbytes;
   assert(!t->packetdrops&&!t->overflow);
   printf("EDGE %u root %d %d %d keys %u collisions %u hp %u hit %u down %u jump %u land %u heading %d run %u mask %u\n",tick,t->x,t->y,t->z,keys,t->collisions,t->dayhp,t->winghits,t->wingdown,t->wingjumps,t->landings,t->heading,t->wingrun,t->wingmask);
   if(!(tick%15)||tick>=25&&tick<=35) {char tag[32];snprintf(tag,sizeof tag,"%04u",tick);WI_SHOT(tag);}
   tick++;
  }
  printf("EDGEBENCH %u updates %u VBlanks peak %u hp %u finish %u z %d\n",t->frames-start,emu,peak,t->dayhp,t->wingfinish,t->z);
  assert(t->wingfinish&&t->z==7900);
  retro_unload_game();retro_deinit();dlclose(h);return 0;
 }
 return 1;
}
