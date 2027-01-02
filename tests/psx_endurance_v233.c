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
 if(!d)return;W=w;H=h;video_frames++;assert(w&&h&&w<=1024&&h<=768&&pitch>=w*2);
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

 unsigned peak=0,maxpolys=0,stalled=0,updates=0,peakvgap=0;uint32_t rng=0x75bcd15u;unsigned seed=argc>4?strtoul(argv[4],0,0):rng;rng=seed?seed:1;
 #define TICKS(n) do {unsigned end=t->frames+(n),budget=(n)*12+120;while(t->frames<end&&budget--){unsigned f0=t->frames,v0=video_frames;retro_run();frame++;assert(t->magic==0x4d414c31);assert(t->frames>=f0&&t->frames-f0<=1);if(t->frames==f0){stalled++;assert(stalled<120);}else{stalled=0;updates++;assert(!t->overflow&&!t->packetdrops);if(t->packetbytes>peak)peak=t->packetbytes;if(t->polys>maxpolys)maxpolys=t->polys;assert(t->scene>=1&&t->scene<=8);assert(t->dayhp<=5);assert(abs(t->x)<100000&&abs(t->y)<100000&&abs(t->z)<100000);}if(video_frames==v0){peakvgap++;assert(peakvgap<180);}else peakvgap=0;}assert(t->frames==end);}while(0)
 #define U (1u<<RETRO_DEVICE_ID_JOYPAD_UP)
 #define D (1u<<RETRO_DEVICE_ID_JOYPAD_DOWN)
 #define L (1u<<RETRO_DEVICE_ID_JOYPAD_LEFT)
 #define R (1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT)
 #define B (1u<<RETRO_DEVICE_ID_JOYPAD_B)
 #define SEL (1u<<RETRO_DEVICE_ID_JOYPAD_SELECT)
 #define START (1u<<RETRO_DEVICE_ID_JOYPAD_START)
 #define TAP(mask) do{keys=(mask);TICKS(2);keys=0;TICKS(2);}while(0)
 TAP(B);assert(t->menustate==2);TAP(U);for(int j=0;j<5;j++)TAP(R);TAP(U);TAP(L);TAP(U);TAP(L);TAP(U);assert(t->menusub==6&&t->menulevel==3&&t->menuarea==5&&t->menurow==3);
 const int areas[14]={1,2,5,7,9,13,15,15,13,9,7,5,2,1};const int scenes[14]={5,2,3,6,7,8,4,4,8,7,6,3,2,5};
 const unsigned actions[]={0,U,D,L,R,U|B,D|B,L|B,R|B,B,1u<<RETRO_DEVICE_ID_JOYPAD_Y,1u<<RETRO_DEVICE_ID_JOYPAD_A,1u<<RETRO_DEVICE_ID_JOYPAD_X,1u<<RETRO_DEVICE_ID_JOYPAD_L,1u<<RETRO_DEVICE_ID_JOYPAD_R,U|(1u<<RETRO_DEVICE_ID_JOYPAD_R),U|(1u<<RETRO_DEVICE_ID_JOYPAD_L),SEL};
 for(int i=0;i<14;i++){
  if(!t->menustate){TAP(SEL|START);assert(t->menustate==1);}if(t->menustate==1)TAP(B);assert(t->menustate==2&&t->menurow==3&&t->menusub==6&&t->menulevel==3);
  TAP(U);for(int k=0;k<16&&t->menuarea!=(unsigned)areas[i];k++)TAP(R);assert(t->menuarea==(unsigned)areas[i]);TAP(D);TAP(B);assert(t->scene==(unsigned)scenes[i]&&!t->menustate);
  unsigned start=t->frames,localpeak=0,lp=0,early=0;printf("STRESS enter %d area %d scene %u frame %u\n",i,areas[i],t->scene,t->frames);
  if(areas[i]==15){for(int k=0;k<1400&&t->moonphase;k++){keys=0;TICKS(1);}assert(!t->moonphase);}
  if(areas[i]==5){for(int k=0;k<500&&t->dayintrotick;k++){keys=0;TICKS(1);}assert(!t->dayintrotick);}
  for(int j=0;j<80;j++){
   rng^=rng<<13;rng^=rng>>17;rng^=rng<<5;unsigned mask=actions[rng%(sizeof(actions)/sizeof(actions[0]))];unsigned hold=6+(rng>>16)%13;
   if(t->menustate){early++;break;}
   keys=mask;for(unsigned k=0;k<hold;k++){TICKS(1);if(t->packetbytes>localpeak)localpeak=t->packetbytes;if(t->polys>lp)lp=t->polys;if(t->menustate)break;}keys=0;TICKS(1);
  }
  printf("STRESS exit %d area %d observed %u updates %u root %d %d %d hp %u peakbytes %u peakpoly %u earlymenu %u overflow %u drops %u\n",i,areas[i],t->scene,t->frames-start,t->x,t->y,t->z,t->dayhp,localpeak,lp,early,t->overflow,t->packetdrops);
  assert(!t->overflow&&!t->packetdrops);
  if(t->menustate==4){TAP(1u<<RETRO_DEVICE_ID_JOYPAD_A);assert(t->menustate==1||t->menustate==2);printf("STRESS continue-exit %d state %u frame %u\n",i,t->menustate,t->frames);}
  if(t->menustate&&t->menustate!=1&&t->menustate!=2){fprintf(stderr,"unexpected menu %u\n",t->menustate);return 1;}
 }
 printf("PASS STRESS seed %u 14 area entries incl re-entry, %u actual updates, %u requested VBlanks, %u video frames, peakbytes %u maxpoly %u no GPU errors or watchdog timeout\n",seed,updates,frame,video_frames,peak,maxpolys);retro_unload_game();retro_deinit();dlclose(h);return 0;
}
