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





 if(argc>4&&!strcmp(argv[4],"winglate")){
  #define WI_TAP(mask) do{keys=(mask);TICKS(2);keys=0;TICKS(2);}while(0)
  #define WI_SHOT(tag) do{char file[96];snprintf(file,sizeof file,"build/wingmodel-%s.ppm",tag);shot(file);printf("WINGMODEL %s frame %u root %d %d %d page %u heading %d run %u down %u crouch %u jumps %u recover %u hits %u hp %u packetbytes %u drop %u\n",tag,t->frames,t->x,t->y,t->z,t->wingpage,t->heading,t->wingrun,t->wingdown,t->wingcrouch,t->wingjumps,t->wingrecoveries,t->winghits,t->dayhp,t->packetbytes,t->packetdrops);assert(!t->overflow&&!t->packetdrops);}while(0)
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
  unsigned start=t->frames,peak=0;for(int v=0;v<600;v++){retro_run();if(t->packetbytes>peak)peak=t->packetbytes;assert(!t->overflow&&!t->packetdrops);}
  printf("WINGBENCH idle 600 VBlanks updates %u peak %u overflow %u\n",t->frames-start,peak,t->overflow);
  assert(t->frames<1000&&t->wingpage==1&&!t->x&&!t->z);TICKS(1000-t->frames);
  for(int j=0;j<32;j++){char tag[32];snprintf(tag,sizeof tag,"idle-%02d",j);WI_SHOT(tag);TICKS(1);}
  for(int pg=2;pg<=6;pg++){keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(1);keys=0;TICKS(65);assert(t->wingpage==(unsigned)pg&&!t->x&&!t->z);char tag[32];snprintf(tag,sizeof tag,"page-%d",pg);WI_SHOT(tag);}
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(1);keys=0;TICKS(4);assert(!t->wingpage&&t->wingrun>1&&t->z>0&&t->dayhp==5);
  WI_SHOT("run");start=t->frames;unsigned st=0;peak=0;
  #define WI_STEP() do{TICKS(1);st++;if(t->packetbytes>peak)peak=t->packetbytes;assert(!t->overflow&&!t->packetdrops);if(!(st%8)){char tag[32];snprintf(tag,sizeof tag,"advance-%03u",st);WI_SHOT(tag);}}while(0)
  while(t->z<490)WI_STEP();
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(2);keys=0;TICKS(2);assert(t->wingcrouch>0&&t->y==0&&!t->wingjumps);WI_SHOT("crouch");
  for(int j=0;j<11;j++)WI_STEP();assert(t->wingjumps==1&&t->y<0);WI_SHOT("jump");
  while(t->z<1040)WI_STEP();assert(!t->wingdown&&!t->winghits&&!t->wingmask&&t->dayhp==5&&t->y==0);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(14);keys=0;TICKS(2);assert(t->x==182);WI_SHOT("steer");
  unsigned wl=70;while(!t->wingdown&&wl--)WI_STEP();assert(t->wingdown&&t->winghits==1&&t->dayhp==4&&(t->wingmask&2));TICKS(7);WI_SHOT("down");
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(1);keys=0;TICKS(5);assert(t->wingdown&&!t->wingrecoveries);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(1);keys=0;TICKS(4);assert(!t->wingdown&&t->wingrecoveries==1&&t->dayhp==4);WI_SHOT("recover");
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_LEFT;TICKS(14);keys=0;TICKS(2);assert(t->x==0);
  while(t->z<3300)WI_STEP();assert(t->z==3300&&t->winglate&&t->dayhp==4&&t->wingmask==2&&!t->overflow);WI_SHOT("limit");
  printf("WINGSTRESS %u sampled advance updates, peak %u overflow %u\n",st,peak,t->overflow);
  // Continue the same normal controller route into the observed later interior.
  unsigned ltupdates=0,ltpeak=0,ltvb=0;
  #define LT_SHOT(tag) do{char file[96];snprintf(file,sizeof file,"build/winglate-%s.ppm",tag);shot(file);printf("WINGLATE %s frame %u root %d %d %d heading %d run %u down %u jumps %u recover %u hp %u mask %u gems %u heart %u tunnel %u exit %u finish %u endtick %u cam %d %d %d packetbytes %u drop %u\n",tag,t->frames,t->x,t->y,t->z,t->heading,t->wingrun,t->wingdown,t->wingjumps,t->wingrecoveries,t->dayhp,t->wingmask,t->winggems,t->wingheart,t->wingtunnel,t->wingtunnelexit,t->wingfinish,t->wingendtick,t->camx,t->camy,t->camz,t->packetbytes,t->packetdrops);assert(!t->overflow&&!t->packetdrops);}while(0)
  #define LT_TICK(n) do{unsigned e=t->frames+(n),bud=(n)*12+30;while(t->frames<e&&bud--){retro_run();ltvb++;if(t->packetbytes>ltpeak)ltpeak=t->packetbytes;assert(!t->overflow&&!t->packetdrops);}assert(t->frames==e);ltupdates+=(n);}while(0)
  #define LT_TO(zlim) do{while(t->z<(zlim)){LT_TICK(1);if(!(ltupdates%4)){char tag[32];snprintf(tag,sizeof tag,"advance-%04u",ltupdates);LT_SHOT(tag);}}}while(0)
  LT_TO(3540);assert(t->winggems&1);LT_SHOT("gold");
  LT_TO(3680);LT_SHOT("arch");
  LT_TO(4100);assert(t->dayhp==4&&!(t->wingmask&8));LT_SHOT("sign");
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;LT_TICK(2);keys=0;LT_TICK(11);assert(t->wingjumps==2&&t->y<0);LT_SHOT("stump");
  LT_TO(4660);assert(t->dayhp==4&&!(t->wingmask&16)&&t->y==0);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;LT_TICK(14);keys=0;LT_TICK(3);assert(t->x==182&&(t->winggems&4));
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_LEFT;LT_TICK(14);keys=0;LT_TICK(2);assert(t->x==0);
  LT_TO(5420);assert(t->dayhp==4&&!(t->wingmask&32));
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_LEFT;LT_TICK(14);keys=0;LT_TICK(3);assert(t->x==-182&&(t->winggems&8));
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;LT_TICK(14);keys=0;LT_TICK(2);assert(t->x==0);
  LT_TO(6540);assert(t->wingheart&&t->dayhp==4&&!(t->wingmask&64));LT_SHOT("heart");
  LT_TO(7150);assert(t->wingtunnel&&!t->wingtunnelexit);LT_SHOT("tunnel");
  LT_TO(7590);assert(t->wingtunnelexit&&(t->winggems&32)&&t->dayhp==4);LT_SHOT("exit");
  while(!t->wingfinish)LT_TICK(1);assert(t->z==7900&&t->wingfinish==1&&t->dayhp==4);LT_SHOT("end");
  printf("WINGLATEBENCH updates %u VBlanks %u peak %u overflow %u\n",ltupdates,ltvb,ltpeak,t->overflow);
  LT_TICK(20);assert(t->wingendtick>=18&&!t->menustate);LT_SHOT("fade");
  LT_TICK(18);assert(!t->polys&&!t->menustate&&t->wingfinish==1);LT_SHOT("black");
  LT_TICK(20);assert(t->menustate==4&&t->wingfinish==2&&t->menuchoice==0&&t->dayhp==4);LT_SHOT("continue");
  printf("PASS WINGLATE direct controller route and terminal menu\n");
  retro_unload_game();retro_deinit();dlclose(h);return 0;
  #undef LT_TO
  #undef LT_TICK
  #undef LT_SHOT
  #undef WI_STEP
  #undef WI_SHOT
  #undef WI_TAP
 }
 return 1;
}
