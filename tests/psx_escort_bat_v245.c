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
 #define TICKS(n) do {unsigned end=t->frames+(n),budget=(n)*12+30;while(t->frames<end&&budget--){retro_run();frame++;}assert(t->frames>=end);} while(0)
 #define WPATH_SHOT(tag) do{if(argc>4&&(!strcmp(argv[4],"witchpath")||!strcmp(argv[4],"witchpathdiag"))){char file[90];snprintf(file,sizeof file,"build/witchpath-%s.ppm",tag);shot(file);printf("WPATH %s frame %u yaw %d root %d %d %d heading %d page %u demo %u mask %x polys %u\n",tag,t->frames,t->yaw,t->x,t->y,t->z,t->heading,t->witchpage,t->witchdemo,t->catmask,t->polys);}}while(0)
 #define FONT_SHOT(tag) do{if(argc>4&&!strcmp(argv[4],"witchfont")){char file[96];snprintf(file,sizeof file,"build/wfont-%s.ppm",tag);shot(file);printf("WFONT %s frame %u root %d %d %d page %u demo %u mask %x overflow %u\n",tag,t->frames,t->x,t->y,t->z,t->witchpage,t->witchdemo,t->catmask,t->overflow);}}while(0)
 #define FONT_PAGE() do{char tag[16];snprintf(tag,sizeof tag,"page-%02u",t->witchpage);FONT_SHOT(tag);}while(0)
 #define POND_SHOT(tag) do{if(argc>4&&!strcmp(argv[4],"pondmodel")){char file[96];snprintf(file,sizeof file,"build/pondmodel-%s.ppm",tag);shot(file);printf("PONDMODEL %s frame %u root %d %d %d yaw %d heading %d zoom %u wet %u contacts %u landings %u mask %x overflow %u polys %u\n",tag,t->frames,t->x,t->y,t->z,t->yaw,t->heading,t->zoom,t->pondwet,t->watercontacts,t->lilylandings,t->catmask,t->overflow,t->polys);}}while(0)
 #define CAP_SHOT(tag) do{if(argc>4&&!strcmp(argv[4],"pondcap")){char file[96];snprintf(file,sizeof file,"build/pondcap-%s.ppm",tag);shot(file);printf("PONDCAP %s frame %u root %d %d %d yaw %d heading %d zoom %u wet %u contacts %u landings %u mask %x overflow %u polys %u\n",tag,t->frames,t->x,t->y,t->z,t->yaw,t->heading,t->zoom,t->pondwet,t->watercontacts,t->lilylandings,t->catmask,t->overflow,t->polys);}}while(0)





 if(argc>4&&!strcmp(argv[4],"wingmodel")){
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
  printf("PASS WINGMODEL real input route and fixed-phase poses\n");retro_unload_game();retro_deinit();dlclose(h);return 0;
  #undef WI_STEP
  #undef WI_SHOT
  #undef WI_TAP
 }

 if(argc>4&&!strcmp(argv[4],"riddlepose")){
  #define RI_TAP(mask) do{keys=(mask);TICKS(2);keys=0;TICKS(2);}while(0)
  RI_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_B);assert(t->menustate==2);
  RI_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  for(int j=0;j<5;j++)RI_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT);
  RI_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);RI_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_LEFT);
  RI_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);RI_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_LEFT);
  RI_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  assert(t->menusub==6&&t->menulevel==3&&t->menuarea==5&&t->menurow==3);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;
  unsigned v=0;while((t->menustate||t->scene!=3)&&v++<600)retro_run();assert(v<600);
  keys=0;int x=t->x,z=t->z;unsigned last=0,start=t->frames,peak=0,updates=0;
  for(v=0;v<1200;v++){
   keys=t->dayintrotick<315?1u<<RETRO_DEVICE_ID_JOYPAD_UP:t->dayintrotick<600?1u<<RETRO_DEVICE_ID_JOYPAD_Y:0;
   retro_run();unsigned tick=t->dayintrotick;
   if(!tick&&t->dayintroseen)break;
   if(!tick||tick==last)continue;last=tick;updates++;
   if(t->packetbytes>peak)peak=t->packetbytes;
   assert(t->x==x&&t->z==z&&!t->dayslashes&&!t->overflow&&!t->packetdrops);
   printf("RIDDLEPOSE %u frame %u root %d %d %d page %u camera %d %d %d hp %u packetbytes %u drop %u\n",tick,t->frames,t->x,t->y,t->z,t->daypage,t->camx,t->camy,t->camz,t->dayhp,t->packetbytes,t->packetdrops);
   if(tick>20&&tick<840){char name[80];snprintf(name,sizeof name,"build/riddlepose-%04u.ppm",tick);shot(name);}
  }
  assert(t->scene==3&&t->dayintroseen&&t->daypage==1&&t->x==x&&t->z==z&&!t->dayintrotick&&!t->daygems&&!t->overflow);
  printf("RIDDLEEND VBlanks %u updates %u frames %u peak %u overflow %u\n",v,updates,t->frames-start,peak,t->overflow);
  printf("PASS RIDDLEPOSE actual timed cutscene preserves input lock and tutorial entry\n");
  retro_unload_game();retro_deinit();dlclose(h);return 0;
  #undef RI_TAP
 }

 if(argc>4&&!strcmp(argv[4],"escortactor")){
  #define EA_TAP(mask) do{keys=(mask);TICKS(2);keys=0;TICKS(2);}while(0)
  #define EA_SHOT(tag) do{char file[96];snprintf(file,sizeof file,"build/escortactor-%s.ppm",tag);shot(file);printf("ESCORTACTOR %s frame %u root %d %d %d yaw %d heading %d npc %d %d dialog %u active %u moves %u hp %u contacts %u overflow %u polys %u\n",tag,t->frames,t->x,t->y,t->z,t->yaw,t->heading,(int)t->escortnpcx,(int)t->escortnpcz,t->escortdialog,t->escortactive,t->escortmoves,t->dayhp,t->escortfoecontacts,t->overflow,t->polys);}while(0)
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_B);assert(t->menustate==2);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  for(int j=0;j<5;j++)EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_LEFT);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_LEFT);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  assert(t->menusub==6&&t->menulevel==3&&t->menuarea==5&&t->menurow==3);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  unsigned eb=20;while(t->menuarea!=13&&eb--){EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT);}
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_DOWN);assert(t->menuarea==13&&t->menusub==6&&t->menulevel==3);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(2);keys=0;TICKS(3);assert(t->scene==8&&!t->menustate&&t->dayhp==5&&t->z==0);shot("build/escort-entry.ppm");printf("PASS C selector 6/1/13 opens distinct dark foliage area\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(45);keys=0;TICKS(2);assert(t->z==450&&t->escortroot&&t->dayhp==5);shot("build/escort-root.ppm");printf("PASS C traversable curved turquoise root\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(50);keys=0;TICKS(3);assert(t->z==810&&t->escortpillar&&t->escortwalls&&t->y==0);shot("build/escort-pillar-base.ppm");printf("PASS C carved pillar approached, raised step collision\n");
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(20);keys=0;TICKS(18);assert(t->z>=960&&t->z<=990&&t->y==-50&&t->escorttiers==1);shot("build/escort-tier1.ppm");printf("PASS C first local blue stone tier jump\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(30);keys=0;TICKS(2);assert(t->z==1040);
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(20);keys=0;TICKS(18);assert(t->z>=1190&&t->y==-100&&t->escorttiers==3);shot("build/escort-tier2.ppm");printf("PASS C second local blue stone tier jump\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(25);keys=0;TICKS(2);assert(t->z==1260);
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(20);keys=0;TICKS(18);assert(t->z>=1410&&t->y==-150&&t->escorttiers==7);shot("build/escort-tier3.ppm");printf("PASS C third local blue stone tier jump\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(10);keys=0;TICKS(2);assert(t->z==1440);
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(20);keys=0;TICKS(18);assert(t->z>=1600&&t->y==-185&&t->escorttiers==15&&t->escortlands==4);shot("build/escort-ledge.ppm");printf("PASS C upper mossy ledge reached by normal input\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(30);keys=0;TICKS(3);assert(t->z==1650&&t->escortdialog&&t->escortseen&&!t->escortactive&&t->dayhp==5);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(65);keys=0;TICKS(2);assert(t->escortdialog&&!t->x&&t->z==1650);shot("build/escort-dialog.ppm"); EA_SHOT("request"); for(int i=1;i<=5;i++){TICKS(2);char tag[24];snprintf(tag,sizeof tag,"request-%d",i);EA_SHOT(tag);}printf("PASS C observed escort caption, input frozen during reading\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(1);keys=0;TICKS(4);assert(!t->escortdialog&&t->escortactive&&t->escortmoves);shot("build/escort-accepted.ppm"); EA_SHOT("accepted"); for(int i=1;i<=5;i++){TICKS(2);char tag[24];snprintf(tag,sizeof tag,"accepted-%d",i);EA_SHOT(tag);}printf("PASS C local request acceptance releases normal movement\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(36);keys=0;TICKS(3);assert(t->z==2010&&t->escortmoves>15&&t->escortnpcz>1650&&t->dayhp==5);shot("build/escort-follow.ppm"); EA_SHOT("follow"); for(int i=1;i<=7;i++){TICKS(2);char tag[24];snprintf(tag,sizeof tag,"follow-%d",i);EA_SHOT(tag);}printf("PASS C pale winged form flutters near Alice during movement\n");

  // Four actual stationary camera orbits, then measured native budget.
  for(int i=0;i<4;i++){keys=1u<<RETRO_DEVICE_ID_JOYPAD_L;TICKS(16);keys=0;TICKS(2);char tag[24];snprintf(tag,sizeof tag,"orbit-%d",i);EA_SHOT(tag);}
  keys=0;unsigned ef=t->frames,maxpoly=0;for(int v=0;v<600;v++){retro_run();if(t->polys>maxpoly)maxpoly=t->polys;}
  assert(!t->overflow&&t->dayhp==5&&t->escortactive&&t->z==2010);
  printf("PASS ESCORTACTOR 600 VBlanks updates %u max polygons %u overflow %u\n",t->frames-ef,maxpoly,t->overflow);
  retro_unload_game();retro_deinit();dlclose(h);return 0;
  #undef EA_SHOT
  #undef EA_TAP
 }

 if(argc>4&&!strcmp(argv[4],"escortfoe")){
  #define EA_TAP(mask) do{keys=(mask);TICKS(2);keys=0;TICKS(2);}while(0)
  #define EF_SHOT(tag) do{char file[96];snprintf(file,sizeof file,"build/escortfoe-%s.ppm",tag);shot(file);printf("ESCORTFOE %s frame %u root %d %d %d yaw %d heading %d stage %u contacts %u hits %u hp %u damage %u overflow %u polys %u\n",tag,t->frames,t->x,t->y,t->z,t->yaw,t->heading,t->escortfoestage,t->escortfoecontacts,t->escortfoehits,t->dayhp,t->daydamage,t->overflow,t->polys);}while(0)
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_B);assert(t->menustate==2);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  for(int j=0;j<5;j++)EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_LEFT);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_LEFT);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  assert(t->menusub==6&&t->menulevel==3&&t->menuarea==5&&t->menurow==3);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  unsigned eb=20;while(t->menuarea!=13&&eb--){EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT);}
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_DOWN);assert(t->menuarea==13&&t->menusub==6&&t->menulevel==3);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(2);keys=0;TICKS(3);assert(t->scene==8&&!t->menustate&&t->dayhp==5&&t->z==0);printf("PASS C selector 6/1/13 opens distinct dark foliage area\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(45);keys=0;TICKS(2);assert(t->z==450&&t->escortroot&&t->dayhp==5);printf("PASS C traversable curved turquoise root\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(50);keys=0;TICKS(3);assert(t->z==810&&t->escortpillar&&t->escortwalls&&t->y==0);printf("PASS C carved pillar approached, raised step collision\n");
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(20);keys=0;TICKS(18);assert(t->z>=960&&t->z<=990&&t->y==-50&&t->escorttiers==1);printf("PASS C first local blue stone tier jump\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(30);keys=0;TICKS(2);assert(t->z==1040);
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(20);keys=0;TICKS(18);assert(t->z>=1190&&t->y==-100&&t->escorttiers==3);printf("PASS C second local blue stone tier jump\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(25);keys=0;TICKS(2);assert(t->z==1260);
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(20);keys=0;TICKS(18);assert(t->z>=1410&&t->y==-150&&t->escorttiers==7);printf("PASS C third local blue stone tier jump\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(10);keys=0;TICKS(2);assert(t->z==1440);
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(20);keys=0;TICKS(18);assert(t->z>=1600&&t->y==-185&&t->escorttiers==15&&t->escortlands==4);printf("PASS C upper mossy ledge reached by normal input\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(30);keys=0;TICKS(3);assert(t->z==1650&&t->escortdialog&&t->escortseen&&!t->escortactive&&t->dayhp==5);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(65);keys=0;TICKS(2);assert(t->escortdialog&&!t->x&&t->z==1650);printf("PASS C observed escort caption, input frozen during reading\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(1);keys=0;TICKS(4);assert(!t->escortdialog&&t->escortactive&&t->escortmoves);printf("PASS C local request acceptance releases normal movement\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(36);keys=0;TICKS(3);assert(t->z==2010&&t->escortmoves>15&&t->escortnpcz>1650&&t->dayhp==5);printf("PASS C pale winged form flutters near Alice during movement\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(65);keys=0;TICKS(3);assert(t->z==2300&&t->escortactive&&t->dayhp==5&&!t->overflow);printf("PASS C ledge brink prevents grounded movement into gap\n");
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(6);keys=0;TICKS(55);assert(t->z==2300&&t->escortvoids==1&&t->dayhp==5);printf("PASS C provisional recovery from gap keeps health and escort state\n");
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(22);keys=0;TICKS(18);assert(t->z==2520&&t->y==-185&&t->escortlate&&t->escortactive);EF_SHOT("gap-land");printf("PASS C local gap jump reaches blue-wall clearing\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(14);keys=0;TICKS(3);assert(t->z==2660&&(t->escortgold&1)&&t->escortgoldflash&&t->dayhp==5);EF_SHOT("gold");printf("PASS C gold contact near blue wall, no invented reward\n");
 unsigned ew=100;while(!t->escortfoecontacts&&ew--){TICKS(1);if(ew%8==0){char tag[24];snprintf(tag,sizeof tag,"first-%u",ew);EF_SHOT(tag);}}assert(t->escortfoecontacts==1&&t->dayhp==5&&t->escortfoestage==2);EF_SHOT("first-reaction");printf("PASS C first bright winged encounter and red reaction, HUD stays 5/5\n");
 TICKS(48);assert(t->escortfoestage==3&&t->dayhp==5&&t->escortfoecontacts==1);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(49);keys=0;TICKS(2);assert(t->z==3150&&t->escortfoestage==4&&t->dayhp==5);EF_SHOT("second-approach");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(15);keys=0;TICKS(2);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_Y;TICKS(1);keys=0;TICKS(4);assert(t->escortfoehits>=1);EF_SHOT("bat-reaction");printf("PASS C provisional close Bat reaction on bright faceted form\n");
 ew=110;while(t->escortfoecontacts<2&&ew--){TICKS(1);if(ew%8==0){char tag[24];snprintf(tag,sizeof tag,"second-%u",ew);EF_SHOT(tag);}}assert(t->escortfoecontacts==2&&t->dayhp==4&&t->daydamage==1);TICKS(4);assert(t->dayhp==4);EF_SHOT("hp4");printf("PASS C second encounter produces observed 5/5 to 4/5 change\n");

  keys=0;unsigned ef=t->frames,maxpoly=0;for(int v=0;v<600;v++){retro_run();if(t->polys>maxpoly)maxpoly=t->polys;}
  assert(!t->overflow&&t->dayhp==4&&t->escortactive&&t->escortfoecontacts==2);
  printf("PASS ESCORTFOE 600 VBlanks updates %u max polygons %u overflow %u\n",t->frames-ef,maxpoly,t->overflow);
  retro_unload_game();retro_deinit();dlclose(h);return 0;
  #undef EF_SHOT
  #undef EA_TAP
 }

 if(argc>4&&!strcmp(argv[4],"escortpillar")){
  #define EA_TAP(mask) do{keys=(mask);TICKS(2);keys=0;TICKS(2);}while(0)
  #define EP_SHOT(tag) do{char file[96];snprintf(file,sizeof file,"build/escortpillar-%s.ppm",tag);shot(file);printf("ESCORTPILLAR %s frame %u root %d %d %d yaw %d heading %d stage %u contacts %u hits %u hp %u damage %u overflow %u polys %u\n",tag,t->frames,t->x,t->y,t->z,t->yaw,t->heading,t->escortfoestage,t->escortfoecontacts,t->escortfoehits,t->dayhp,t->daydamage,t->overflow,t->polys);}while(0)
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_B);assert(t->menustate==2);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  for(int j=0;j<5;j++)EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_LEFT);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_LEFT);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  assert(t->menusub==6&&t->menulevel==3&&t->menuarea==5&&t->menurow==3);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  unsigned eb=20;while(t->menuarea!=13&&eb--){EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT);}
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_DOWN);assert(t->menuarea==13&&t->menusub==6&&t->menulevel==3);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(2);keys=0;TICKS(3);assert(t->scene==8&&!t->menustate&&t->dayhp==5&&t->z==0);EP_SHOT("entry");printf("PASS C selector 6/1/13 opens distinct dark foliage area\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(45);keys=0;TICKS(2);assert(t->z==450&&t->escortroot&&t->dayhp==5);EP_SHOT("root");printf("PASS C traversable curved turquoise root\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(50);keys=0;TICKS(3);assert(t->z==810&&t->escortpillar&&t->escortwalls&&t->y==0);EP_SHOT("base");printf("PASS C carved pillar approached, raised step collision\n");
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(20);keys=0;TICKS(18);assert(t->z>=960&&t->z<=990&&t->y==-50&&t->escorttiers==1);EP_SHOT("tier1");printf("PASS C first local blue stone tier jump\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(30);keys=0;TICKS(2);assert(t->z==1040);
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(20);keys=0;TICKS(18);assert(t->z>=1190&&t->y==-100&&t->escorttiers==3);EP_SHOT("tier2");printf("PASS C second local blue stone tier jump\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(25);keys=0;TICKS(2);assert(t->z==1260);
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(20);keys=0;TICKS(18);assert(t->z>=1410&&t->y==-150&&t->escorttiers==7);EP_SHOT("tier3");printf("PASS C third local blue stone tier jump\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(10);keys=0;TICKS(2);assert(t->z==1440);
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(20);keys=0;TICKS(18);assert(t->z>=1600&&t->y==-185&&t->escorttiers==15&&t->escortlands==4);EP_SHOT("ledge");printf("PASS C upper mossy ledge reached by normal input\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(30);keys=0;TICKS(3);assert(t->z==1650&&t->escortdialog&&t->escortseen&&!t->escortactive&&t->dayhp==5);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(65);keys=0;TICKS(2);assert(t->escortdialog&&!t->x&&t->z==1650);EP_SHOT("request");printf("PASS C observed escort caption, input frozen during reading\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(1);keys=0;TICKS(4);assert(!t->escortdialog&&t->escortactive&&t->escortmoves);EP_SHOT("accepted");printf("PASS C local request acceptance releases normal movement\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(36);keys=0;TICKS(3);assert(t->z==2010&&t->escortmoves>15&&t->escortnpcz>1650&&t->dayhp==5);EP_SHOT("follow");printf("PASS C pale winged form flutters near Alice during movement\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(65);keys=0;TICKS(3);assert(t->z==2300&&t->escortactive&&t->dayhp==5&&!t->overflow);printf("PASS C ledge brink prevents grounded movement into gap\n");
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(6);keys=0;TICKS(55);assert(t->z==2300&&t->escortvoids==1&&t->dayhp==5);printf("PASS C provisional recovery from gap keeps health and escort state\n");
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(22);keys=0;TICKS(18);assert(t->z==2520&&t->y==-185&&t->escortlate&&t->escortactive);EP_SHOT("gap-land");printf("PASS C local gap jump reaches blue-wall clearing\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(14);keys=0;TICKS(3);assert(t->z==2660&&(t->escortgold&1)&&t->escortgoldflash&&t->dayhp==5);EP_SHOT("gold");printf("PASS C gold contact near blue wall, no invented reward\n");
 unsigned ew=100;while(!t->escortfoecontacts&&ew--){TICKS(1);if(ew%8==0){char tag[24];snprintf(tag,sizeof tag,"first-%u",ew);EP_SHOT(tag);}}assert(t->escortfoecontacts==1&&t->dayhp==5&&t->escortfoestage==2);EP_SHOT("first-reaction");printf("PASS C first bright winged encounter and red reaction, HUD stays 5/5\n");
 TICKS(48);assert(t->escortfoestage==3&&t->dayhp==5&&t->escortfoecontacts==1);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(49);keys=0;TICKS(2);assert(t->z==3150&&t->escortfoestage==4&&t->dayhp==5);EP_SHOT("second-approach");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(15);keys=0;TICKS(2);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_Y;TICKS(1);keys=0;TICKS(4);assert(t->escortfoehits>=1);EP_SHOT("bat-reaction");printf("PASS C provisional close Bat reaction on bright faceted form\n");
 ew=110;while(t->escortfoecontacts<2&&ew--){TICKS(1);if(ew%8==0){char tag[24];snprintf(tag,sizeof tag,"second-%u",ew);EP_SHOT(tag);}}assert(t->escortfoecontacts==2&&t->dayhp==4&&t->daydamage==1);TICKS(4);assert(t->dayhp==4);EP_SHOT("hp4");printf("PASS C second encounter produces observed 5/5 to 4/5 change\n");

  keys=0;unsigned ef=t->frames,maxpoly=0;for(int v=0;v<600;v++){retro_run();if(t->polys>maxpoly)maxpoly=t->polys;}
  assert(!t->overflow&&t->dayhp==4&&t->escortactive&&t->escortfoecontacts==2);
  printf("PASS ESCORTPILLAR 600 VBlanks updates %u max polygons %u overflow %u\n",t->frames-ef,maxpoly,t->overflow);
  retro_unload_game();retro_deinit();dlclose(h);return 0;
  #undef EP_SHOT
  #undef EA_TAP
 }

 if(argc>4&&!strcmp(argv[4],"escortthreshold")){
  #define EA_TAP(mask) do{keys=(mask);TICKS(2);keys=0;TICKS(2);}while(0)
  #define ET_SHOT(tag) do{char file[96];snprintf(file,sizeof file,"build/escortthreshold-%s.ppm",tag);shot(file);printf("THRESHOLD %s frame %u root %d %d %d yaw %d heading %d zoom %u lands %u walls %u hp %u contacts %u active %u overflow %u polys %u\n",tag,t->frames,t->x,t->y,t->z,t->yaw,t->heading,t->zoom,t->escortlands,t->escortwalls,t->dayhp,t->escortfoecontacts,t->escortactive,t->overflow,t->polys);}while(0)
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_B);assert(t->menustate==2);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  for(int j=0;j<5;j++)EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_LEFT);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_LEFT);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  assert(t->menusub==6&&t->menulevel==3&&t->menuarea==5&&t->menurow==3);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  unsigned eb=20;while(t->menuarea!=13&&eb--){EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT);}
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_DOWN);assert(t->menuarea==13&&t->menusub==6&&t->menulevel==3);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(2);keys=0;TICKS(3);assert(t->scene==8&&!t->menustate&&t->dayhp==5&&t->z==0);printf("PASS C selector 6/1/13 opens distinct dark foliage area\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(45);keys=0;TICKS(2);assert(t->z==450&&t->escortroot&&t->dayhp==5);printf("PASS C traversable curved turquoise root\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(50);keys=0;TICKS(3);assert(t->z==810&&t->escortpillar&&t->escortwalls&&t->y==0);printf("PASS C carved pillar approached, raised step collision\n");
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(20);keys=0;TICKS(18);assert(t->z>=960&&t->z<=990&&t->y==-50&&t->escorttiers==1);printf("PASS C first local blue stone tier jump\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(30);keys=0;TICKS(2);assert(t->z==1040);
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(20);keys=0;TICKS(18);assert(t->z>=1190&&t->y==-100&&t->escorttiers==3);printf("PASS C second local blue stone tier jump\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(25);keys=0;TICKS(2);assert(t->z==1260);
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(20);keys=0;TICKS(18);assert(t->z>=1410&&t->y==-150&&t->escorttiers==7);printf("PASS C third local blue stone tier jump\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(10);keys=0;TICKS(2);assert(t->z==1440);
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(20);keys=0;TICKS(18);assert(t->z>=1600&&t->y==-185&&t->escorttiers==15&&t->escortlands==4);printf("PASS C upper mossy ledge reached by normal input\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(30);keys=0;TICKS(3);assert(t->z==1650&&t->escortdialog&&t->escortseen&&!t->escortactive&&t->dayhp==5);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(65);keys=0;TICKS(2);assert(t->escortdialog&&!t->x&&t->z==1650);printf("PASS C observed escort caption, input frozen during reading\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(1);keys=0;TICKS(4);assert(!t->escortdialog&&t->escortactive&&t->escortmoves);printf("PASS C local request acceptance releases normal movement\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(36);keys=0;TICKS(3);assert(t->z==2010&&t->escortmoves>15&&t->escortnpcz>1650&&t->dayhp==5);printf("PASS C pale winged form flutters near Alice during movement\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(65);keys=0;TICKS(3);assert(t->z==2300&&t->escortactive&&t->dayhp==5&&!t->overflow);printf("PASS C ledge brink prevents grounded movement into gap\n");
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(6);keys=0;TICKS(55);assert(t->z==2300&&t->escortvoids==1&&t->dayhp==5);printf("PASS C provisional recovery from gap keeps health and escort state\n");
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(22);keys=0;TICKS(18);assert(t->z==2520&&t->y==-185&&t->escortlate&&t->escortactive);printf("PASS C local gap jump reaches blue-wall clearing\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(14);keys=0;TICKS(3);assert(t->z==2660&&(t->escortgold&1)&&t->escortgoldflash&&t->dayhp==5);printf("PASS C gold contact near blue wall, no invented reward\n");
 unsigned ew=100;while(!t->escortfoecontacts&&ew--)TICKS(1);assert(t->escortfoecontacts==1&&t->dayhp==5&&t->escortfoestage==2);printf("PASS C first bright winged encounter and red reaction, HUD stays 5/5\n");
 TICKS(48);assert(t->escortfoestage==3&&t->dayhp==5&&t->escortfoecontacts==1);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(49);keys=0;TICKS(2);assert(t->z==3150&&t->escortfoestage==4&&t->dayhp==5);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(15);keys=0;TICKS(2);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_Y;TICKS(1);keys=0;TICKS(4);assert(t->escortfoehits>=1);printf("PASS C provisional close Bat reaction on bright faceted form\n");
 ew=110;while(t->escortfoecontacts<2&&ew--)TICKS(1);assert(t->escortfoecontacts==2&&t->dayhp==4&&t->daydamage==1);TICKS(4);assert(t->dayhp==4);printf("PASS C second encounter produces observed 5/5 to 4/5 change\n");
 TICKS(55);assert(t->dayhp==4&&t->escortfoecontacts==2);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(10);keys=0;TICKS(2);assert(t->x==250);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(9);keys=0;TICKS(2);assert(t->z==3240&&(t->escortgold&2));printf("PASS C second local gold contact, 4/5 retained\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_LEFT;TICKS(37);keys=0;TICKS(2);assert(t->x==-120);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(68);keys=0;TICKS(2);assert(t->z==3920&&t->escortflowers&&(t->escortgold&4)&&t->dayhp==4);printf("PASS C pink faceted blooms reached beyond dark foliage\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(60);keys=0;TICKS(2);assert(t->z==4300&&t->y==-185);
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(20);keys=0;TICKS(18);assert(t->z>4400&&t->y==-215&&t->escortstone&&t->dayhp==4);printf("PASS C raised stone threshold reached, no inferred nest delivery\n");

  // Position via real controller only. Capture comparable default/close
  // views at center, two safe near-side locations and two overlap witnesses.
  ET_SHOT("arrival");assert(t->z>=4440&&t->x==-120&&t->yaw==0&&t->y==-215);
  if(t->z>4440){int n=(t->z-4440)/10;keys=1u<<RETRO_DEVICE_ID_JOYPAD_DOWN;TICKS(n);keys=0;TICKS(2);}assert(t->z==4440);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(12);keys=0;TICKS(2);assert(t->x==0);
  ET_SHOT("center");EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);ET_SHOT("center-close");EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(17);keys=0;TICKS(2);assert(t->x==170);ET_SHOT("right-near");EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);ET_SHOT("right-near-close");EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(5);keys=0;TICKS(2);assert(t->x==220);ET_SHOT("right-inside");EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);ET_SHOT("right-inside-close");EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_LEFT;TICKS(39);keys=0;TICKS(2);assert(t->x==-170);ET_SHOT("left-near");EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);ET_SHOT("left-near-close");EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_LEFT;TICKS(5);keys=0;TICKS(2);assert(t->x==-220);ET_SHOT("left-inside");EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);ET_SHOT("left-inside-close");EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);
  assert(t->z==4440&&t->y==-215&&t->dayhp==4&&t->escortactive&&!t->overflow);
  retro_unload_game();retro_deinit();dlclose(h);return 0;
  #undef ET_SHOT
  #undef EA_TAP
 }

 if(argc>4&&!strcmp(argv[4],"escortroot")){
  #define EA_TAP(mask) do{keys=(mask);TICKS(2);keys=0;TICKS(2);}while(0)
  #define ER_SHOT(tag) do{char file[96];snprintf(file,sizeof file,"build/escortroot-%s.ppm",tag);shot(file);printf("ESCORTROOT %s frame %u root %d %d %d yaw %d heading %d zoom %u lands %u walls %u hp %u overflow %u polys %u\n",tag,t->frames,t->x,t->y,t->z,t->yaw,t->heading,t->zoom,t->escortlands,t->escortwalls,t->dayhp,t->overflow,t->polys);}while(0)
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_B);assert(t->menustate==2);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  for(int j=0;j<5;j++)EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_LEFT);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_LEFT);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  assert(t->menusub==6&&t->menulevel==3&&t->menuarea==5&&t->menurow==3);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  unsigned eb=20;while(t->menuarea!=13&&eb--){EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT);}
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_DOWN);assert(t->menuarea==13&&t->menusub==6&&t->menulevel==3);

  keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(2);keys=0;TICKS(3);assert(t->scene==8&&!t->menustate&&t->z==0);ER_SHOT("entry");
  for(int i=1;i<=5;i++){keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(9);keys=0;TICKS(2);char tag[24];snprintf(tag,sizeof tag,"approach-%d",i);ER_SHOT(tag);}
  assert(t->z==450&&t->escortroot&&t->dayhp==5);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);ER_SHOT("close");EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);
  for(int i=0;i<8;i++){keys=1u<<RETRO_DEVICE_ID_JOYPAD_R;TICKS(16);keys=0;TICKS(2);char tag[24];snprintf(tag,sizeof tag,"orbit-%d",i);ER_SHOT(tag);}
  assert(t->yaw==0&&t->z==450);
  unsigned af=t->frames,archmax=0;for(int v=0;v<600;v++){retro_run();if(t->polys>archmax)archmax=t->polys;}
  printf("PASS ESCORTROOT ARCH 600 VBlanks updates %u max polygons %u overflow %u\n",t->frames-af,archmax,t->overflow);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(36);keys=0;TICKS(3);assert(t->z==810&&t->escortpillar&&t->dayhp==5&&!t->overflow);ER_SHOT("pillar");
  unsigned ef=t->frames,maxpoly=0;for(int v=0;v<600;v++){retro_run();if(t->polys>maxpoly)maxpoly=t->polys;}
  printf("PASS ESCORTROOT 600 VBlanks updates %u max polygons %u overflow %u\n",t->frames-ef,maxpoly,t->overflow);
  retro_unload_game();retro_deinit();dlclose(h);return 0;
  #undef ER_SHOT
  #undef EA_TAP
 }

 if(argc>4&&(!strcmp(argv[4],"escortnpcwall")||!strcmp(argv[4],"escortnpcwallclose")||!strcmp(argv[4],"escortnpcapproach")||!strcmp(argv[4],"escortplayerentry")||!strcmp(argv[4],"escortplayercombat")||!strcmp(argv[4],"escortbatbench"))){
  #define EA_TAP(mask) do{keys=(mask);TICKS(2);keys=0;TICKS(2);}while(0)
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_B);assert(t->menustate==2);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  for(int j=0;j<5;j++)EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_LEFT);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_LEFT);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  assert(t->menusub==6&&t->menulevel==3&&t->menuarea==5&&t->menurow==3);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  unsigned eb=20;while(t->menuarea!=13&&eb--){EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT);}
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_DOWN);assert(t->menuarea==13&&t->menusub==6&&t->menulevel==3);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(2);keys=0;TICKS(3);assert(t->scene==8&&!t->menustate&&t->dayhp==5&&t->z==0);printf("PASS C selector 6/1/13 opens distinct dark foliage area\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(45);keys=0;TICKS(2);assert(t->z==450&&t->escortroot&&t->dayhp==5);printf("PASS C traversable curved turquoise root\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(50);keys=0;TICKS(3);assert(t->z==810&&t->escortpillar&&t->escortwalls&&t->y==0);printf("PASS C carved pillar approached, raised step collision\n");
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(20);keys=0;TICKS(18);assert(t->z>=960&&t->z<=990&&t->y==-50&&t->escorttiers==1);printf("PASS C first local blue stone tier jump\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(30);keys=0;TICKS(2);assert(t->z==1040);
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(20);keys=0;TICKS(18);assert(t->z>=1190&&t->y==-100&&t->escorttiers==3);printf("PASS C second local blue stone tier jump\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(25);keys=0;TICKS(2);assert(t->z==1260);
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(20);keys=0;TICKS(18);assert(t->z>=1410&&t->y==-150&&t->escorttiers==7);printf("PASS C third local blue stone tier jump\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(10);keys=0;TICKS(2);assert(t->z==1440);
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(20);keys=0;TICKS(18);assert(t->z>=1600&&t->y==-185&&t->escorttiers==15&&t->escortlands==4);printf("PASS C upper mossy ledge reached by normal input\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(30);keys=0;TICKS(3);assert(t->z==1650&&t->escortdialog&&t->escortseen&&!t->escortactive&&t->dayhp==5);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(65);keys=0;TICKS(2);assert(t->escortdialog&&!t->x&&t->z==1650);printf("PASS C observed escort caption, input frozen during reading\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(1);keys=0;TICKS(4);assert(!t->escortdialog&&t->escortactive&&t->escortmoves);printf("PASS C local request acceptance releases normal movement\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(36);keys=0;TICKS(3);assert(t->z==2010&&t->escortmoves>15&&t->escortnpcz>1650&&t->dayhp==5);printf("PASS C pale winged form flutters near Alice during movement\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(65);keys=0;TICKS(3);assert(t->z==2300&&t->escortactive&&t->dayhp==5&&!t->overflow);printf("PASS C ledge brink prevents grounded movement into gap\n");
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(6);keys=0;TICKS(55);assert(t->z==2300&&t->escortvoids==1&&t->dayhp==5);printf("PASS C provisional recovery from gap keeps health and escort state\n");
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(22);keys=0;TICKS(18);assert(t->z==2520&&t->y==-185&&t->escortlate&&t->escortactive);printf("PASS C local gap jump reaches blue-wall clearing\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(14);keys=0;TICKS(3);assert(t->z==2660&&(t->escortgold&1)&&t->escortgoldflash&&t->dayhp==5);printf("PASS C gold contact near blue wall, no invented reward\n");
 unsigned ew=100;while(!t->escortfoecontacts&&ew--)TICKS(1);assert(t->escortfoecontacts==1&&t->dayhp==5&&t->escortfoestage==2);printf("PASS C first bright winged encounter and red reaction, HUD stays 5/5\n");
 TICKS(48);assert(t->escortfoestage==3&&t->dayhp==5&&t->escortfoecontacts==1);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(49);keys=0;TICKS(2);assert(t->z==3150&&t->escortfoestage==4&&t->dayhp==5);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(15);keys=0;TICKS(2);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_Y;TICKS(1);keys=0;TICKS(4);assert(t->escortfoehits>=1);printf("PASS C provisional close Bat reaction on bright faceted form\n");
 ew=110;while(t->escortfoecontacts<2&&ew--)TICKS(1);assert(t->escortfoecontacts==2&&t->dayhp==4&&t->daydamage==1);TICKS(4);assert(t->dayhp==4);printf("PASS C second encounter produces observed 5/5 to 4/5 change\n");
 TICKS(55);assert(t->dayhp==4&&t->escortfoecontacts==2);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(10);keys=0;TICKS(2);assert(t->x==250);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(9);keys=0;TICKS(2);assert(t->z==3240&&(t->escortgold&2));printf("PASS C second local gold contact, 4/5 retained\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_LEFT;TICKS(37);keys=0;TICKS(2);assert(t->x==-120);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(68);keys=0;TICKS(2);assert(t->z==3920&&t->escortflowers&&(t->escortgold&4)&&t->dayhp==4);printf("PASS C pink faceted blooms reached beyond dark foliage\n");
 if(!strcmp(argv[4],"escortplayerentry")){
  #define PLAYERREC(tag,i) do {printf("PLAYERENTRY %s %d frame %u root %d %d %d hp %u walls %u drop %u\n",tag,i,t->frames,t->x,t->y,t->z,t->dayhp,t->escortwalls,t->packetdrops);assert(!t->packetdrops&&!t->overflow);if(argc>5){uint8_t*ram=retro_get_memory_data(RETRO_MEMORY_SYSTEM_RAM);unsigned a=strtoul(argv[5],0,16)&0x1fffff;int v[10];memcpy(v,ram+a,sizeof v);printf("BODY %s %d frame %u root %d %d %d poseframe %d verts %d xmin %d xmax %d zmin %d zmax %d exact %d depth %d footprint %d maxr2 %d\n",tag,i,t->frames,t->x,t->y,t->z,v[0],v[1],v[2],v[3],v[4],v[5],v[6],v[7],v[8],v[9]);}}while(0)
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(35);keys=0;TICKS(3);assert(t->x>=225&&t->x<=240);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;for(int i=0;i<60;i++){TICKS(1);PLAYERREC("edgeentry",i);}keys=0;TICKS(2);
  assert(t->z==4220||t->z==4300);int edge=t->z;PLAYERREC("entryblocked",0);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_LEFT;for(int i=0;i<11;i++){TICKS(1);PLAYERREC("inward",i);}keys=0;TICKS(2);assert(t->x<=145&&t->x>=100);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;while(t->z<4300){TICKS(1);PLAYERREC("centerentry",t->z);}keys=0;TICKS(2);assert(t->z==4300);
  keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);for(int i=0;i<20;i++){TICKS(1);PLAYERREC("enterjump",i);}keys=0;for(int i=0;i<30;i++){TICKS(1);PLAYERREC("land",i);}assert(t->z>4400&&t->y==-215&&t->dayhp==4);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_DOWN;for(int i=0;i<95;i++){TICKS(1);PLAYERREC("back",i);}
  keys|=1u<<RETRO_DEVICE_ID_JOYPAD_B;for(int i=0;i<20;i++){TICKS(1);PLAYERREC("exitjump",i);}keys=0;TICKS(50);assert(t->z<4220&&t->dayhp==4);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;for(int i=0;i<20;i++){TICKS(1);PLAYERREC("exitfree",i);}keys=0;TICKS(2);assert(t->x>=230&&t->escortactive&&t->dayhp==4);printf("PASS PLAYERENTRY actual entry block/centering (edge %d), jump, retreat and free movement outside corridor\n",edge);retro_unload_game();retro_deinit();dlclose(h);return 0;
  #undef PLAYERREC
 }
 if(!strcmp(argv[4],"escortnpcapproach")){
  #define AR(tag,i) do {printf("NPCAPP %s %d frame %u root %d %d %d npc %d %d heading %d hp %u moves %u drop %u eye %d %d %d yaw %d zoom %u blocked %d\n",tag,i,t->frames,t->x,t->y,t->z,(int)t->escortnpcx,(int)t->escortnpcz,t->heading,t->dayhp,t->escortmoves,t->packetdrops,t->camx,t->camy,t->camz,t->yaw,t->zoom,t->camblocked);assert(!t->packetdrops&&!t->overflow);}while(0)
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(35);keys=0;TICKS(100);assert(t->x>=225&&t->x<=240);AR("start",0);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;for(int i=0;i<60;i++){TICKS(1);AR("entry",i);}keys=0;TICKS(2);assert(t->z==4300);
  keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);for(int i=0;i<20;i++){TICKS(1);AR("jump",i);}keys=0;for(int i=0;i<100;i++){TICKS(1);AR("hold",i);}
  assert(t->z>4400&&t->y==-215&&t->dayhp==4&&t->escortactive);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_DOWN;for(int i=0;i<95;i++){TICKS(1);AR("retreat",i);}keys=(1u<<RETRO_DEVICE_ID_JOYPAD_DOWN)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);for(int i=0;i<20;i++){TICKS(1);AR("exitjump",i);}keys=0;for(int i=0;i<100;i++){TICKS(1);AR("exit",i);}
  assert(t->z<4240&&t->dayhp==4&&t->escortactive);
  printf("PASS NPCAPP actual lateral edge entry, jump, settle and retreat\n");retro_unload_game();retro_deinit();dlclose(h);return 0;
  #undef AR
 }
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(60);keys=0;TICKS(2);assert(t->z==4300&&t->y==-185);
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(20);keys=0;TICKS(18);assert(t->z>4400&&t->y==-215&&t->escortstone&&t->dayhp==4);printf("PASS C raised stone threshold reached, no inferred nest delivery\n");


  assert(t->x==-120&&t->z<=4700&&t->z>4400);keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS((4700-t->z)/10);keys=0;TICKS(3);assert(t->z==4700&&t->dayhp==4&&t->escortactive);
 if(!strcmp(argv[4],"escortnpcwallclose")){EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);assert(t->zoom==1);}
 #define NPCREC(tag,i) do {printf("NPCWALL %s %d frame %u root %d %d %d npc %d %d heading %d hp %u moves %u drop %u eye %d %d %d yaw %d zoom %u blocked %d\n",tag,i,t->frames,t->x,t->y,t->z,(int)t->escortnpcx,(int)t->escortnpcz,t->heading,t->dayhp,t->escortmoves,t->packetdrops,t->camx,t->camy,t->camz,t->yaw,t->zoom,t->camblocked);assert(!t->packetdrops&&!t->overflow);if(argc>5){uint8_t*ram=retro_get_memory_data(RETRO_MEMORY_SYSTEM_RAM);unsigned a=strtoul(argv[5],0,16)&0x1fffff;int v[10];memcpy(v,ram+a,sizeof v);printf("BODY %s %d frame %u root %d %d %d poseframe %d verts %d xmin %d xmax %d zmin %d zmax %d exact %d depth %d footprint %d maxr2 %d\n",tag,i,t->frames,t->x,t->y,t->z,v[0],v[1],v[2],v[3],v[4],v[5],v[6],v[7],v[8],v[9]);}}while(0)
 #define NPCSHOT(tag,i) do{char file[96];snprintf(file,sizeof file,"build/npcwall-%s-%03d.ppm",tag,i);shot(file);}while(0)
 if(!strcmp(argv[4],"escortbatbench")){
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(80);keys=0;TICKS(3);assert(t->x==140&&t->z==4700&&t->dayhp==4);
  unsigned start=t->frames,peak=0,maxpoly=0,last=t->frames,presses=0;
  for(unsigned v=0;v<1200;v++){
   unsigned phase=(t->frames-start)%32;
   keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;
   if(phase==0){keys|=1u<<RETRO_DEVICE_ID_JOYPAD_Y;}
   if(phase==16){keys|=1u<<RETRO_DEVICE_ID_JOYPAD_A;}
   if(phase==8){keys|=1u<<RETRO_DEVICE_ID_JOYPAD_B;}
   retro_run();if(t->frames!=last){last=t->frames;if(phase==0||phase==16)presses++;assert(!t->packetdrops&&!t->overflow&&t->x==140&&t->z==4700&&t->dayhp==4);}
   if(t->packetbytes>peak)peak=t->packetbytes;if(t->packetpolys>maxpoly)maxpoly=t->packetpolys;
  }
  printf("BATBENCH 1200 VBlanks updates %u presses %u peakbytes %u maxpoly %u overflow %u drop %u\n",t->frames-start,presses,peak,maxpoly,t->overflow,t->packetdrops);
  assert(presses>10);printf("PASS BATBENCH repeated real attack and jump at wall\n");retro_unload_game();retro_deinit();dlclose(h);return 0;
 }
 if(!strcmp(argv[4],"escortplayercombat")){
  for(int side=0;side<2;side++){
   unsigned dir=1u<<(side?RETRO_DEVICE_ID_JOYPAD_LEFT:RETRO_DEVICE_ID_JOYPAD_RIGHT);
   keys=dir;for(int i=0;i<80;i++){TICKS(1);NPCREC("combatapproach",i);}keys=0;TICKS(3);
   int xx=t->x,zz=t->z;assert(t->dayhp==4&&t->escortactive);
   for(int a=0;a<2;a++){
    unsigned attack=1u<<(a?RETRO_DEVICE_ID_JOYPAD_A:RETRO_DEVICE_ID_JOYPAD_Y);
    keys=dir|attack;TICKS(1);NPCREC("hit",0);keys=dir;for(int i=1;i<30;i++){TICKS(1);NPCREC("hit",i);if(i==7||i==15||i==23){char tag[32];snprintf(tag,sizeof tag,"combat-%d-%d-hit",side,a);NPCSHOT(tag,i);}}
    keys=dir|(1u<<RETRO_DEVICE_ID_JOYPAD_B)|attack;TICKS(1);NPCREC("airhit",0);keys=dir;for(int i=1;i<38;i++){TICKS(1);NPCREC("airhit",i);if(i==7||i==15||i==23){char tag[32];snprintf(tag,sizeof tag,"combat-%d-%d-air",side,a);NPCSHOT(tag,i);}}
   }
   keys=0;TICKS(3);assert(t->x==xx&&t->z==zz&&t->dayhp==4&&t->y==-215);
   unsigned inward=1u<<(side?RETRO_DEVICE_ID_JOYPAD_RIGHT:RETRO_DEVICE_ID_JOYPAD_LEFT);
   keys=inward;TICKS(10);keys=0;TICKS(2);NPCREC("combatretreat",0);assert(t->x!=xx);
  }
  printf("PASS PLAYERCOMBAT actual two edge attacks, jumps and inward retreats\n");retro_unload_game();retro_deinit();dlclose(h);return 0;
 }
 for(int side=0;side<3;side++){
  const int targets[]={260,-260,0};int dest=targets[side];keys=dest>t->x?1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT:1u<<RETRO_DEVICE_ID_JOYPAD_LEFT;int ticks=abs(dest-t->x)/10+15;
  for(int k=0;k<ticks&&t->x!=dest;k++){TICKS(1);NPCREC("approach",k);}if(side<2){for(int k=0;k<40;k++){TICKS(1);NPCREC("wallhold",k);}keys|=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(1);NPCREC("jump",0);keys&=~(1u<<RETRO_DEVICE_ID_JOYPAD_B);for(int k=1;k<38;k++){TICKS(1);NPCREC("jump",k);}}keys=0;TICKS(2);int holdx=t->x;assert(t->z==4700);
  for(int k=0;k<100;k++){TICKS(1);NPCREC("settle",k);}
  for(int k=0;k<128;k++){keys=1u<<RETRO_DEVICE_ID_JOYPAD_R;TICKS(1);NPCREC("orbit",k);if(k%16==15)NPCSHOT((side==0?"right":side==1?"left":"center"),k);}
  keys=0;TICKS(2);assert(t->yaw==0&&t->x==holdx&&t->escortactive);
 }
 printf("PASS NPCWALL three actual interior edge approaches and orbits\n");retro_unload_game();retro_deinit();dlclose(h);return 0;
 #undef NPCREC
 #undef NPCSHOT
 #undef EA_TAP
 }
 if(argc>4&&!strcmp(argv[4],"escortpacket")){
  #define EA_TAP(mask) do{keys=(mask);TICKS(2);keys=0;TICKS(2);}while(0)
  unsigned da,na,aa,ds,cap;assert(argc>5&&sscanf(argv[5],"%x,%x,%x,%x,%u",&da,&na,&aa,&ds,&cap)==5);
  da&=0x1fffff;na&=0x1fffff;aa&=0x1fffff;assert(ds%2==0&&ds/2>cap);
  #define PACKUSED() (t->packetbytes)
  #define EP_ORBIT(label) do{unsigned of=t->overflow,max=0,peak=0;int x=t->x,y=t->y,z=t->z;unsigned first=t->frames;for(int j=1;j<=128;j++){keys=1u<<RETRO_DEVICE_ID_JOYPAD_R;unsigned before=t->overflow;TICKS(1);unsigned used=PACKUSED();if(used>max)max=used;if(t->packetpolys>peak)peak=t->packetpolys;printf("PACKET %s %d frame %u yaw %d bytes %u polys %u drop %u\n",label,j,t->frames,t->yaw,used,t->packetpolys,t->packetdrops);if(j%8==0){char file[96];snprintf(file,sizeof file,"build/escortpacket-%s-%03d.ppm",label,j);shot(file);}}keys=0;TICKS(2);assert(t->x==x&&t->y==y&&t->z==z&&t->yaw==0&&t->dayhp==4&&t->escortactive);printf("PACKETSUMMARY %s root %d %d %d zoom %u hp %u frames %u bytes %u polys %u drop %u cap %u\n",label,x,y,z,t->zoom,t->dayhp,t->frames-first,max,peak,t->overflow-of,cap);}while(0)
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_B);assert(t->menustate==2);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  for(int j=0;j<5;j++)EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_LEFT);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_LEFT);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  assert(t->menusub==6&&t->menulevel==3&&t->menuarea==5&&t->menurow==3);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  unsigned eb=20;while(t->menuarea!=13&&eb--){EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT);}
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_DOWN);assert(t->menuarea==13&&t->menusub==6&&t->menulevel==3);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(2);keys=0;TICKS(3);assert(t->scene==8&&!t->menustate&&t->dayhp==5&&t->z==0);printf("PASS C selector 6/1/13 opens distinct dark foliage area\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(45);keys=0;TICKS(2);assert(t->z==450&&t->escortroot&&t->dayhp==5);printf("PASS C traversable curved turquoise root\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(50);keys=0;TICKS(3);assert(t->z==810&&t->escortpillar&&t->escortwalls&&t->y==0);printf("PASS C carved pillar approached, raised step collision\n");
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(20);keys=0;TICKS(18);assert(t->z>=960&&t->z<=990&&t->y==-50&&t->escorttiers==1);printf("PASS C first local blue stone tier jump\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(30);keys=0;TICKS(2);assert(t->z==1040);
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(20);keys=0;TICKS(18);assert(t->z>=1190&&t->y==-100&&t->escorttiers==3);printf("PASS C second local blue stone tier jump\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(25);keys=0;TICKS(2);assert(t->z==1260);
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(20);keys=0;TICKS(18);assert(t->z>=1410&&t->y==-150&&t->escorttiers==7);printf("PASS C third local blue stone tier jump\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(10);keys=0;TICKS(2);assert(t->z==1440);
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(20);keys=0;TICKS(18);assert(t->z>=1600&&t->y==-185&&t->escorttiers==15&&t->escortlands==4);printf("PASS C upper mossy ledge reached by normal input\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(30);keys=0;TICKS(3);assert(t->z==1650&&t->escortdialog&&t->escortseen&&!t->escortactive&&t->dayhp==5);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(65);keys=0;TICKS(2);assert(t->escortdialog&&!t->x&&t->z==1650);printf("PASS C observed escort caption, input frozen during reading\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(1);keys=0;TICKS(4);assert(!t->escortdialog&&t->escortactive&&t->escortmoves);printf("PASS C local request acceptance releases normal movement\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(36);keys=0;TICKS(3);assert(t->z==2010&&t->escortmoves>15&&t->escortnpcz>1650&&t->dayhp==5);printf("PASS C pale winged form flutters near Alice during movement\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(65);keys=0;TICKS(3);assert(t->z==2300&&t->escortactive&&t->dayhp==5&&!t->overflow);printf("PASS C ledge brink prevents grounded movement into gap\n");
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(6);keys=0;TICKS(55);assert(t->z==2300&&t->escortvoids==1&&t->dayhp==5);printf("PASS C provisional recovery from gap keeps health and escort state\n");
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(22);keys=0;TICKS(18);assert(t->z==2520&&t->y==-185&&t->escortlate&&t->escortactive);printf("PASS C local gap jump reaches blue-wall clearing\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(14);keys=0;TICKS(3);assert(t->z==2660&&(t->escortgold&1)&&t->escortgoldflash&&t->dayhp==5);printf("PASS C gold contact near blue wall, no invented reward\n");
 unsigned ew=100;while(!t->escortfoecontacts&&ew--)TICKS(1);assert(t->escortfoecontacts==1&&t->dayhp==5&&t->escortfoestage==2);printf("PASS C first bright winged encounter and red reaction, HUD stays 5/5\n");
 TICKS(48);assert(t->escortfoestage==3&&t->dayhp==5&&t->escortfoecontacts==1);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(49);keys=0;TICKS(2);assert(t->z==3150&&t->escortfoestage==4&&t->dayhp==5);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(15);keys=0;TICKS(2);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_Y;TICKS(1);keys=0;TICKS(4);assert(t->escortfoehits>=1);printf("PASS C provisional close Bat reaction on bright faceted form\n");
 ew=110;while(t->escortfoecontacts<2&&ew--)TICKS(1);assert(t->escortfoecontacts==2&&t->dayhp==4&&t->daydamage==1);TICKS(4);assert(t->dayhp==4);printf("PASS C second encounter produces observed 5/5 to 4/5 change\n");
 TICKS(55);assert(t->dayhp==4&&t->escortfoecontacts==2);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(10);keys=0;TICKS(2);assert(t->x==250);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(9);keys=0;TICKS(2);assert(t->z==3240&&(t->escortgold&2));printf("PASS C second local gold contact, 4/5 retained\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_LEFT;TICKS(37);keys=0;TICKS(2);assert(t->x==-120);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(68);keys=0;TICKS(2);assert(t->z==3920&&t->escortflowers&&(t->escortgold&4)&&t->dayhp==4);printf("PASS C pink faceted blooms reached beyond dark foliage\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(60);keys=0;TICKS(2);assert(t->z==4300&&t->y==-185);
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(20);keys=0;TICKS(18);assert(t->z>4400&&t->y==-215&&t->escortstone&&t->dayhp==4);printf("PASS C raised stone threshold reached, no inferred nest delivery\n");


  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(90);keys=0;TICKS(3);assert(t->z==5040&&t->escortinner&&t->dayhp==4&&t->y==-215);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(12);keys=0;TICKS(2);assert(t->x==0);
  EP_ORBIT("interior-center");EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);EP_ORBIT("interior-center-close");EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(22);keys=0;TICKS(2);assert(t->x==220);EP_ORBIT("interior-right");EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);EP_ORBIT("interior-right-close");EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_LEFT;TICKS(44);keys=0;TICKS(2);assert(t->x==-220);EP_ORBIT("interior-left");EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);EP_ORBIT("interior-left-close");EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(10);keys=0;TICKS(2);assert(t->x==-120);
  keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(20);keys=0;TICKS(18);assert(t->z>=5200&&t->y==-260&&t->escortnewlands==1);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(20);keys=0;TICKS(2);assert(t->z==5270);
  keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(20);keys=0;TICKS(18);assert(t->z>=5440&&t->y==-290&&t->escortgreen&&t->escortnewlands==2&&t->dayhp==4);
  EP_ORBIT("green-entry");EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);EP_ORBIT("green-entry-close");EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(30);keys=0;TICKS(2);assert(t->x==180);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(6);keys=0;TICKS(2);assert(t->z>=5500&&(t->escortgold&8));
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(45);keys=0;TICKS(2);assert(t->escortstem&&t->z>=5950&&t->dayhp==4);
  EP_ORBIT("green-stem");EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);EP_ORBIT("green-stem-close");EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(40);keys=0;TICKS(2);assert(t->z==6040&&t->y==-290);
  keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(10);keys=0;TICKS(35);assert(t->z==6140&&t->y==-220&&t->escortlower&&t->dayhp==4);
  EP_ORBIT("lower");EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);EP_ORBIT("lower-close");EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(20);keys=0;TICKS(2);assert(t->z==6210);
  keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(20);keys=0;TICKS(18);assert(t->z>=6350&&t->y==-290&&t->escortupper&&t->dayhp==4);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(85);keys=0;TICKS(3);assert(t->z==7220&&t->escortleafseen&&t->dayhp==4&&t->escortactive);EP_ORBIT("leaf");EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);EP_ORBIT("leaf-close");EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(60);keys=0;TICKS(2);assert(t->z==7790&&t->y==-290);
  keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(12);keys=0;TICKS(35);assert(t->z==7910&&t->y==-230&&t->escortlastlower&&t->dayhp==4);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(20);keys=0;TICKS(2);assert(t->z==7990);
  keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(20);keys=0;TICKS(18);assert(t->z>=8140&&t->y==-290&&t->escortlastupper&&t->dayhp==4);EP_ORBIT("last-flowers");EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);EP_ORBIT("last-flowers-close");EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(70);keys=0;TICKS(2);assert(t->z>=8840&&t->escortlaststem&&t->dayhp==4);EP_ORBIT("last-stem");EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);EP_ORBIT("last-stem-close");EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(31);keys=0;TICKS(2);assert(t->x==490);EP_ORBIT("last-right-edge");EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);EP_ORBIT("last-right-edge-close");EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_LEFT;TICKS(98);keys=0;TICKS(2);assert(t->x==-490);EP_ORBIT("last-left-edge");EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);EP_ORBIT("last-left-edge-close");EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);
  printf("PACKETTOTAL overflow %u cap %u\n",t->overflow,cap);
  if(cap>96*1024)assert(!t->overflow);
  retro_unload_game();retro_deinit();dlclose(h);return 0;
  #undef EP_ORBIT
  #undef PACKUSED
  #undef EA_TAP
 }

 if(argc>4&&!strcmp(argv[4],"escortstone")){
  #define EA_TAP(mask) do{keys=(mask);TICKS(2);keys=0;TICKS(2);}while(0)
  #define ES_SHOT(tag) do{char file[96];snprintf(file,sizeof file,"build/escortstone-%s.ppm",tag);shot(file);printf("ESCORTSTONE %s frame %u root %d %d %d yaw %d heading %d zoom %u lands %u walls %u hp %u contacts %u active %u overflow %u polys %u\n",tag,t->frames,t->x,t->y,t->z,t->yaw,t->heading,t->zoom,t->escortlands,t->escortwalls,t->dayhp,t->escortfoecontacts,t->escortactive,t->overflow,t->polys);}while(0)
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_B);assert(t->menustate==2);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  for(int j=0;j<5;j++)EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_LEFT);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_LEFT);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  assert(t->menusub==6&&t->menulevel==3&&t->menuarea==5&&t->menurow==3);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  unsigned eb=20;while(t->menuarea!=13&&eb--){EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT);}
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_DOWN);assert(t->menuarea==13&&t->menusub==6&&t->menulevel==3);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(2);keys=0;TICKS(3);assert(t->scene==8&&!t->menustate&&t->dayhp==5&&t->z==0);printf("PASS C selector 6/1/13 opens distinct dark foliage area\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(45);keys=0;TICKS(2);assert(t->z==450&&t->escortroot&&t->dayhp==5);printf("PASS C traversable curved turquoise root\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(50);keys=0;TICKS(3);assert(t->z==810&&t->escortpillar&&t->escortwalls&&t->y==0);printf("PASS C carved pillar approached, raised step collision\n");
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(20);keys=0;TICKS(18);assert(t->z>=960&&t->z<=990&&t->y==-50&&t->escorttiers==1);printf("PASS C first local blue stone tier jump\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(30);keys=0;TICKS(2);assert(t->z==1040);
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(20);keys=0;TICKS(18);assert(t->z>=1190&&t->y==-100&&t->escorttiers==3);printf("PASS C second local blue stone tier jump\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(25);keys=0;TICKS(2);assert(t->z==1260);
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(20);keys=0;TICKS(18);assert(t->z>=1410&&t->y==-150&&t->escorttiers==7);printf("PASS C third local blue stone tier jump\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(10);keys=0;TICKS(2);assert(t->z==1440);
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(20);keys=0;TICKS(18);assert(t->z>=1600&&t->y==-185&&t->escorttiers==15&&t->escortlands==4);printf("PASS C upper mossy ledge reached by normal input\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(30);keys=0;TICKS(3);assert(t->z==1650&&t->escortdialog&&t->escortseen&&!t->escortactive&&t->dayhp==5);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(65);keys=0;TICKS(2);assert(t->escortdialog&&!t->x&&t->z==1650);printf("PASS C observed escort caption, input frozen during reading\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(1);keys=0;TICKS(4);assert(!t->escortdialog&&t->escortactive&&t->escortmoves);printf("PASS C local request acceptance releases normal movement\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(36);keys=0;TICKS(3);assert(t->z==2010&&t->escortmoves>15&&t->escortnpcz>1650&&t->dayhp==5);printf("PASS C pale winged form flutters near Alice during movement\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(65);keys=0;TICKS(3);assert(t->z==2300&&t->escortactive&&t->dayhp==5&&!t->overflow);printf("PASS C ledge brink prevents grounded movement into gap\n");
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(6);keys=0;TICKS(55);assert(t->z==2300&&t->escortvoids==1&&t->dayhp==5);printf("PASS C provisional recovery from gap keeps health and escort state\n");
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(22);keys=0;TICKS(18);assert(t->z==2520&&t->y==-185&&t->escortlate&&t->escortactive);printf("PASS C local gap jump reaches blue-wall clearing\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(14);keys=0;TICKS(3);assert(t->z==2660&&(t->escortgold&1)&&t->escortgoldflash&&t->dayhp==5);printf("PASS C gold contact near blue wall, no invented reward\n");
 unsigned ew=100;while(!t->escortfoecontacts&&ew--)TICKS(1);assert(t->escortfoecontacts==1&&t->dayhp==5&&t->escortfoestage==2);printf("PASS C first bright winged encounter and red reaction, HUD stays 5/5\n");
 TICKS(48);assert(t->escortfoestage==3&&t->dayhp==5&&t->escortfoecontacts==1);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(49);keys=0;TICKS(2);assert(t->z==3150&&t->escortfoestage==4&&t->dayhp==5);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(15);keys=0;TICKS(2);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_Y;TICKS(1);keys=0;TICKS(4);assert(t->escortfoehits>=1);printf("PASS C provisional close Bat reaction on bright faceted form\n");
 ew=110;while(t->escortfoecontacts<2&&ew--)TICKS(1);assert(t->escortfoecontacts==2&&t->dayhp==4&&t->daydamage==1);TICKS(4);assert(t->dayhp==4);printf("PASS C second encounter produces observed 5/5 to 4/5 change\n");
 TICKS(55);assert(t->dayhp==4&&t->escortfoecontacts==2);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(10);keys=0;TICKS(2);assert(t->x==250);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(9);keys=0;TICKS(2);assert(t->z==3240&&(t->escortgold&2));printf("PASS C second local gold contact, 4/5 retained\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_LEFT;TICKS(37);keys=0;TICKS(2);assert(t->x==-120);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(68);keys=0;TICKS(2);assert(t->z==3920&&t->escortflowers&&(t->escortgold&4)&&t->dayhp==4);printf("PASS C pink faceted blooms reached beyond dark foliage\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(60);keys=0;TICKS(2);assert(t->z==4300&&t->y==-185);
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(20);keys=0;TICKS(18);assert(t->z>4400&&t->y==-215&&t->escortstone&&t->dayhp==4);printf("PASS C raised stone threshold reached, no inferred nest delivery\n");


  ES_SHOT("arrival");
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(12);keys=0;TICKS(2);assert(t->x==0);ES_SHOT("center");
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);ES_SHOT("center-close");EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(22);keys=0;TICKS(2);assert(t->x==220);ES_SHOT("right");
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);ES_SHOT("right-close");EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_LEFT;TICKS(44);keys=0;TICKS(2);assert(t->x==-220);ES_SHOT("left");
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);ES_SHOT("left-close");EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(22);keys=0;TICKS(2);assert(t->x==0);
  unsigned target[]={4600,4750,4900,5040};for(int i=0;i<4;i++){assert(t->z<target[i]);keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS((target[i]-t->z)/10);keys=0;TICKS(2);assert(t->z==target[i]);char tag[24];snprintf(tag,sizeof tag,"inner-%u",target[i]);ES_SHOT(tag);}
  for(int i=0;i<4;i++){keys=1u<<RETRO_DEVICE_ID_JOYPAD_R;TICKS(32);keys=0;TICKS(2);char tag[24];snprintf(tag,sizeof tag,"orbit-%d",i);ES_SHOT(tag);}
  assert(t->yaw==0&&t->z==5040&&t->dayhp==4&&t->escortinner&&t->escortactive&&!t->overflow);
  unsigned ef=t->frames,maxpoly=0;for(int v=0;v<600;v++){retro_run();if(t->polys>maxpoly)maxpoly=t->polys;}
  printf("PASS ESCORTSTONE 600 VBlanks updates %u max polygons %u overflow %u\n",t->frames-ef,maxpoly,t->overflow);
  retro_unload_game();retro_deinit();dlclose(h);return 0;
  #undef ES_SHOT
  #undef EA_TAP
 }

 if(argc>4&&!strcmp(argv[4],"escortgreen")){
  #define EA_TAP(mask) do{keys=(mask);TICKS(2);keys=0;TICKS(2);}while(0)
  #define EG_SHOT(tag) do{char file[96];snprintf(file,sizeof file,"build/escortgreen-%s.ppm",tag);shot(file);printf("ESCORTGREEN %s frame %u root %d %d %d yaw %d heading %d zoom %u lands %u walls %u hp %u contacts %u active %u overflow %u polys %u\n",tag,t->frames,t->x,t->y,t->z,t->yaw,t->heading,t->zoom,t->escortlands,t->escortwalls,t->dayhp,t->escortfoecontacts,t->escortactive,t->overflow,t->polys);}while(0)
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_B);assert(t->menustate==2);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  for(int j=0;j<5;j++)EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_LEFT);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_LEFT);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  assert(t->menusub==6&&t->menulevel==3&&t->menuarea==5&&t->menurow==3);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  unsigned eb=20;while(t->menuarea!=13&&eb--){EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT);}
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_DOWN);assert(t->menuarea==13&&t->menusub==6&&t->menulevel==3);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(2);keys=0;TICKS(3);assert(t->scene==8&&!t->menustate&&t->dayhp==5&&t->z==0);printf("PASS C selector 6/1/13 opens distinct dark foliage area\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(45);keys=0;TICKS(2);assert(t->z==450&&t->escortroot&&t->dayhp==5);printf("PASS C traversable curved turquoise root\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(50);keys=0;TICKS(3);assert(t->z==810&&t->escortpillar&&t->escortwalls&&t->y==0);printf("PASS C carved pillar approached, raised step collision\n");
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(20);keys=0;TICKS(18);assert(t->z>=960&&t->z<=990&&t->y==-50&&t->escorttiers==1);printf("PASS C first local blue stone tier jump\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(30);keys=0;TICKS(2);assert(t->z==1040);
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(20);keys=0;TICKS(18);assert(t->z>=1190&&t->y==-100&&t->escorttiers==3);printf("PASS C second local blue stone tier jump\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(25);keys=0;TICKS(2);assert(t->z==1260);
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(20);keys=0;TICKS(18);assert(t->z>=1410&&t->y==-150&&t->escorttiers==7);printf("PASS C third local blue stone tier jump\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(10);keys=0;TICKS(2);assert(t->z==1440);
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(20);keys=0;TICKS(18);assert(t->z>=1600&&t->y==-185&&t->escorttiers==15&&t->escortlands==4);printf("PASS C upper mossy ledge reached by normal input\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(30);keys=0;TICKS(3);assert(t->z==1650&&t->escortdialog&&t->escortseen&&!t->escortactive&&t->dayhp==5);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(65);keys=0;TICKS(2);assert(t->escortdialog&&!t->x&&t->z==1650);printf("PASS C observed escort caption, input frozen during reading\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(1);keys=0;TICKS(4);assert(!t->escortdialog&&t->escortactive&&t->escortmoves);printf("PASS C local request acceptance releases normal movement\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(36);keys=0;TICKS(3);assert(t->z==2010&&t->escortmoves>15&&t->escortnpcz>1650&&t->dayhp==5);printf("PASS C pale winged form flutters near Alice during movement\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(65);keys=0;TICKS(3);assert(t->z==2300&&t->escortactive&&t->dayhp==5&&!t->overflow);printf("PASS C ledge brink prevents grounded movement into gap\n");
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(6);keys=0;TICKS(55);assert(t->z==2300&&t->escortvoids==1&&t->dayhp==5);printf("PASS C provisional recovery from gap keeps health and escort state\n");
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(22);keys=0;TICKS(18);assert(t->z==2520&&t->y==-185&&t->escortlate&&t->escortactive);printf("PASS C local gap jump reaches blue-wall clearing\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(14);keys=0;TICKS(3);assert(t->z==2660&&(t->escortgold&1)&&t->escortgoldflash&&t->dayhp==5);printf("PASS C gold contact near blue wall, no invented reward\n");
 unsigned ew=100;while(!t->escortfoecontacts&&ew--)TICKS(1);assert(t->escortfoecontacts==1&&t->dayhp==5&&t->escortfoestage==2);printf("PASS C first bright winged encounter and red reaction, HUD stays 5/5\n");
 TICKS(48);assert(t->escortfoestage==3&&t->dayhp==5&&t->escortfoecontacts==1);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(49);keys=0;TICKS(2);assert(t->z==3150&&t->escortfoestage==4&&t->dayhp==5);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(15);keys=0;TICKS(2);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_Y;TICKS(1);keys=0;TICKS(4);assert(t->escortfoehits>=1);printf("PASS C provisional close Bat reaction on bright faceted form\n");
 ew=110;while(t->escortfoecontacts<2&&ew--)TICKS(1);assert(t->escortfoecontacts==2&&t->dayhp==4&&t->daydamage==1);TICKS(4);assert(t->dayhp==4);printf("PASS C second encounter produces observed 5/5 to 4/5 change\n");
 TICKS(55);assert(t->dayhp==4&&t->escortfoecontacts==2);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(10);keys=0;TICKS(2);assert(t->x==250);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(9);keys=0;TICKS(2);assert(t->z==3240&&(t->escortgold&2));printf("PASS C second local gold contact, 4/5 retained\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_LEFT;TICKS(37);keys=0;TICKS(2);assert(t->x==-120);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(68);keys=0;TICKS(2);assert(t->z==3920&&t->escortflowers&&(t->escortgold&4)&&t->dayhp==4);printf("PASS C pink faceted blooms reached beyond dark foliage\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(60);keys=0;TICKS(2);assert(t->z==4300&&t->y==-185);
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(20);keys=0;TICKS(18);assert(t->z>4400&&t->y==-215&&t->escortstone&&t->dayhp==4);printf("PASS C raised stone threshold reached, no inferred nest delivery\n");


  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(90);keys=0;TICKS(3);assert(t->z==5040&&t->escortinner&&t->dayhp==4&&t->y==-215);
  keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(20);keys=0;TICKS(18);assert(t->z>=5200&&t->y==-260&&t->escortnewlands==1);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(20);keys=0;TICKS(2);assert(t->z==5270);
  keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(20);keys=0;TICKS(18);assert(t->z>=5440&&t->y==-290&&t->escortgreen&&t->escortnewlands==2&&t->dayhp==4);EG_SHOT("entry");
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);EG_SHOT("entry-close");EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(30);keys=0;TICKS(2);assert(t->x==180);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(6);keys=0;TICKS(2);assert(t->z>=5500&&(t->escortgold&8));EG_SHOT("gold");
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(45);keys=0;TICKS(2);assert(t->escortstem&&t->z>=5950&&t->dayhp==4);EG_SHOT("stem");
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(40);keys=0;TICKS(2);assert(t->z==6040&&t->y==-290);EG_SHOT("lower-edge");
  keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(10);keys=0;TICKS(35);assert(t->z==6140&&t->y==-220&&t->escortlower&&t->dayhp==4);EG_SHOT("lower");
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(20);keys=0;TICKS(2);assert(t->z==6210);
  keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(20);keys=0;TICKS(18);assert(t->z>=6350&&t->y==-290&&t->escortupper&&t->dayhp==4);EG_SHOT("upper");
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(85);keys=0;TICKS(3);assert(t->z==7220&&t->escortleafseen&&t->dayhp==4&&t->escortactive);EG_SHOT("leaf");
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);EG_SHOT("leaf-close");EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);
  for(int i=0;i<8;i++){keys=1u<<RETRO_DEVICE_ID_JOYPAD_R;TICKS(16);keys=0;TICKS(2);char tag[24];snprintf(tag,sizeof tag,"orbit-%d",i);EG_SHOT(tag);}
  assert(t->yaw==0&&t->z==7220);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(60);keys=0;TICKS(2);assert(t->z==7790&&t->y==-290);
  keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(12);keys=0;TICKS(35);assert(t->z==7910&&t->y==-230&&t->escortlastlower&&t->dayhp==4);EG_SHOT("final-lower");
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(20);keys=0;TICKS(2);assert(t->z==7990);
  keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(20);keys=0;TICKS(18);assert(t->z>=8140&&t->y==-290&&t->escortlastupper&&t->dayhp==4);EG_SHOT("final-flowers");
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(70);keys=0;TICKS(2);assert(t->z>=8840&&t->escortlaststem&&t->dayhp==4);EG_SHOT("final-stem");
  keys=0;unsigned ef=t->frames,maxpoly=0;for(int v=0;v<600;v++){retro_run();if(t->polys>maxpoly)maxpoly=t->polys;}
  printf("PASS ESCORTGREEN 600 VBlanks updates %u max polygons %u overflow %u\n",t->frames-ef,maxpoly,t->overflow);
  assert(!t->overflow);
  retro_unload_game();retro_deinit();dlclose(h);return 0;
  #undef EG_SHOT
  #undef EA_TAP
 }

 if(argc>4&&!strcmp(argv[4],"escortluminous")){
  #define EA_TAP(mask) do{keys=(mask);TICKS(2);keys=0;TICKS(2);}while(0)
  #define EL_SHOT(tag) do{char file[96];snprintf(file,sizeof file,"build/escortluminous-%s.ppm",tag);shot(file);printf("ESCORTLUMINOUS %s frame %u root %d %d %d yaw %d heading %d zoom %u lands %u walls %u hp %u contacts %u active %u seen %u overflow %u polys %u\n",tag,t->frames,t->x,t->y,t->z,t->yaw,t->heading,t->zoom,t->escortlands,t->escortwalls,t->dayhp,t->escortfoecontacts,t->escortactive,t->escortleafseen,t->overflow,t->polys);}while(0)
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_B);assert(t->menustate==2);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  for(int j=0;j<5;j++)EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_LEFT);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_LEFT);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  assert(t->menusub==6&&t->menulevel==3&&t->menuarea==5&&t->menurow==3);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  unsigned eb=20;while(t->menuarea!=13&&eb--){EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT);}
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_DOWN);assert(t->menuarea==13&&t->menusub==6&&t->menulevel==3);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(2);keys=0;TICKS(3);assert(t->scene==8&&!t->menustate&&t->dayhp==5&&t->z==0);printf("PASS C selector 6/1/13 opens distinct dark foliage area\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(45);keys=0;TICKS(2);assert(t->z==450&&t->escortroot&&t->dayhp==5);printf("PASS C traversable curved turquoise root\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(50);keys=0;TICKS(3);assert(t->z==810&&t->escortpillar&&t->escortwalls&&t->y==0);printf("PASS C carved pillar approached, raised step collision\n");
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(20);keys=0;TICKS(18);assert(t->z>=960&&t->z<=990&&t->y==-50&&t->escorttiers==1);printf("PASS C first local blue stone tier jump\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(30);keys=0;TICKS(2);assert(t->z==1040);
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(20);keys=0;TICKS(18);assert(t->z>=1190&&t->y==-100&&t->escorttiers==3);printf("PASS C second local blue stone tier jump\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(25);keys=0;TICKS(2);assert(t->z==1260);
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(20);keys=0;TICKS(18);assert(t->z>=1410&&t->y==-150&&t->escorttiers==7);printf("PASS C third local blue stone tier jump\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(10);keys=0;TICKS(2);assert(t->z==1440);
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(20);keys=0;TICKS(18);assert(t->z>=1600&&t->y==-185&&t->escorttiers==15&&t->escortlands==4);printf("PASS C upper mossy ledge reached by normal input\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(30);keys=0;TICKS(3);assert(t->z==1650&&t->escortdialog&&t->escortseen&&!t->escortactive&&t->dayhp==5);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(65);keys=0;TICKS(2);assert(t->escortdialog&&!t->x&&t->z==1650);printf("PASS C observed escort caption, input frozen during reading\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(1);keys=0;TICKS(4);assert(!t->escortdialog&&t->escortactive&&t->escortmoves);printf("PASS C local request acceptance releases normal movement\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(36);keys=0;TICKS(3);assert(t->z==2010&&t->escortmoves>15&&t->escortnpcz>1650&&t->dayhp==5);printf("PASS C pale winged form flutters near Alice during movement\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(65);keys=0;TICKS(3);assert(t->z==2300&&t->escortactive&&t->dayhp==5&&!t->overflow);printf("PASS C ledge brink prevents grounded movement into gap\n");
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(6);keys=0;TICKS(55);assert(t->z==2300&&t->escortvoids==1&&t->dayhp==5);printf("PASS C provisional recovery from gap keeps health and escort state\n");
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(22);keys=0;TICKS(18);assert(t->z==2520&&t->y==-185&&t->escortlate&&t->escortactive);printf("PASS C local gap jump reaches blue-wall clearing\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(14);keys=0;TICKS(3);assert(t->z==2660&&(t->escortgold&1)&&t->escortgoldflash&&t->dayhp==5);printf("PASS C gold contact near blue wall, no invented reward\n");
 unsigned ew=100;while(!t->escortfoecontacts&&ew--)TICKS(1);assert(t->escortfoecontacts==1&&t->dayhp==5&&t->escortfoestage==2);printf("PASS C first bright winged encounter and red reaction, HUD stays 5/5\n");
 TICKS(48);assert(t->escortfoestage==3&&t->dayhp==5&&t->escortfoecontacts==1);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(49);keys=0;TICKS(2);assert(t->z==3150&&t->escortfoestage==4&&t->dayhp==5);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(15);keys=0;TICKS(2);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_Y;TICKS(1);keys=0;TICKS(4);assert(t->escortfoehits>=1);printf("PASS C provisional close Bat reaction on bright faceted form\n");
 ew=110;while(t->escortfoecontacts<2&&ew--)TICKS(1);assert(t->escortfoecontacts==2&&t->dayhp==4&&t->daydamage==1);TICKS(4);assert(t->dayhp==4);printf("PASS C second encounter produces observed 5/5 to 4/5 change\n");
 TICKS(55);assert(t->dayhp==4&&t->escortfoecontacts==2);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(10);keys=0;TICKS(2);assert(t->x==250);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(9);keys=0;TICKS(2);assert(t->z==3240&&(t->escortgold&2));printf("PASS C second local gold contact, 4/5 retained\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_LEFT;TICKS(37);keys=0;TICKS(2);assert(t->x==-120);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(68);keys=0;TICKS(2);assert(t->z==3920&&t->escortflowers&&(t->escortgold&4)&&t->dayhp==4);printf("PASS C pink faceted blooms reached beyond dark foliage\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(60);keys=0;TICKS(2);assert(t->z==4300&&t->y==-185);
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(20);keys=0;TICKS(18);assert(t->z>4400&&t->y==-215&&t->escortstone&&t->dayhp==4);printf("PASS C raised stone threshold reached, no inferred nest delivery\n");


  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(90);keys=0;TICKS(3);assert(t->z==5040&&t->escortinner&&t->dayhp==4&&t->y==-215);
  keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(20);keys=0;TICKS(18);assert(t->z>=5200&&t->y==-260&&t->escortnewlands==1);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(20);keys=0;TICKS(2);assert(t->z==5270);
  keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(20);keys=0;TICKS(18);assert(t->z>=5440&&t->y==-290&&t->escortgreen&&t->escortnewlands==2&&t->dayhp==4);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(30);keys=0;TICKS(2);assert(t->x==180);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(6);keys=0;TICKS(2);assert(t->z>=5500&&(t->escortgold&8));
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(45);keys=0;TICKS(2);assert(t->escortstem&&t->z>=5950&&t->dayhp==4);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(40);keys=0;TICKS(2);assert(t->z==6040&&t->y==-290);
  keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(10);keys=0;TICKS(35);assert(t->z==6140&&t->y==-220&&t->escortlower&&t->dayhp==4);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(20);keys=0;TICKS(2);assert(t->z==6210);
  keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(20);keys=0;TICKS(18);assert(t->z>=6350&&t->y==-290&&t->escortupper&&t->dayhp==4);

  int target[]={6720,6900,7040,7220};for(int i=0;i<4;i++){assert(t->z<target[i]);keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS((target[i]-t->z)/10);keys=0;TICKS(2);assert(t->z==target[i]);char tag[24];snprintf(tag,sizeof tag,"approach-%d",i);EL_SHOT(tag);}
  assert(t->z==7220&&t->escortleafseen&&t->dayhp==4&&t->escortactive);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);EL_SHOT("close");EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);
  for(int i=0;i<8;i++){keys=1u<<RETRO_DEVICE_ID_JOYPAD_R;TICKS(16);keys=0;TICKS(2);char tag[24];snprintf(tag,sizeof tag,"orbit-%d",i);EL_SHOT(tag);}
  assert(t->yaw==0&&t->z==7220);
  unsigned ef=t->frames,maxpoly=0;for(int v=0;v<600;v++){retro_run();if(t->packetpolys>maxpoly)maxpoly=t->packetpolys;}
  printf("PASS ESCORTLUMINOUS 600 VBlanks updates %u max polygons %u overflow %u\n",t->frames-ef,maxpoly,t->overflow);
  for(int i=0;i<3;i++){keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(10);keys=0;TICKS(2);char tag[24];snprintf(tag,sizeof tag,"pass-%d",i);EL_SHOT(tag);}
  assert(t->z==7520&&t->dayhp==4&&t->escortleafseen&&t->escortactive&&!t->overflow);
  retro_unload_game();retro_deinit();dlclose(h);return 0;
  #undef EL_SHOT
  #undef EA_TAP
 }

 if(argc>4&&!strcmp(argv[4],"escortbloom")){
  #define EA_TAP(mask) do{keys=(mask);TICKS(2);keys=0;TICKS(2);}while(0)
  #define EB_SHOT(tag) do{char file[96];snprintf(file,sizeof file,"build/escortbloom-%s.ppm",tag);shot(file);printf("ESCORTBLOOM %s frame %u root %d %d %d yaw %d heading %d zoom %u lands %u walls %u hp %u contacts %u active %u overflow %u polys %u\n",tag,t->frames,t->x,t->y,t->z,t->yaw,t->heading,t->zoom,t->escortlands,t->escortwalls,t->dayhp,t->escortfoecontacts,t->escortactive,t->overflow,t->polys);}while(0)
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_B);assert(t->menustate==2);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  for(int j=0;j<5;j++)EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_LEFT);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_LEFT);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  assert(t->menusub==6&&t->menulevel==3&&t->menuarea==5&&t->menurow==3);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  unsigned eb=20;while(t->menuarea!=13&&eb--){EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT);}
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_DOWN);assert(t->menuarea==13&&t->menusub==6&&t->menulevel==3);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(2);keys=0;TICKS(3);assert(t->scene==8&&!t->menustate&&t->dayhp==5&&t->z==0);printf("PASS C selector 6/1/13 opens distinct dark foliage area\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(45);keys=0;TICKS(2);assert(t->z==450&&t->escortroot&&t->dayhp==5);printf("PASS C traversable curved turquoise root\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(50);keys=0;TICKS(3);assert(t->z==810&&t->escortpillar&&t->escortwalls&&t->y==0);printf("PASS C carved pillar approached, raised step collision\n");
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(20);keys=0;TICKS(18);assert(t->z>=960&&t->z<=990&&t->y==-50&&t->escorttiers==1);printf("PASS C first local blue stone tier jump\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(30);keys=0;TICKS(2);assert(t->z==1040);
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(20);keys=0;TICKS(18);assert(t->z>=1190&&t->y==-100&&t->escorttiers==3);printf("PASS C second local blue stone tier jump\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(25);keys=0;TICKS(2);assert(t->z==1260);
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(20);keys=0;TICKS(18);assert(t->z>=1410&&t->y==-150&&t->escorttiers==7);printf("PASS C third local blue stone tier jump\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(10);keys=0;TICKS(2);assert(t->z==1440);
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(20);keys=0;TICKS(18);assert(t->z>=1600&&t->y==-185&&t->escorttiers==15&&t->escortlands==4);printf("PASS C upper mossy ledge reached by normal input\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(30);keys=0;TICKS(3);assert(t->z==1650&&t->escortdialog&&t->escortseen&&!t->escortactive&&t->dayhp==5);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(65);keys=0;TICKS(2);assert(t->escortdialog&&!t->x&&t->z==1650);printf("PASS C observed escort caption, input frozen during reading\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(1);keys=0;TICKS(4);assert(!t->escortdialog&&t->escortactive&&t->escortmoves);printf("PASS C local request acceptance releases normal movement\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(36);keys=0;TICKS(3);assert(t->z==2010&&t->escortmoves>15&&t->escortnpcz>1650&&t->dayhp==5);printf("PASS C pale winged form flutters near Alice during movement\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(65);keys=0;TICKS(3);assert(t->z==2300&&t->escortactive&&t->dayhp==5&&!t->overflow);printf("PASS C ledge brink prevents grounded movement into gap\n");
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(6);keys=0;TICKS(55);assert(t->z==2300&&t->escortvoids==1&&t->dayhp==5);printf("PASS C provisional recovery from gap keeps health and escort state\n");
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(22);keys=0;TICKS(18);assert(t->z==2520&&t->y==-185&&t->escortlate&&t->escortactive);printf("PASS C local gap jump reaches blue-wall clearing\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(14);keys=0;TICKS(3);assert(t->z==2660&&(t->escortgold&1)&&t->escortgoldflash&&t->dayhp==5);printf("PASS C gold contact near blue wall, no invented reward\n");
 unsigned ew=100;while(!t->escortfoecontacts&&ew--)TICKS(1);assert(t->escortfoecontacts==1&&t->dayhp==5&&t->escortfoestage==2);printf("PASS C first bright winged encounter and red reaction, HUD stays 5/5\n");
 TICKS(48);assert(t->escortfoestage==3&&t->dayhp==5&&t->escortfoecontacts==1);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(49);keys=0;TICKS(2);assert(t->z==3150&&t->escortfoestage==4&&t->dayhp==5);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(15);keys=0;TICKS(2);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_Y;TICKS(1);keys=0;TICKS(4);assert(t->escortfoehits>=1);printf("PASS C provisional close Bat reaction on bright faceted form\n");
 ew=110;while(t->escortfoecontacts<2&&ew--)TICKS(1);assert(t->escortfoecontacts==2&&t->dayhp==4&&t->daydamage==1);TICKS(4);assert(t->dayhp==4);printf("PASS C second encounter produces observed 5/5 to 4/5 change\n");
 TICKS(55);assert(t->dayhp==4&&t->escortfoecontacts==2);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(10);keys=0;TICKS(2);assert(t->x==250);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(9);keys=0;TICKS(2);assert(t->z==3240&&(t->escortgold&2));printf("PASS C second local gold contact, 4/5 retained\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_LEFT;TICKS(37);keys=0;TICKS(2);assert(t->x==-120);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(68);keys=0;TICKS(2);assert(t->z==3920&&t->escortflowers&&(t->escortgold&4)&&t->dayhp==4);EB_SHOT("first");EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);EB_SHOT("first-close");EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);
printf("PASS C pink faceted blooms reached beyond dark foliage\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(60);keys=0;TICKS(2);assert(t->z==4300&&t->y==-185);
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(20);keys=0;TICKS(18);assert(t->z>4400&&t->y==-215&&t->escortstone&&t->dayhp==4);printf("PASS C raised stone threshold reached, no inferred nest delivery\n");


  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(90);keys=0;TICKS(3);assert(t->z==5040&&t->escortinner&&t->dayhp==4&&t->y==-215);
  keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(20);keys=0;TICKS(18);assert(t->z>=5200&&t->y==-260&&t->escortnewlands==1);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(20);keys=0;TICKS(2);assert(t->z==5270);
  keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(20);keys=0;TICKS(18);assert(t->z>=5440&&t->y==-290&&t->escortgreen&&t->escortnewlands==2&&t->dayhp==4);EB_SHOT("entry");
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);EB_SHOT("entry-close");EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(30);keys=0;TICKS(2);assert(t->x==180);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(6);keys=0;TICKS(2);assert(t->z>=5500&&(t->escortgold&8));EB_SHOT("gold");
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(45);keys=0;TICKS(2);assert(t->escortstem&&t->z>=5950&&t->dayhp==4);EB_SHOT("stem");
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(40);keys=0;TICKS(2);assert(t->z==6040&&t->y==-290);EB_SHOT("lower-edge");
  keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(10);keys=0;TICKS(35);assert(t->z==6140&&t->y==-220&&t->escortlower&&t->dayhp==4);EB_SHOT("lower");
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(20);keys=0;TICKS(2);assert(t->z==6210);
  keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(20);keys=0;TICKS(18);assert(t->z>=6350&&t->y==-290&&t->escortupper&&t->dayhp==4);EB_SHOT("upper");
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(85);keys=0;TICKS(3);assert(t->z==7220&&t->escortleafseen&&t->dayhp==4&&t->escortactive);EB_SHOT("leaf");
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);EB_SHOT("leaf-close");EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);
  for(int i=0;i<8;i++){keys=1u<<RETRO_DEVICE_ID_JOYPAD_R;TICKS(16);keys=0;TICKS(2);char tag[24];snprintf(tag,sizeof tag,"orbit-%d",i);EB_SHOT(tag);}
  assert(t->yaw==0&&t->z==7220);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(60);keys=0;TICKS(2);assert(t->z==7790&&t->y==-290);
  keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(12);keys=0;TICKS(35);assert(t->z==7910&&t->y==-230&&t->escortlastlower&&t->dayhp==4);EB_SHOT("final-lower");
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(20);keys=0;TICKS(2);assert(t->z==7990);
  keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(20);keys=0;TICKS(18);assert(t->z>=8140&&t->y==-290&&t->escortlastupper&&t->dayhp==4);EB_SHOT("final-flowers");
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(70);keys=0;TICKS(2);assert(t->z>=8840&&t->escortlaststem&&t->dayhp==4);EB_SHOT("final-stem");
  keys=0;unsigned ef=t->frames,maxpoly=0;for(int v=0;v<600;v++){retro_run();if(t->polys>maxpoly)maxpoly=t->polys;}
  printf("PASS ESCORTBLOOM 600 VBlanks updates %u max polygons %u overflow %u\n",t->frames-ef,maxpoly,t->overflow);
  assert(!t->overflow);
  retro_unload_game();retro_deinit();dlclose(h);return 0;
  #undef EB_SHOT
  #undef EA_TAP
 }

 if(argc>4&&!strcmp(argv[4],"escortbluestem")){
  #define EA_TAP(mask) do{keys=(mask);TICKS(2);keys=0;TICKS(2);}while(0)
  #define ES_SHOT(tag) do{char file[96];snprintf(file,sizeof file,"build/escortbluestem-%s.ppm",tag);shot(file);printf("ESCORTBLUESTEM %s frame %u root %d %d %d yaw %d heading %d zoom %u lands %u walls %u hp %u contacts %u active %u overflow %u polys %u\n",tag,t->frames,t->x,t->y,t->z,t->yaw,t->heading,t->zoom,t->escortlands,t->escortwalls,t->dayhp,t->escortfoecontacts,t->escortactive,t->overflow,t->polys);}while(0)
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_B);assert(t->menustate==2);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  for(int j=0;j<5;j++)EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_LEFT);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_LEFT);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  assert(t->menusub==6&&t->menulevel==3&&t->menuarea==5&&t->menurow==3);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  unsigned eb=20;while(t->menuarea!=13&&eb--){EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT);}
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_DOWN);assert(t->menuarea==13&&t->menusub==6&&t->menulevel==3);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(2);keys=0;TICKS(3);assert(t->scene==8&&!t->menustate&&t->dayhp==5&&t->z==0);printf("PASS C selector 6/1/13 opens distinct dark foliage area\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(45);keys=0;TICKS(2);assert(t->z==450&&t->escortroot&&t->dayhp==5);printf("PASS C traversable curved turquoise root\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(50);keys=0;TICKS(3);assert(t->z==810&&t->escortpillar&&t->escortwalls&&t->y==0);printf("PASS C carved pillar approached, raised step collision\n");
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(20);keys=0;TICKS(18);assert(t->z>=960&&t->z<=990&&t->y==-50&&t->escorttiers==1);printf("PASS C first local blue stone tier jump\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(30);keys=0;TICKS(2);assert(t->z==1040);
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(20);keys=0;TICKS(18);assert(t->z>=1190&&t->y==-100&&t->escorttiers==3);printf("PASS C second local blue stone tier jump\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(25);keys=0;TICKS(2);assert(t->z==1260);
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(20);keys=0;TICKS(18);assert(t->z>=1410&&t->y==-150&&t->escorttiers==7);printf("PASS C third local blue stone tier jump\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(10);keys=0;TICKS(2);assert(t->z==1440);
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(20);keys=0;TICKS(18);assert(t->z>=1600&&t->y==-185&&t->escorttiers==15&&t->escortlands==4);printf("PASS C upper mossy ledge reached by normal input\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(30);keys=0;TICKS(3);assert(t->z==1650&&t->escortdialog&&t->escortseen&&!t->escortactive&&t->dayhp==5);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(65);keys=0;TICKS(2);assert(t->escortdialog&&!t->x&&t->z==1650);printf("PASS C observed escort caption, input frozen during reading\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(1);keys=0;TICKS(4);assert(!t->escortdialog&&t->escortactive&&t->escortmoves);printf("PASS C local request acceptance releases normal movement\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(36);keys=0;TICKS(3);assert(t->z==2010&&t->escortmoves>15&&t->escortnpcz>1650&&t->dayhp==5);printf("PASS C pale winged form flutters near Alice during movement\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(65);keys=0;TICKS(3);assert(t->z==2300&&t->escortactive&&t->dayhp==5&&!t->overflow);printf("PASS C ledge brink prevents grounded movement into gap\n");
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(6);keys=0;TICKS(55);assert(t->z==2300&&t->escortvoids==1&&t->dayhp==5);printf("PASS C provisional recovery from gap keeps health and escort state\n");
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(22);keys=0;TICKS(18);assert(t->z==2520&&t->y==-185&&t->escortlate&&t->escortactive);printf("PASS C local gap jump reaches blue-wall clearing\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(14);keys=0;TICKS(3);assert(t->z==2660&&(t->escortgold&1)&&t->escortgoldflash&&t->dayhp==5);printf("PASS C gold contact near blue wall, no invented reward\n");
 unsigned ew=100;while(!t->escortfoecontacts&&ew--)TICKS(1);assert(t->escortfoecontacts==1&&t->dayhp==5&&t->escortfoestage==2);printf("PASS C first bright winged encounter and red reaction, HUD stays 5/5\n");
 TICKS(48);assert(t->escortfoestage==3&&t->dayhp==5&&t->escortfoecontacts==1);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(49);keys=0;TICKS(2);assert(t->z==3150&&t->escortfoestage==4&&t->dayhp==5);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(15);keys=0;TICKS(2);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_Y;TICKS(1);keys=0;TICKS(4);assert(t->escortfoehits>=1);printf("PASS C provisional close Bat reaction on bright faceted form\n");
 ew=110;while(t->escortfoecontacts<2&&ew--)TICKS(1);assert(t->escortfoecontacts==2&&t->dayhp==4&&t->daydamage==1);TICKS(4);assert(t->dayhp==4);printf("PASS C second encounter produces observed 5/5 to 4/5 change\n");
 TICKS(55);assert(t->dayhp==4&&t->escortfoecontacts==2);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(10);keys=0;TICKS(2);assert(t->x==250);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(9);keys=0;TICKS(2);assert(t->z==3240&&(t->escortgold&2));printf("PASS C second local gold contact, 4/5 retained\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_LEFT;TICKS(37);keys=0;TICKS(2);assert(t->x==-120);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(68);keys=0;TICKS(2);assert(t->z==3920&&t->escortflowers&&(t->escortgold&4)&&t->dayhp==4);EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);
printf("PASS C pink faceted blooms reached beyond dark foliage\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(60);keys=0;TICKS(2);assert(t->z==4300&&t->y==-185);
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(20);keys=0;TICKS(18);assert(t->z>4400&&t->y==-215&&t->escortstone&&t->dayhp==4);printf("PASS C raised stone threshold reached, no inferred nest delivery\n");


  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(90);keys=0;TICKS(3);assert(t->z==5040&&t->escortinner&&t->dayhp==4&&t->y==-215);
  keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(20);keys=0;TICKS(18);assert(t->z>=5200&&t->y==-260&&t->escortnewlands==1);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(20);keys=0;TICKS(2);assert(t->z==5270);
  keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(20);keys=0;TICKS(18);assert(t->z>=5440&&t->y==-290&&t->escortgreen&&t->escortnewlands==2&&t->dayhp==4);ES_SHOT("entry");
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);ES_SHOT("entry-close");EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(30);keys=0;TICKS(2);assert(t->x==180);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(6);keys=0;TICKS(2);assert(t->z>=5500&&(t->escortgold&8));ES_SHOT("gold");
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(19);keys=0;TICKS(2);assert(t->z==5700&&t->dayhp==4);ES_SHOT("approach");
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);ES_SHOT("approach-close");EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(15);keys=0;TICKS(2);assert(t->z==5850&&t->dayhp==4);ES_SHOT("near");
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);ES_SHOT("near-close");EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(17);keys=0;TICKS(2);assert(t->x==350);ES_SHOT("side");
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);ES_SHOT("side-close");EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);
  for(int i=0;i<8;i++){keys=1u<<RETRO_DEVICE_ID_JOYPAD_R;TICKS(16);keys=0;TICKS(2);char tag[24];snprintf(tag,sizeof tag,"orbit-%d",i);ES_SHOT(tag);}
  assert(t->yaw==0&&t->z==5850&&t->dayhp==4&&t->escortactive);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_LEFT;TICKS(17);keys=0;TICKS(2);assert(t->x==180);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(10);keys=0;TICKS(2);assert(t->escortstem&&t->z==5950&&t->dayhp==4);ES_SHOT("passed");
  unsigned ef=t->frames,maxpoly=0;for(int v=0;v<600;v++){retro_run();if(t->polys>maxpoly)maxpoly=t->polys;}
  printf("PASS ESCORTBLUESTEM 600 VBlanks updates %u max polygons %u overflow %u\n",t->frames-ef,maxpoly,t->overflow);
  assert(!t->overflow);
  retro_unload_game();retro_deinit();dlclose(h);return 0;
  #undef ES_SHOT
  #undef EA_TAP
 }

 if(argc>4&&!strcmp(argv[4],"escortvioletcap")){
  #define EA_TAP(mask) do{keys=(mask);TICKS(2);keys=0;TICKS(2);}while(0)
  #define EC_SHOT(tag) do{char file[96];snprintf(file,sizeof file,"build/escortvioletcap-%s.ppm",tag);shot(file);printf("ESCORTVIOLETCAP %s frame %u root %d %d %d yaw %d heading %d zoom %u lands %u walls %u hp %u contacts %u active %u overflow %u polys %u\n",tag,t->frames,t->x,t->y,t->z,t->yaw,t->heading,t->zoom,t->escortlands,t->escortwalls,t->dayhp,t->escortfoecontacts,t->escortactive,t->overflow,t->polys);}while(0)
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_B);assert(t->menustate==2);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  for(int j=0;j<5;j++)EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_LEFT);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_LEFT);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  assert(t->menusub==6&&t->menulevel==3&&t->menuarea==5&&t->menurow==3);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  unsigned eb=20;while(t->menuarea!=13&&eb--){EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT);}
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_DOWN);assert(t->menuarea==13&&t->menusub==6&&t->menulevel==3);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(2);keys=0;TICKS(3);assert(t->scene==8&&!t->menustate&&t->dayhp==5&&t->z==0);printf("PASS C selector 6/1/13 opens distinct dark foliage area\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(45);keys=0;TICKS(2);assert(t->z==450&&t->escortroot&&t->dayhp==5);printf("PASS C traversable curved turquoise root\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(50);keys=0;TICKS(3);assert(t->z==810&&t->escortpillar&&t->escortwalls&&t->y==0);printf("PASS C carved pillar approached, raised step collision\n");
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(20);keys=0;TICKS(18);assert(t->z>=960&&t->z<=990&&t->y==-50&&t->escorttiers==1);printf("PASS C first local blue stone tier jump\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(30);keys=0;TICKS(2);assert(t->z==1040);
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(20);keys=0;TICKS(18);assert(t->z>=1190&&t->y==-100&&t->escorttiers==3);printf("PASS C second local blue stone tier jump\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(25);keys=0;TICKS(2);assert(t->z==1260);
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(20);keys=0;TICKS(18);assert(t->z>=1410&&t->y==-150&&t->escorttiers==7);printf("PASS C third local blue stone tier jump\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(10);keys=0;TICKS(2);assert(t->z==1440);
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(20);keys=0;TICKS(18);assert(t->z>=1600&&t->y==-185&&t->escorttiers==15&&t->escortlands==4);printf("PASS C upper mossy ledge reached by normal input\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(30);keys=0;TICKS(3);assert(t->z==1650&&t->escortdialog&&t->escortseen&&!t->escortactive&&t->dayhp==5);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(65);keys=0;TICKS(2);assert(t->escortdialog&&!t->x&&t->z==1650);printf("PASS C observed escort caption, input frozen during reading\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(1);keys=0;TICKS(4);assert(!t->escortdialog&&t->escortactive&&t->escortmoves);printf("PASS C local request acceptance releases normal movement\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(36);keys=0;TICKS(3);assert(t->z==2010&&t->escortmoves>15&&t->escortnpcz>1650&&t->dayhp==5);printf("PASS C pale winged form flutters near Alice during movement\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(65);keys=0;TICKS(3);assert(t->z==2300&&t->escortactive&&t->dayhp==5&&!t->overflow);printf("PASS C ledge brink prevents grounded movement into gap\n");
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(6);keys=0;TICKS(55);assert(t->z==2300&&t->escortvoids==1&&t->dayhp==5);printf("PASS C provisional recovery from gap keeps health and escort state\n");
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(22);keys=0;TICKS(18);assert(t->z==2520&&t->y==-185&&t->escortlate&&t->escortactive);printf("PASS C local gap jump reaches blue-wall clearing\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(14);keys=0;TICKS(3);assert(t->z==2660&&(t->escortgold&1)&&t->escortgoldflash&&t->dayhp==5);printf("PASS C gold contact near blue wall, no invented reward\n");
 unsigned ew=100;while(!t->escortfoecontacts&&ew--)TICKS(1);assert(t->escortfoecontacts==1&&t->dayhp==5&&t->escortfoestage==2);printf("PASS C first bright winged encounter and red reaction, HUD stays 5/5\n");
 TICKS(48);assert(t->escortfoestage==3&&t->dayhp==5&&t->escortfoecontacts==1);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(49);keys=0;TICKS(2);assert(t->z==3150&&t->escortfoestage==4&&t->dayhp==5);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(15);keys=0;TICKS(2);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_Y;TICKS(1);keys=0;TICKS(4);assert(t->escortfoehits>=1);printf("PASS C provisional close Bat reaction on bright faceted form\n");
 ew=110;while(t->escortfoecontacts<2&&ew--)TICKS(1);assert(t->escortfoecontacts==2&&t->dayhp==4&&t->daydamage==1);TICKS(4);assert(t->dayhp==4);printf("PASS C second encounter produces observed 5/5 to 4/5 change\n");
 TICKS(55);assert(t->dayhp==4&&t->escortfoecontacts==2);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(10);keys=0;TICKS(2);assert(t->x==250);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(9);keys=0;TICKS(2);assert(t->z==3240&&(t->escortgold&2));printf("PASS C second local gold contact, 4/5 retained\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_LEFT;TICKS(37);keys=0;TICKS(2);assert(t->x==-120);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(68);keys=0;TICKS(2);assert(t->z==3920&&t->escortflowers&&(t->escortgold&4)&&t->dayhp==4);EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);
printf("PASS C pink faceted blooms reached beyond dark foliage\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(60);keys=0;TICKS(2);assert(t->z==4300&&t->y==-185);
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(20);keys=0;TICKS(18);assert(t->z>4400&&t->y==-215&&t->escortstone&&t->dayhp==4);printf("PASS C raised stone threshold reached, no inferred nest delivery\n");


  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(90);keys=0;TICKS(3);assert(t->z==5040&&t->escortinner&&t->dayhp==4&&t->y==-215);
  keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(20);keys=0;TICKS(18);assert(t->z>=5200&&t->y==-260&&t->escortnewlands==1);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(20);keys=0;TICKS(2);assert(t->z==5270);
  keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(20);keys=0;TICKS(18);assert(t->z>=5440&&t->y==-290&&t->escortgreen&&t->escortnewlands==2&&t->dayhp==4);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(30);keys=0;TICKS(2);assert(t->x==180);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(6);keys=0;TICKS(2);assert(t->z>=5500&&(t->escortgold&8));
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(45);keys=0;TICKS(2);assert(t->escortstem&&t->z>=5950&&t->dayhp==4);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(40);keys=0;TICKS(2);assert(t->z==6040&&t->y==-290);
  keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(10);keys=0;TICKS(35);assert(t->z==6140&&t->y==-220&&t->escortlower&&t->dayhp==4);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(20);keys=0;TICKS(2);assert(t->z==6210);
  keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(20);keys=0;TICKS(18);assert(t->z>=6350&&t->y==-290&&t->escortupper&&t->dayhp==4);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(85);keys=0;TICKS(3);assert(t->z==7220&&t->escortleafseen&&t->dayhp==4&&t->escortactive);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);
  for(int i=0;i<8;i++){keys=1u<<RETRO_DEVICE_ID_JOYPAD_R;TICKS(16);keys=0;TICKS(2);char tag[24];snprintf(tag,sizeof tag,"orbit-%d",i);}
  assert(t->yaw==0&&t->z==7220);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(60);keys=0;TICKS(2);assert(t->z==7790&&t->y==-290);
  keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(12);keys=0;TICKS(35);assert(t->z==7910&&t->y==-230&&t->escortlastlower&&t->dayhp==4);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(20);keys=0;TICKS(2);assert(t->z==7990);
  keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(20);keys=0;TICKS(18);assert(t->z>=8140&&t->y==-290&&t->escortlastupper&&t->dayhp==4);EC_SHOT("final-flowers");
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(17);keys=0;TICKS(2);assert(t->x==350);EC_SHOT("side-far");
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(30);keys=0;TICKS(2);assert(t->z==8450);EC_SHOT("approach");
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);EC_SHOT("approach-close");EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(20);keys=0;TICKS(2);assert(t->z==8650&&t->dayhp==4);EC_SHOT("near");
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);EC_SHOT("near-close");EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(20);keys=0;TICKS(2);assert(t->z==8850&&t->dayhp==4);EC_SHOT("passed");
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);EC_SHOT("passed-close");EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);
  for(int i=0;i<8;i++){keys=1u<<RETRO_DEVICE_ID_JOYPAD_R;TICKS(16);keys=0;TICKS(2);char tag[24];snprintf(tag,sizeof tag,"orbit-%d",i);EC_SHOT(tag);}
  assert(t->yaw==0&&t->z==8850&&t->dayhp==4&&t->escortactive);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_LEFT;TICKS(17);keys=0;TICKS(2);assert(t->x==180&&t->escortlaststem);EC_SHOT("root-passed");
  unsigned ef=t->frames,maxpoly=0;for(int v=0;v<600;v++){retro_run();if(t->polys>maxpoly)maxpoly=t->polys;}
  printf("PASS ESCORTVIOLETCAP 600 VBlanks updates %u max polygons %u overflow %u\n",t->frames-ef,maxpoly,t->overflow);
  assert(!t->overflow);
  retro_unload_game();retro_deinit();dlclose(h);return 0;
  #undef EC_SHOT
  #undef EA_TAP
 }

 if(argc>4&&!strcmp(argv[4],"sandplant")){
  #define EA_TAP(mask) do{keys=(mask);TICKS(2);keys=0;TICKS(2);}while(0)
  #define SP_SHOT(tag) do{char file[96];snprintf(file,sizeof file,"build/sandplant-%s.ppm",tag);shot(file);printf("SANDPLANT %s frame %u root %d %d %d yaw %d heading %d zoom %u lands %u walls %u hp %u mask %u plant %u overflow %u polys %u\n",tag,t->frames,t->x,t->y,t->z,t->yaw,t->heading,t->zoom,t->sandlands,t->sandwalls,t->dayhp,t->sandmask,t->sandplant,t->overflow,t->polys);}while(0)
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_B);assert(t->menustate==2);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  for(int j=0;j<5;j++)EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_LEFT);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_LEFT);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  assert(t->menusub==6&&t->menulevel==3&&t->menuarea==5&&t->menurow==3);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  unsigned eb=20;while(t->menuarea!=7&&eb--){EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT);}
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_DOWN);assert(t->menuarea==7&&t->menusub==6&&t->menulevel==3);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(2);keys=0;TICKS(3);assert(t->scene==6&&!t->menustate&&t->dayhp==5&&t->y==133);SP_SHOT("entry");printf("PASS C selector 6/1/7 distinct dark sandy area\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(65);keys=0;TICKS(2);assert(t->z==650&&t->y==0&&(t->sandmask&1)&&t->sandflash&&t->dayhp==5);SP_SHOT("clearing");printf("PASS C slope to ochre clearing, golden contact without health change\n");
 TICKS(30);assert(!t->sandflash&&t->sandmask==1);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(50);keys=0;TICKS(2);assert(t->z==1090&&t->sandwalls&&t->y==0);printf("PASS C raised mossy rock blocks grounded movement\n");
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(11);keys=0;TICKS(18);assert(t->z==1160&&t->y==-65&&t->sandrocks==1&&(t->sandmask&4));printf("PASS C jump lands on rock and contacts second route gold object\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(14);keys=0;TICKS(2);assert(t->z==1300&&t->y==-65);
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(24);keys=0;TICKS(9);assert(t->z==1540&&t->y==-6&&t->sandlands>=2);printf("PASS C jump off raised rock onto ramp base\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(32);keys=0;TICKS(2);assert(t->z==1860&&t->sandramp&&(t->sandmask&8)&&t->dayhp==5);SP_SHOT("ramp");printf("PASS C traversable violet ramp, local gold spark\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(30);keys=0;TICKS(2);assert(t->z==2160&&t->sandplant&&(t->sandmask&16)&&t->dayhp==5);SP_SHOT("approach");printf("PASS C orange-green plant approach, no unverified damage or reward\n");
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);SP_SHOT("approach-close");EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_LEFT;TICKS(10);keys=0;TICKS(2);assert(t->x==-100);SP_SHOT("side");
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);SP_SHOT("side-close");EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);
  for(int zoom=0;zoom<2;zoom++){
   unsigned peak=0;for(int k=1;k<=128;k++){keys=1u<<RETRO_DEVICE_ID_JOYPAD_R;TICKS(1);if(t->packetbytes>peak)peak=t->packetbytes;printf("SANDPACKET %d %d frame %u bytes %u drop %u\n",zoom,k,t->frames,t->packetbytes,t->packetdrops);if(k%16==0){char tag[24];snprintf(tag,sizeof tag,"orbit-%d-%d",zoom,k/16);SP_SHOT(tag);}}
   keys=0;TICKS(2);assert(t->yaw==0&&t->dayhp==5&&t->z==2160);printf("SANDPACKETSUMMARY %d peak %u overflow %u\n",zoom,peak,t->overflow);
   EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);
  }
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(10);keys=0;TICKS(2);assert(t->x==0);
  unsigned ef=t->frames,maxpoly=0;for(int v=0;v<600;v++){retro_run();if(t->polys>maxpoly)maxpoly=t->polys;}
  printf("PASS SANDPLANT 600 VBlanks updates %u max polygons %u overflow %u\n",t->frames-ef,maxpoly,t->overflow);
  assert(!t->overflow);
  retro_unload_game();retro_deinit();dlclose(h);return 0;
  #undef SP_SHOT
  #undef EA_TAP
 }

 if(argc>4&&!strcmp(argv[4],"sandload")){
  #define EA_TAP(mask) do{keys=(mask);TICKS(2);keys=0;TICKS(2);}while(0)
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_B);assert(t->menustate==2);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  for(int j=0;j<5;j++)EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_LEFT);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_LEFT);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  assert(t->menusub==6&&t->menulevel==3&&t->menuarea==5&&t->menurow==3);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  unsigned eb=20;while(t->menuarea!=7&&eb--){EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT);}
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_DOWN);assert(t->menuarea==7&&t->menusub==6&&t->menulevel==3);
  #define SL_LOAD(tag) do{unsigned b=0,v=0;keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;while((t->menustate||t->scene!=6)&&b<600){retro_run();b++;}assert(!t->menustate&&t->scene==6&&t->dayhp==5&&t->y==133);keys=0;unsigned goal=t->frames+1;while(t->frames<goal&&v<60){retro_run();v++;}assert(t->frames==goal&&!t->overflow);printf("SANDLOAD %s state %u VBlanks next %u frame %u root %d %d %d\n",tag,b,v,t->frames,t->x,t->y,t->z);shot("build/sandload-"tag".ppm");}while(0)
  SL_LOAD("cold");
  for(int n=0;n<2;n++){
   EA_TAP((1u<<RETRO_DEVICE_ID_JOYPAD_SELECT)|(1u<<RETRO_DEVICE_ID_JOYPAD_START));assert(t->menustate==1);
   EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_B);assert(t->menustate==2&&t->menuarea==7);
   if(n==0){SL_LOAD("reload-1");}else{SL_LOAD("reload-2");}
  }
  printf("PASS SANDLOAD three actual area transitions\n");
  retro_unload_game();retro_deinit();dlclose(h);return 0;
  #undef SL_LOAD
  #undef EA_TAP
 }

 if(argc>4&&!strcmp(argv[4],"sandrock")){
  #define EA_TAP(mask) do{keys=(mask);TICKS(2);keys=0;TICKS(2);}while(0)
  #define SP_SHOT(tag) do{char file[96];snprintf(file,sizeof file,"build/sandrock-%s.ppm",tag);shot(file);printf("SANDROCK %s frame %u root %d %d %d yaw %d heading %d zoom %u lands %u walls %u hp %u mask %u plant %u overflow %u polys %u\n",tag,t->frames,t->x,t->y,t->z,t->yaw,t->heading,t->zoom,t->sandlands,t->sandwalls,t->dayhp,t->sandmask,t->sandplant,t->overflow,t->polys);}while(0)
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_B);assert(t->menustate==2);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  for(int j=0;j<5;j++)EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_LEFT);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_LEFT);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  assert(t->menusub==6&&t->menulevel==3&&t->menuarea==5&&t->menurow==3);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  unsigned eb=20;while(t->menuarea!=7&&eb--){EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT);}
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_DOWN);assert(t->menuarea==7&&t->menusub==6&&t->menulevel==3);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(2);keys=0;TICKS(3);assert(t->scene==6&&!t->menustate&&t->dayhp==5&&t->y==133);SP_SHOT("entry");printf("PASS C selector 6/1/7 distinct dark sandy area\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(65);keys=0;TICKS(2);assert(t->z==650&&t->y==0&&(t->sandmask&1)&&t->sandflash&&t->dayhp==5);SP_SHOT("clearing");printf("PASS C slope to ochre clearing, golden contact without health change\n");
 TICKS(30);assert(!t->sandflash&&t->sandmask==1);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(50);keys=0;TICKS(2);assert(t->z==1090&&t->sandwalls&&t->y==0);SP_SHOT("edge");printf("PASS C raised mossy rock blocks grounded movement\n");
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(11);keys=0;TICKS(18);assert(t->z==1160&&t->y==-65&&t->sandrocks==1&&(t->sandmask&4));SP_SHOT("top");printf("PASS C jump lands on rock and contacts second route gold object\n");
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);SP_SHOT("top-close");EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);
  for(int zoom=0;zoom<2;zoom++){
   unsigned peak=0;for(int k=1;k<=128;k++){keys=1u<<RETRO_DEVICE_ID_JOYPAD_R;TICKS(1);if(t->packetbytes>peak)peak=t->packetbytes;printf("SANDROCKPACKET %d %d frame %u bytes %u drop %u\n",zoom,k,t->frames,t->packetbytes,t->packetdrops);if(k%16==0){char tag[24];snprintf(tag,sizeof tag,"orbit-%d-%d",zoom,k/16);SP_SHOT(tag);}}
   keys=0;TICKS(2);assert(t->yaw==0&&t->dayhp==5&&t->z==1160);printf("SANDROCKPACKETSUMMARY %d peak %u overflow %u\n",zoom,peak,t->overflow);
   EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);
  }
  unsigned ef=t->frames,maxpoly=0;for(int v=0;v<600;v++){retro_run();if(t->polys>maxpoly)maxpoly=t->polys;}
  printf("PASS SANDROCK 600 VBlanks updates %u max polygons %u overflow %u\n",t->frames-ef,maxpoly,t->overflow);
  assert(!t->overflow);
  retro_unload_game();retro_deinit();dlclose(h);return 0;
  #undef SP_SHOT
  #undef EA_TAP
 }

 if(argc>4&&!strcmp(argv[4],"sandrocklate")){
  #define EA_TAP(mask) do{keys=(mask);TICKS(2);keys=0;TICKS(2);}while(0)
  #define SP_SHOT(tag) do{char file[96];snprintf(file,sizeof file,"build/sandrocklate-%s.ppm",tag);shot(file);printf("SANDROCKLATE %s frame %u root %d %d %d yaw %d heading %d zoom %u lands %u walls %u hp %u mask %u plant %u overflow %u polys %u\n",tag,t->frames,t->x,t->y,t->z,t->yaw,t->heading,t->zoom,t->sandlands,t->sandwalls,t->dayhp,t->sandmask,t->sandplant,t->overflow,t->polys);}while(0)
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_B);assert(t->menustate==2);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  for(int j=0;j<5;j++)EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_LEFT);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_LEFT);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  assert(t->menusub==6&&t->menulevel==3&&t->menuarea==5&&t->menurow==3);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  unsigned eb=20;while(t->menuarea!=7&&eb--){EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT);}
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_DOWN);assert(t->menuarea==7&&t->menusub==6&&t->menulevel==3);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(2);keys=0;TICKS(3);assert(t->scene==6&&!t->menustate&&t->dayhp==5&&t->y==133);printf("PASS C selector 6/1/7 distinct dark sandy area\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(65);keys=0;TICKS(2);assert(t->z==650&&t->y==0&&(t->sandmask&1)&&t->sandflash&&t->dayhp==5);printf("PASS C slope to ochre clearing, golden contact without health change\n");
 TICKS(30);assert(!t->sandflash&&t->sandmask==1);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(50);keys=0;TICKS(2);assert(t->z==1090&&t->sandwalls&&t->y==0);printf("PASS C raised mossy rock blocks grounded movement\n");
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(11);keys=0;TICKS(18);assert(t->z==1160&&t->y==-65&&t->sandrocks==1&&(t->sandmask&4));printf("PASS C jump lands on rock and contacts second route gold object\n");
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(14);keys=0;TICKS(2);assert(t->z==1300&&t->y==-65);
  keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(24);keys=0;TICKS(9);assert(t->z==1540&&t->y==-6);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(62);keys=0;TICKS(2);assert(t->z==2160&&t->sandplant&&t->dayhp==5);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(130);keys=0;TICKS(3);assert(t->z==3460&&t->sandlate);SP_SHOT("clearing");
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(60);keys=0;TICKS(2);assert(t->z==3890&&t->y==0);SP_SHOT("edge");
  keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(14);keys=0;TICKS(18);assert(t->z>=3980&&t->z<=4000&&t->y==-82&&t->sandlatelands==1);SP_SHOT("top");
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);SP_SHOT("top-close");EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);
  for(int i=0;i<8;i++){keys=1u<<RETRO_DEVICE_ID_JOYPAD_R;TICKS(16);keys=0;TICKS(2);char tag[24];snprintf(tag,sizeof tag,"orbit-%d",i);SP_SHOT(tag);}
  assert(t->yaw==0&&t->dayhp==5&&!t->overflow);
  unsigned ef=t->frames,maxpoly=0;for(int v=0;v<600;v++){retro_run();if(t->polys>maxpoly)maxpoly=t->polys;}
  printf("PASS SANDROCKLATE 600 VBlanks updates %u max polygons %u overflow %u\n",t->frames-ef,maxpoly,t->overflow);
  assert(!t->overflow);retro_unload_game();retro_deinit();dlclose(h);return 0;
  #undef SP_SHOT
  #undef EA_TAP
 }

 if(argc>4&&!strcmp(argv[4],"sandlight")){
  #define EA_TAP(mask) do{keys=(mask);TICKS(2);keys=0;TICKS(2);}while(0)
  #define SP_SHOT(tag) do{char file[96];snprintf(file,sizeof file,"build/sandlight-%s.ppm",tag);shot(file);printf("SANDLIGHT %s frame %u root %d %d %d yaw %d heading %d zoom %u lands %u walls %u hp %u mask %u plant %u overflow %u polys %u\n",tag,t->frames,t->x,t->y,t->z,t->yaw,t->heading,t->zoom,t->sandlands,t->sandwalls,t->dayhp,t->sandmask,t->sandplant,t->overflow,t->polys);}while(0)
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_B);assert(t->menustate==2);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  for(int j=0;j<5;j++)EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_LEFT);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_LEFT);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  assert(t->menusub==6&&t->menulevel==3&&t->menuarea==5&&t->menurow==3);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  unsigned eb=20;while(t->menuarea!=7&&eb--){EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT);}
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_DOWN);assert(t->menuarea==7&&t->menusub==6&&t->menulevel==3);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(2);keys=0;TICKS(3);assert(t->scene==6&&!t->menustate&&t->dayhp==5&&t->y==133);printf("PASS C selector 6/1/7 distinct dark sandy area\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(65);keys=0;TICKS(2);assert(t->z==650&&t->y==0&&(t->sandmask&1)&&t->sandflash&&t->dayhp==5);printf("PASS C slope to ochre clearing, golden contact without health change\n");
 TICKS(30);assert(!t->sandflash&&t->sandmask==1);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(50);keys=0;TICKS(2);assert(t->z==1090&&t->sandwalls&&t->y==0);printf("PASS C raised mossy rock blocks grounded movement\n");
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(11);keys=0;TICKS(18);assert(t->z==1160&&t->y==-65&&t->sandrocks==1&&(t->sandmask&4));printf("PASS C jump lands on rock and contacts second route gold object\n");
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(14);keys=0;TICKS(2);assert(t->z==1300&&t->y==-65);
  keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(24);keys=0;TICKS(9);assert(t->z==1540&&t->y==-6);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(62);keys=0;TICKS(2);assert(t->z==2160&&t->sandplant&&t->dayhp==5);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(130);keys=0;TICKS(3);assert(t->z==3460&&t->sandlate);SP_SHOT("clearing");
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(60);keys=0;TICKS(2);assert(t->z==3890&&t->y==0);SP_SHOT("edge");
  keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(14);keys=0;TICKS(18);assert(t->z>=3980&&t->z<=4000&&t->y==-82&&t->sandlatelands==1);SP_SHOT("top");
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(20);keys=0;TICKS(2);assert(t->z==4100);
  keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(20);keys=0;TICKS(18);assert(t->z==4300&&t->y==0);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(34);keys=0;TICKS(2);assert(t->x==340&&t->sandlamp&&t->dayhp==5);SP_SHOT("lamp");
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);SP_SHOT("lamp-close");EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);
  for(int zoom=0;zoom<2;zoom++){
   unsigned peak=0;for(int k=1;k<=128;k++){keys=1u<<RETRO_DEVICE_ID_JOYPAD_R;TICKS(1);if(t->packetbytes>peak)peak=t->packetbytes;printf("SANDLIGHTPACKET %d %d frame %u bytes %u drop %u\n",zoom,k,t->frames,t->packetbytes,t->packetdrops);if(k%16==0){char tag[24];snprintf(tag,sizeof tag,"orbit-%d-%d",zoom,k/16);SP_SHOT(tag);}}
   keys=0;TICKS(2);assert(t->yaw==0&&t->dayhp==5&&t->z==4300&&t->x==340);printf("SANDLIGHTPACKETSUMMARY %d peak %u overflow %u\n",zoom,peak,t->overflow);
   EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);
  }
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_LEFT;TICKS(120);keys=0;TICKS(3);assert(t->x==-690&&t->sandpale&&t->sandfeet>10);SP_SHOT("wall");
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(69);keys=0;TICKS(2);assert(t->x==0);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(70);keys=0;TICKS(2);assert(t->z==4950&&t->y==0);SP_SHOT("shelf-approach");
  keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(15);keys=0;TICKS(18);assert(t->z>=5050&&t->y==-75&&t->sandshelf&&t->sandlatelands>=2);SP_SHOT("shelf");
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(50);keys=0;TICKS(3);assert(t->z==5200&&t->scene==6&&!t->overflow&&t->dayhp==5);SP_SHOT("limit");
  unsigned ef=t->frames,maxpoly=0;for(int v=0;v<600;v++){retro_run();if(t->polys>maxpoly)maxpoly=t->polys;}
  printf("PASS SANDLIGHT 600 VBlanks updates %u max polygons %u overflow %u\n",t->frames-ef,maxpoly,t->overflow);
  assert(!t->overflow);retro_unload_game();retro_deinit();dlclose(h);return 0;
  #undef SP_SHOT
  #undef EA_TAP
 }

 if(argc>4&&!strcmp(argv[4],"firecorridor")){
  #define EA_TAP(mask) do{keys=(mask);TICKS(2);keys=0;TICKS(2);}while(0)
  #define FL_SHOT(tag) do{char file[96];snprintf(file,sizeof file,"build/firecorridor-%s.ppm",tag);shot(file);printf("FIRECORRIDOR %s frame %u root %d %d %d yaw %d heading %d zoom %u lands %u walls %u hp %u mask %u portal %u overflow %u polys %u\n",tag,t->frames,t->x,t->y,t->z,t->yaw,t->heading,t->zoom,t->firelands,t->firewalls,t->dayhp,t->firemask,t->fireportal,t->overflow,t->polys);}while(0)
  #define FL_BENCH(tag) do{unsigned ef=t->frames,maxpoly=0;for(int v=0;v<600;v++){retro_run();if(t->polys>maxpoly)maxpoly=t->polys;}printf("FIREBENCH %s 600 VBlanks updates %u max polygons %u overflow %u\n",tag,t->frames-ef,maxpoly,t->overflow);assert(!t->overflow);unsigned elapsed=t->frames-ef;assert(elapsed<=180);if(elapsed<180)TICKS(180-elapsed);}while(0)
  #define FL_ORBIT(label) do{for(int zm=0;zm<2;zm++){unsigned peak=0;for(int k=1;k<=128;k++){keys=1u<<RETRO_DEVICE_ID_JOYPAD_R;TICKS(1);if(t->packetbytes>peak)peak=t->packetbytes;printf("FIREPACKET %s %d %d frame %u bytes %u drop %u\n",label,zm,k,t->frames,t->packetbytes,t->packetdrops);if(k%16==0){char tag[48];snprintf(tag,sizeof tag,"%s-orbit-%d-%d",label,zm,k/16);FL_SHOT(tag);}}keys=0;TICKS(2);assert(t->yaw==0&&!t->overflow);printf("FIREPACKETSUMMARY %s %d peak %u overflow %u\n",label,zm,peak,t->overflow);EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);}}while(0)
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_B);assert(t->menustate==2);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  for(int j=0;j<5;j++)EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_LEFT);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_LEFT);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  assert(t->menusub==6&&t->menulevel==3&&t->menuarea==5&&t->menurow==3);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  unsigned eb=20;while(t->menuarea!=9&&eb--){EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT);}
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_DOWN);assert(t->menuarea==9&&t->menusub==6&&t->menulevel==3);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(2);keys=0;TICKS(3);assert(t->scene==7&&!t->menustate&&t->dayhp==5&&t->z==0);FL_SHOT("entry");FL_BENCH("entry");FL_ORBIT("entry");printf("PASS C selector 6/1/9 opens distinct warm inner corridor\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(48);keys=0;TICKS(2);assert(t->z==480&&t->firering&&t->dayhp==5);FL_SHOT("rings");printf("PASS C red concentric pad reached from opening\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_LEFT;TICKS(18);keys=0;TICKS(2);assert(t->x==-180);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(20);keys=0;TICKS(2);assert(t->z==680&&(t->firemask&1)&&t->fireflash&&t->dayhp==5);FL_SHOT("gold");printf("PASS C first local gold object and spark, HP retained\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(18);keys=0;TICKS(2);assert(t->x==0);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(22);keys=0;TICKS(2);assert(t->z==900&&(t->firemask&2));FL_SHOT("yellow");printf("PASS C yellow side opening and second local gold contact\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(37);keys=0;TICKS(2);assert(t->z==1270&&t->fireroom&&t->dayhp==5);FL_SHOT("room");printf("PASS C red chamber approached through dark inner route\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(4);keys=0;TICKS(3);assert(t->z==1310&&t->dayhp==4&&t->firedamage&&t->daydamage==1);FL_SHOT("damage");printf("PASS C observed 5/5 to 4/5 sequence with provisional local trigger\n");
 TICKS(65);assert(t->dayhp==4&&t->daydamage==1&&!t->dayinvuln);FL_SHOT("health4");FL_BENCH("red");FL_ORBIT("red");printf("PASS C no repeated damage after provisional one-time contact\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(16);keys=0;TICKS(2);assert(t->x==160);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(30);keys=0;TICKS(2);assert(t->z==1500&&t->y==0&&t->firewalls);FL_SHOT("shelf-edge");printf("PASS C purple raised shelf blocks grounded walk\n");
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(20);keys=0;TICKS(18);assert(t->z>=1640&&t->y==-85&&t->fireshelf&&t->firelands==1&&(t->firemask&8)&&t->dayhp==4);FL_SHOT("shelf");printf("PASS C jump lands on violet shelf and gold sparkle\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(40);keys=0;TICKS(2);assert(t->z==1790&&t->y==-85);
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(29);keys=0;TICKS(5);assert(t->z==2080&&t->y==0&&t->dayhp==4&&!t->overflow);FL_SHOT("old-limit");printf("PASS C previous boundary reaches later dark interior\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(17);keys=0;TICKS(2);assert(t->z==2250&&t->firelate&&t->dayhp==3&&t->firelatedamage==1&&t->firepuff&&t->daydamage==2);FL_SHOT("late-puff");printf("PASS C pale puff and observed 4/5 to 3/5 sequence\n");
 TICKS(44);assert(t->dayhp==3&&!t->firepuff&&!t->dayinvuln);FL_SHOT("late-health3");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_LEFT;TICKS(16);keys=0;TICKS(2);assert(t->x==0);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(25);keys=0;TICKS(2);assert(t->z==2500&&t->dayhp==0&&t->firelatedamage==3&&t->daydamage==5);FL_SHOT("late-zero");printf("PASS C observed 3/5 to 0/5 remains in playable scene\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(28);keys=0;TICKS(2);assert(t->z==2780&&t->dayhp==0&&t->firezeromoves>=28&&(t->firemask&32));FL_SHOT("late-move-zero");printf("PASS C continued movement and gold contact at zero HUD, no inferred end\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(25);keys=0;TICKS(2);assert(t->x==250&&t->fireleaf&&t->dayhp==0);FL_SHOT("late-leaf");printf("PASS C green leaf form approached without invented reward or attack\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_LEFT;TICKS(45);keys=0;TICKS(2);assert(t->x==-200);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(45);keys=0;TICKS(2);assert((t->z==3080||t->z==3000)&&t->y==0);
 int wedge_extra=(3080-t->z)/10;keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(16+wedge_extra);keys=0;TICKS(18-wedge_extra);assert(t->z>=3190&&t->y==-80&&t->firelateshelf&&t->firezerojumps==1&&t->dayhp==0);FL_SHOT("late-wedge");printf("PASS C jump at 0/5 lands on local triangular purple ledge\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(20);keys=0;TICKS(2);assert(t->z==3310&&t->y==-80);
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(24);keys=0;TICKS(15);assert(t->z==3550&&t->y==0&&t->firelatering&&t->dayhp==0);FL_SHOT("late-rings");FL_BENCH("late");printf("PASS C later red concentric pad and hanging forms reachable at 0/5\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(33);keys=0;TICKS(3);assert(t->z==3880&&t->dayhp==0&&!t->overflow);FL_SHOT("old-late-limit");printf("PASS C narrow continuation from previous local boundary\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(33);keys=0;TICKS(3);assert(t->z==4210&&t->dayhp==1&&t->firerecover&&t->daydamage==5);FL_SHOT("final-health1");printf("PASS C observed zero to one HUD recovery with provisional trigger\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(55);keys=0;TICKS(3);assert(t->z==4660&&t->dayhp==1);FL_SHOT("final-cluster");printf("PASS C overhead violet cluster and local narrow passage boundary\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_DOWN;TICKS(111);keys=0;TICKS(2);assert(t->z==3550&&t->firereturnring&&t->firepuff&&t->dayhp==1);FL_SHOT("final-ring-return");printf("PASS C return to concentric pad and pale puff, HP retained\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(115);keys=0;TICKS(3);assert(t->x==950&&t->firebranch&&!t->fireportal&&t->dayhp==1);FL_SHOT("final-yellow");printf("PASS C lateral route to bright yellow polygon\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(15);keys=0;TICKS(2);assert(t->x==1100&&t->fireportal==1&&t->dayhp==1);FL_SHOT("final-enter");printf("PASS C bright opening reached; no original destination asserted\n");
 TICKS(20);assert(t->fireportal==2&&!t->polys&&t->dayhp==1);FL_SHOT("final-black");printf("PASS C black transition consistent with recording\n");
 TICKS(90);assert(t->fireportal==3&&t->firereturns==1&&!t->x&&!t->z&&t->dayhp==1&&t->scene==7);FL_SHOT("final-return");printf("PASS C local replay of observed interior return retaining 1/5; skipped unverified exterior\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(48);keys=0;TICKS(3);assert(t->z==480&&t->dayhp==0&&t->firereturnhit&&t->daydamage==6&&t->scene==7&&!t->overflow);FL_SHOT("limit");printf("PASS C observed 1/5 to 0/5 reaction after return, no invented ending\n");
 assert(!t->overflow);printf("PASS FIRECORRIDOR actual area route and two orbit groups\n");retro_unload_game();retro_deinit();dlclose(h);return 0;
  #undef FL_ORBIT
  #undef FL_BENCH
  #undef FL_SHOT
  #undef EA_TAP
 }

 if(argc>4&&!strcmp(argv[4],"fireboundary")){
  #define EA_TAP(mask) do{keys=(mask);TICKS(2);keys=0;TICKS(2);}while(0)
  #define FL_SHOT(tag) do{char file[96];snprintf(file,sizeof file,"build/fireboundary-%s.ppm",tag);shot(file);printf("FIREBOUNDARY %s frame %u root %d %d %d yaw %d heading %d zoom %u lands %u walls %u hp %u mask %u portal %u overflow %u polys %u\n",tag,t->frames,t->x,t->y,t->z,t->yaw,t->heading,t->zoom,t->firelands,t->firewalls,t->dayhp,t->firemask,t->fireportal,t->overflow,t->polys);}while(0)
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_B);assert(t->menustate==2);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  for(int j=0;j<5;j++)EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_LEFT);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_LEFT);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  assert(t->menusub==6&&t->menulevel==3&&t->menuarea==5&&t->menurow==3);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  unsigned eb=20;while(t->menuarea!=9&&eb--){EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT);}
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_DOWN);assert(t->menuarea==9&&t->menusub==6&&t->menulevel==3);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(2);keys=0;TICKS(3);assert(t->scene==7&&!t->menustate&&t->dayhp==5&&t->z==0);FL_SHOT("entry");printf("PASS C selector 6/1/9 opens distinct warm inner corridor\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(48);keys=0;TICKS(2);assert(t->z==480&&t->firering&&t->dayhp==5);FL_SHOT("rings");printf("PASS C red concentric pad reached from opening\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(13);keys=0;TICKS(2);assert(t->z==610);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(45);keys=0;TICKS(2);assert(t->x==330&&t->z==610&&t->y==0&&t->dayhp==5);FL_SHOT("early-edge");
 EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);FL_SHOT("early-edge-close");EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_LEFT;TICKS(33);keys=0;TICKS(2);assert(t->x==0);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_DOWN;TICKS(13);keys=0;TICKS(2);assert(t->z==480);

 keys=1u<<RETRO_DEVICE_ID_JOYPAD_LEFT;TICKS(18);keys=0;TICKS(2);assert(t->x==-180);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(20);keys=0;TICKS(2);assert(t->z==680&&(t->firemask&1)&&t->fireflash&&t->dayhp==5);FL_SHOT("gold");printf("PASS C first local gold object and spark, HP retained\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(18);keys=0;TICKS(2);assert(t->x==0);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(22);keys=0;TICKS(2);assert(t->z==900&&(t->firemask&2));FL_SHOT("yellow");printf("PASS C yellow side opening and second local gold contact\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(37);keys=0;TICKS(2);assert(t->z==1270&&t->fireroom&&t->dayhp==5);FL_SHOT("room");printf("PASS C red chamber approached through dark inner route\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(4);keys=0;TICKS(3);assert(t->z==1310&&t->dayhp==4&&t->firedamage&&t->daydamage==1);FL_SHOT("damage");printf("PASS C observed 5/5 to 4/5 sequence with provisional local trigger\n");
 TICKS(65);assert(t->dayhp==4&&t->daydamage==1&&!t->dayinvuln);FL_SHOT("health4");printf("PASS C no repeated damage after provisional one-time contact\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(16);keys=0;TICKS(2);assert(t->x==160);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(30);keys=0;TICKS(2);assert(t->z==1500&&t->y==0&&t->firewalls);FL_SHOT("shelf-edge");printf("PASS C purple raised shelf blocks grounded walk\n");
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(20);keys=0;TICKS(18);assert(t->z>=1640&&t->y==-85&&t->fireshelf&&t->firelands==1&&(t->firemask&8)&&t->dayhp==4);FL_SHOT("shelf");printf("PASS C jump lands on violet shelf and gold sparkle\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(40);keys=0;TICKS(2);assert(t->z==1790&&t->y==-85);
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(29);keys=0;TICKS(5);assert(t->z==2080&&t->y==0&&t->dayhp==4&&!t->overflow);FL_SHOT("old-limit");printf("PASS C previous boundary reaches later dark interior\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(17);keys=0;TICKS(2);assert(t->z==2250&&t->firelate&&t->dayhp==3&&t->firelatedamage==1&&t->firepuff&&t->daydamage==2);FL_SHOT("late-puff");printf("PASS C pale puff and observed 4/5 to 3/5 sequence\n");
 TICKS(44);assert(t->dayhp==3&&!t->firepuff&&!t->dayinvuln);FL_SHOT("late-health3");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_LEFT;TICKS(16);keys=0;TICKS(2);assert(t->x==0);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(25);keys=0;TICKS(2);assert(t->z==2500&&t->dayhp==0&&t->firelatedamage==3&&t->daydamage==5);FL_SHOT("late-zero");printf("PASS C observed 3/5 to 0/5 remains in playable scene\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(28);keys=0;TICKS(2);assert(t->z==2780&&t->dayhp==0&&t->firezeromoves>=28&&(t->firemask&32));FL_SHOT("late-move-zero");printf("PASS C continued movement and gold contact at zero HUD, no inferred end\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(25);keys=0;TICKS(2);assert(t->x==250&&t->fireleaf&&t->dayhp==0);FL_SHOT("late-leaf");printf("PASS C green leaf form approached without invented reward or attack\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_LEFT;TICKS(45);keys=0;TICKS(2);assert(t->x==-200);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(45);keys=0;TICKS(2);assert((t->z==3080||t->z==3000)&&t->y==0);
 int wedge_extra=(3080-t->z)/10;keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(16+wedge_extra);keys=0;TICKS(18-wedge_extra);assert(t->z>=3190&&t->y==-80&&t->firelateshelf&&t->firezerojumps==1&&t->dayhp==0);FL_SHOT("late-wedge");printf("PASS C jump at 0/5 lands on local triangular purple ledge\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(20);keys=0;TICKS(2);assert(t->z==3310&&t->y==-80);
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(24);keys=0;TICKS(15);assert(t->z==3550&&t->y==0&&t->firelatering&&t->dayhp==0);FL_SHOT("late-rings");printf("PASS C later red concentric pad and hanging forms reachable at 0/5\n");

 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(31);keys=0;TICKS(2);assert(t->z==3860&&t->x==-200);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(70);keys=0;TICKS(2);assert(t->x==500&&t->z==3860&&t->y==0&&t->dayhp==0);FL_SHOT("late-support");
 EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);FL_SHOT("late-support-close");EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(10);keys=0;TICKS(2);assert(t->x==520&&t->z==3860);FL_SHOT("late-edge");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(5);keys=0;TICKS(2);assert(t->z==3870&&t->x==520&&t->y==0);FL_SHOT("narrow-block");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_LEFT;TICKS(15);keys=0;TICKS(2);assert(t->x==370);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(1);keys=0;TICKS(2);assert(t->z==3880&&t->x==370&&t->y==0);FL_SHOT("narrow-enter");
 assert(!t->overflow);printf("PASS FIREBOUNDARY two actual side routes and unchanged collisions\n");retro_unload_game();retro_deinit();dlclose(h);return 0;
 #undef FL_SHOT
 #undef EA_TAP
 }

 if(argc>4&&!strcmp(argv[4],"fireleaf")){
  #define EA_TAP(mask) do{keys=(mask);TICKS(2);keys=0;TICKS(2);}while(0)
  #define FL_SHOT(tag) do{char file[96];snprintf(file,sizeof file,"build/fireleaf-%s.ppm",tag);shot(file);printf("FIRELEAF %s frame %u root %d %d %d yaw %d heading %d zoom %u lands %u walls %u hp %u mask %u portal %u overflow %u polys %u\n",tag,t->frames,t->x,t->y,t->z,t->yaw,t->heading,t->zoom,t->firelands,t->firewalls,t->dayhp,t->firemask,t->fireportal,t->overflow,t->polys);}while(0)
  #define FL_BENCH(tag) do{unsigned ef=t->frames,maxpoly=0;for(int v=0;v<600;v++){retro_run();if(t->polys>maxpoly)maxpoly=t->polys;}printf("FIRELEAFBENCH %s 600 VBlanks updates %u max polygons %u overflow %u\n",tag,t->frames-ef,maxpoly,t->overflow);assert(!t->overflow);unsigned elapsed=t->frames-ef;assert(elapsed<=180);if(elapsed<180)TICKS(180-elapsed);}while(0)
  #define FL_ORBIT(label) do{for(int zm=0;zm<2;zm++){unsigned peak=0;for(int k=1;k<=128;k++){keys=1u<<RETRO_DEVICE_ID_JOYPAD_R;TICKS(1);if(t->packetbytes>peak)peak=t->packetbytes;printf("FIRELEAFPACKET %s %d %d frame %u bytes %u drop %u\n",label,zm,k,t->frames,t->packetbytes,t->packetdrops);if(k%16==0){char tag[48];snprintf(tag,sizeof tag,"%s-orbit-%d-%d",label,zm,k/16);FL_SHOT(tag);}}keys=0;TICKS(2);assert(t->yaw==0&&!t->overflow);printf("FIRELEAFPACKETSUMMARY %s %d peak %u overflow %u\n",label,zm,peak,t->overflow);EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);}}while(0)
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_B);assert(t->menustate==2);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  for(int j=0;j<5;j++)EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_LEFT);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_LEFT);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  assert(t->menusub==6&&t->menulevel==3&&t->menuarea==5&&t->menurow==3);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  unsigned eb=20;while(t->menuarea!=9&&eb--){EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT);}
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_DOWN);assert(t->menuarea==9&&t->menusub==6&&t->menulevel==3);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(2);keys=0;TICKS(3);assert(t->scene==7&&!t->menustate&&t->dayhp==5&&t->z==0);FL_SHOT("entry");printf("PASS C selector 6/1/9 opens distinct warm inner corridor\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(48);keys=0;TICKS(2);assert(t->z==480&&t->firering&&t->dayhp==5);FL_SHOT("rings");printf("PASS C red concentric pad reached from opening\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_LEFT;TICKS(18);keys=0;TICKS(2);assert(t->x==-180);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(20);keys=0;TICKS(2);assert(t->z==680&&(t->firemask&1)&&t->fireflash&&t->dayhp==5);FL_SHOT("gold");printf("PASS C first local gold object and spark, HP retained\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(18);keys=0;TICKS(2);assert(t->x==0);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(22);keys=0;TICKS(2);assert(t->z==900&&(t->firemask&2));FL_SHOT("yellow");printf("PASS C yellow side opening and second local gold contact\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(37);keys=0;TICKS(2);assert(t->z==1270&&t->fireroom&&t->dayhp==5);FL_SHOT("room");printf("PASS C red chamber approached through dark inner route\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(4);keys=0;TICKS(3);assert(t->z==1310&&t->dayhp==4&&t->firedamage&&t->daydamage==1);FL_SHOT("damage");printf("PASS C observed 5/5 to 4/5 sequence with provisional local trigger\n");
 TICKS(65);assert(t->dayhp==4&&t->daydamage==1&&!t->dayinvuln);FL_SHOT("health4");printf("PASS C no repeated damage after provisional one-time contact\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(16);keys=0;TICKS(2);assert(t->x==160);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(30);keys=0;TICKS(2);assert(t->z==1500&&t->y==0&&t->firewalls);FL_SHOT("shelf-edge");printf("PASS C purple raised shelf blocks grounded walk\n");
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(20);keys=0;TICKS(18);assert(t->z>=1640&&t->y==-85&&t->fireshelf&&t->firelands==1&&(t->firemask&8)&&t->dayhp==4);FL_SHOT("shelf");printf("PASS C jump lands on violet shelf and gold sparkle\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(40);keys=0;TICKS(2);assert(t->z==1790&&t->y==-85);
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(29);keys=0;TICKS(5);assert(t->z==2080&&t->y==0&&t->dayhp==4&&!t->overflow);FL_SHOT("old-limit");printf("PASS C previous boundary reaches later dark interior\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(17);keys=0;TICKS(2);assert(t->z==2250&&t->firelate&&t->dayhp==3&&t->firelatedamage==1&&t->firepuff&&t->daydamage==2);FL_SHOT("late-puff");printf("PASS C pale puff and observed 4/5 to 3/5 sequence\n");
 TICKS(44);assert(t->dayhp==3&&!t->firepuff&&!t->dayinvuln);FL_SHOT("late-health3");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_LEFT;TICKS(16);keys=0;TICKS(2);assert(t->x==0);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(25);keys=0;TICKS(2);assert(t->z==2500&&t->dayhp==0&&t->firelatedamage==3&&t->daydamage==5);FL_SHOT("late-zero");printf("PASS C observed 3/5 to 0/5 remains in playable scene\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(28);keys=0;TICKS(2);assert(t->z==2780&&t->dayhp==0&&t->firezeromoves>=28&&(t->firemask&32));FL_SHOT("late-move-zero");printf("PASS C continued movement and gold contact at zero HUD, no inferred end\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(25);keys=0;TICKS(2);assert(t->x==250&&t->fireleaf&&t->dayhp==0);FL_SHOT("late-leaf");printf("PASS C green leaf form approached without invented reward or attack\n");
 FL_BENCH("leaf");FL_ORBIT("leaf");
 assert(t->x==250&&t->z==2780&&t->dayhp==0&&!t->overflow);
 printf("PASS FIRELEAF actual approach and normal/close orbit\n");retro_unload_game();retro_deinit();dlclose(h);return 0;
 #undef FL_ORBIT
 #undef FL_BENCH
 #undef FL_SHOT
 #undef EA_TAP
 }

 if(argc>4&&!strcmp(argv[4],"fireoverhead")){
  #define EA_TAP(mask) do{keys=(mask);TICKS(2);keys=0;TICKS(2);}while(0)
  #define FL_SHOT(tag) do{char file[96];snprintf(file,sizeof file,"build/fireoverhead-%s.ppm",tag);shot(file);printf("FIREOVERHEAD %s frame %u root %d %d %d yaw %d heading %d zoom %u lands %u walls %u hp %u mask %u portal %u overflow %u polys %u\n",tag,t->frames,t->x,t->y,t->z,t->yaw,t->heading,t->zoom,t->firelands,t->firewalls,t->dayhp,t->firemask,t->fireportal,t->overflow,t->polys);}while(0)
  #define FL_BENCH(tag) do{unsigned ef=t->frames,maxpoly=0;for(int v=0;v<600;v++){retro_run();if(t->polys>maxpoly)maxpoly=t->polys;}printf("FIREOVERHEADBENCH %s 600 VBlanks updates %u max polygons %u overflow %u\n",tag,t->frames-ef,maxpoly,t->overflow);assert(!t->overflow);unsigned elapsed=t->frames-ef;assert(elapsed<=180);if(elapsed<180)TICKS(180-elapsed);}while(0)
  #define FL_ORBIT(label) do{for(int zm=0;zm<2;zm++){unsigned peak=0;for(int k=1;k<=128;k++){keys=1u<<RETRO_DEVICE_ID_JOYPAD_R;TICKS(1);if(t->packetbytes>peak)peak=t->packetbytes;printf("FIREOVERHEADPACKET %s %d %d frame %u bytes %u drop %u\n",label,zm,k,t->frames,t->packetbytes,t->packetdrops);if(k%16==0){char tag[48];snprintf(tag,sizeof tag,"%s-orbit-%d-%d",label,zm,k/16);FL_SHOT(tag);}}keys=0;TICKS(2);assert(t->yaw==0&&!t->overflow);printf("FIREOVERHEADPACKETSUMMARY %s %d peak %u overflow %u\n",label,zm,peak,t->overflow);EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);}}while(0)
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_B);assert(t->menustate==2);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  for(int j=0;j<5;j++)EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_LEFT);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_LEFT);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  assert(t->menusub==6&&t->menulevel==3&&t->menuarea==5&&t->menurow==3);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  unsigned eb=20;while(t->menuarea!=9&&eb--){EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT);}
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_DOWN);assert(t->menuarea==9&&t->menusub==6&&t->menulevel==3);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(2);keys=0;TICKS(3);assert(t->scene==7&&!t->menustate&&t->dayhp==5&&t->z==0);FL_SHOT("entry");printf("PASS C selector 6/1/9 opens distinct warm inner corridor\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(48);keys=0;TICKS(2);assert(t->z==480&&t->firering&&t->dayhp==5);FL_SHOT("rings");printf("PASS C red concentric pad reached from opening\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_LEFT;TICKS(18);keys=0;TICKS(2);assert(t->x==-180);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(20);keys=0;TICKS(2);assert(t->z==680&&(t->firemask&1)&&t->fireflash&&t->dayhp==5);FL_SHOT("gold");printf("PASS C first local gold object and spark, HP retained\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(18);keys=0;TICKS(2);assert(t->x==0);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(22);keys=0;TICKS(2);assert(t->z==900&&(t->firemask&2));FL_SHOT("yellow");printf("PASS C yellow side opening and second local gold contact\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(37);keys=0;TICKS(2);assert(t->z==1270&&t->fireroom&&t->dayhp==5);FL_SHOT("room");printf("PASS C red chamber approached through dark inner route\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(4);keys=0;TICKS(3);assert(t->z==1310&&t->dayhp==4&&t->firedamage&&t->daydamage==1);FL_SHOT("damage");printf("PASS C observed 5/5 to 4/5 sequence with provisional local trigger\n");
 TICKS(65);assert(t->dayhp==4&&t->daydamage==1&&!t->dayinvuln);FL_SHOT("health4");printf("PASS C no repeated damage after provisional one-time contact\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(16);keys=0;TICKS(2);assert(t->x==160);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(30);keys=0;TICKS(2);assert(t->z==1500&&t->y==0&&t->firewalls);FL_SHOT("shelf-edge");printf("PASS C purple raised shelf blocks grounded walk\n");
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(20);keys=0;TICKS(18);assert(t->z>=1640&&t->y==-85&&t->fireshelf&&t->firelands==1&&(t->firemask&8)&&t->dayhp==4);FL_SHOT("shelf");printf("PASS C jump lands on violet shelf and gold sparkle\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(40);keys=0;TICKS(2);assert(t->z==1790&&t->y==-85);
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(29);keys=0;TICKS(5);assert(t->z==2080&&t->y==0&&t->dayhp==4&&!t->overflow);FL_SHOT("old-limit");printf("PASS C previous boundary reaches later dark interior\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(17);keys=0;TICKS(2);assert(t->z==2250&&t->firelate&&t->dayhp==3&&t->firelatedamage==1&&t->firepuff&&t->daydamage==2);FL_SHOT("late-puff");printf("PASS C pale puff and observed 4/5 to 3/5 sequence\n");
 TICKS(44);assert(t->dayhp==3&&!t->firepuff&&!t->dayinvuln);FL_SHOT("late-health3");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_LEFT;TICKS(16);keys=0;TICKS(2);assert(t->x==0);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(25);keys=0;TICKS(2);assert(t->z==2500&&t->dayhp==0&&t->firelatedamage==3&&t->daydamage==5);FL_SHOT("late-zero");printf("PASS C observed 3/5 to 0/5 remains in playable scene\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(28);keys=0;TICKS(2);assert(t->z==2780&&t->dayhp==0&&t->firezeromoves>=28&&(t->firemask&32));FL_SHOT("late-move-zero");printf("PASS C continued movement and gold contact at zero HUD, no inferred end\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(25);keys=0;TICKS(2);assert(t->x==250&&t->fireleaf&&t->dayhp==0);FL_SHOT("late-leaf");printf("PASS C green leaf form approached without invented reward or attack\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_LEFT;TICKS(45);keys=0;TICKS(2);assert(t->x==-200);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(45);keys=0;TICKS(2);assert((t->z==3080||t->z==3000)&&t->y==0);
 int wedge_extra=(3080-t->z)/10;keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(16+wedge_extra);keys=0;TICKS(18-wedge_extra);assert(t->z>=3190&&t->y==-80&&t->firelateshelf&&t->firezerojumps==1&&t->dayhp==0);FL_SHOT("late-wedge");printf("PASS C jump at 0/5 lands on local triangular purple ledge\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(20);keys=0;TICKS(2);assert(t->z==3310&&t->y==-80);
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(24);keys=0;TICKS(15);assert(t->z==3550&&t->y==0&&t->firelatering&&t->dayhp==0);FL_SHOT("late-rings");printf("PASS C later red concentric pad and hanging forms reachable at 0/5\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(33);keys=0;TICKS(3);assert(t->z==3880&&t->dayhp==0&&!t->overflow);FL_SHOT("old-late-limit");printf("PASS C narrow continuation from previous local boundary\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(33);keys=0;TICKS(3);assert(t->z==4210&&t->dayhp==1&&t->firerecover&&t->daydamage==5);FL_SHOT("final-health1");printf("PASS C observed zero to one HUD recovery with provisional trigger\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(20);keys=0;TICKS(2);assert(t->x==0&&t->z==4210&&t->dayhp==1);FL_SHOT("center-entry");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(20);keys=0;TICKS(2);assert(t->z==4410&&t->x==0&&t->dayhp==1);FL_SHOT("cluster-near");
 FL_BENCH("cluster");FL_ORBIT("cluster");
 assert(t->x==0&&t->z==4410&&t->dayhp==1&&!t->overflow);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(25);keys=0;TICKS(3);assert(t->z==4660&&t->dayhp==1);FL_SHOT("cluster-limit");
 printf("PASS FIREOVERHEAD actual approach and normal/close orbit\n");retro_unload_game();retro_deinit();dlclose(h);return 0;
 #undef FL_ORBIT
 #undef FL_BENCH
 #undef FL_SHOT
 #undef EA_TAP
 }

 if(argc>4&&(!strcmp(argv[4],"moonpinkfast")||!strcmp(argv[4],"moonpinknear")||!strcmp(argv[4],"moonpinkcenter")||!strcmp(argv[4],"moonhazard")||!strcmp(argv[4],"moonhazardclose"))){
  #define EA_TAP(mask) do{keys=(mask);TICKS(2);keys=0;TICKS(2);}while(0)
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_B);assert(t->menustate==2);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  for(int j=0;j<5;j++)EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_LEFT);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_LEFT);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  assert(t->menusub==6&&t->menulevel==3&&t->menuarea==5&&t->menurow==3);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  unsigned eb=40;while(t->menuarea!=15&&eb--){EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT);}
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_DOWN);assert(t->menuarea==15&&t->menusub==6&&t->menulevel==3);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(2);keys=0;TICKS(3);assert(t->scene==4&&!t->menustate&&t->moonphase==1);
  unsigned left=9000;while(t->moontick<1320&&left--)retro_run();assert(left);TICKS(3);
  assert(!t->moonphase&&t->x==0&&t->z==0&&t->dayhp==5);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(25);keys=0;TICKS(3);assert(t->x==190&&t->moonwalls>0);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_LEFT;TICKS(19);keys=0;TICKS(2);assert(t->x==0);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(70);keys=0;TICKS(2);assert(t->z==700&&t->moonzone==0);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_LEFT;TICKS(25);keys=0;TICKS(2);assert(t->x==-250&&t->z==700&&t->moonzone==1&&t->yaw==3072);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(90);keys=0;TICKS(3);assert(t->x==-1150&&t->moonreached&&t->moonzone==2);
  unsigned ml=130;while(!t->moonorbhits&&ml--)TICKS(1);
  assert(t->moonorbhits==1&&t->dayhp==4&&t->daydamage==1);TICKS(62);assert(t->moonorbstate==3&&!t->dayinvuln);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(50);keys=0;TICKS(3);assert(t->x==-1420&&t->scene==4);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_DOWN;TICKS(14);keys=0;TICKS(3);assert(t->x==-1280);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(39);keys=0;TICKS(3);assert(t->z==1090&&t->moonzone==3&&t->yaw==0&&t->moonside);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(44);keys=0;TICKS(2);assert(t->moongold&&t->dayhp==4);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(100);keys=0;TICKS(3);assert(t->z==2370&&t->moongold&&!t->overflow);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(21);keys=0;TICKS(3);assert(t->x==-1070&&t->z==2370&&t->moonzone==4&&t->yaw==1024&&(t->moonplatformmask&1));
  #define PK_MOVE(mask,n) do{keys=(mask);TICKS(n);keys=0;TICKS(3);}while(0)
  PK_MOVE(1u<<RETRO_DEVICE_ID_JOYPAD_UP,60);assert(t->x==-650&&t->y==0);
  keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(7);keys=0;TICKS(45);assert(t->x==-650&&t->y==0&&t->moonvoidreturns==1&&t->dayhp==4);
  keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(14);assert(t->y<0);keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(10);keys=0;TICKS(3);assert(t->x==-420&&t->y==-35&&t->moonplatformlands==1&&(t->moonplatformmask&2));
  PK_MOVE(1u<<RETRO_DEVICE_ID_JOYPAD_UP,50);assert(t->x==-70&&t->y==-35);
  keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(24);keys=0;TICKS(4);assert(t->x==160&&t->y==-55&&t->moonplatformlands==2&&(t->moonplatformmask&4));
  PK_MOVE(1u<<RETRO_DEVICE_ID_JOYPAD_UP,100);assert(t->x==970&&t->y==-55&&t->moonplatformmask==15&&t->dayhp==4);
  PK_MOVE(1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT,13);assert(t->x==970&&t->z==2240&&(t->moongemmask&4));
  PK_MOVE(1u<<RETRO_DEVICE_ID_JOYPAD_DOWN,21);assert(t->x==760&&t->moongemmask==7&&t->dayhp==4);
  PK_MOVE(1u<<RETRO_DEVICE_ID_JOYPAD_UP,36);assert(t->x==1120&&t->moonzone==5&&t->moonfinal&&t->moongemmask==15);
  PK_MOVE(1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT,16);assert(t->z==2080);
  PK_MOVE(1u<<RETRO_DEVICE_ID_JOYPAD_UP,8);assert(t->x==1200&&(t->moongemmask&16));
  PK_MOVE(1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT,7);
  PK_MOVE(1u<<RETRO_DEVICE_ID_JOYPAD_UP,6);assert(t->x==1260&&t->z==2010&&t->moonpurple&&t->dayhp==4);
  #define PK_SHOT(label,k) do{char file[80];snprintf(file,sizeof file,"build/moonpink-%s-%03d.ppm",label,k);shot(file);printf("MOONPINK %s %d frame %u root %d %d %d yaw %d heading %d zoom %u hp %u gems %x jumps %u drop %u\n",label,k,t->frames,t->x,t->y,t->z,t->yaw,t->heading,t->zoom,t->dayhp,t->moongemmask,t->moonpurplejumps,t->packetdrops);}while(0)
  if(!strcmp(argv[4],"moonhazard")||!strcmp(argv[4],"moonhazardclose")){
   keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(1);keys=0;TICKS(33);assert(t->y==-55&&t->dayhp==4&&t->moonpurplejumps==1);
   PK_MOVE(1u<<RETRO_DEVICE_ID_JOYPAD_UP,27);assert(t->x==1530&&(t->moongemmask&32));
   PK_MOVE(1u<<RETRO_DEVICE_ID_JOYPAD_LEFT,6);assert(t->z==2070&&(t->moongemmask&64));
   PK_MOVE(1u<<RETRO_DEVICE_ID_JOYPAD_UP,19);assert(t->x==1720);
   PK_MOVE(1u<<RETRO_DEVICE_ID_JOYPAD_LEFT,32);assert(t->z==2390&&t->dayhp==4);
   PK_MOVE(1u<<RETRO_DEVICE_ID_JOYPAD_DOWN,9);assert(t->x==1630&&t->moongemmask==255&&t->dayhp==4);
   #define HAZARD_STATE(tag,k) printf("HAZARD %s %d frame %u root %d %d %d yaw %d hp %u sweep %u end %u gems %x damage %u bytes %u drop %u\n",tag,k,t->frames,t->x,t->y,t->z,t->yaw,t->dayhp,t->moonsweep,t->moonend,t->moongemmask,t->daydamage,t->packetbytes,t->packetdrops)
   #define HAZARD_SHOT(tag,k) do{char file[80];snprintf(file,sizeof file,"build/hazard-%s-%03d.ppm",tag,k);shot(file);}while(0)
   if(!strcmp(argv[4],"moonhazardclose"))EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);
   unsigned begin=frame;
   for(int k=0;k<144;k++){keys=0;TICKS(1);HAZARD_STATE("sweep-safe",k);assert(t->dayhp==4&&!t->moonend&&!t->overflow);if(k%12==0)HAZARD_SHOT("sweep-safe",k);}
   printf("HAZARDPACE sweep updates 144 VBlanks %u\n",frame-begin);begin=frame;
   for(int k=0;k<128;k++){keys=1u<<RETRO_DEVICE_ID_JOYPAD_R;TICKS(1);HAZARD_STATE("orbit",k);if(k%8==0)HAZARD_SHOT("orbit",k);}
   printf("HAZARDPACE orbit updates 128 VBlanks %u\n",frame-begin);begin=frame;
   keys=0;TICKS(3);assert(t->yaw==1024&&t->dayhp==4);
   for(int k=0;k<20;k++){keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(1);HAZARD_STATE("contact",k);if(k%2==0)HAZARD_SHOT("contact",k);}
   keys=0;TICKS(5);assert(!t->dayhp&&t->moonend==1&&t->daydamage==5);HAZARD_SHOT("zero",0);HAZARD_STATE("zero",0);
   printf("HAZARDPACE approach updates 28 VBlanks %u\n",frame-begin);
   TICKS(75);assert(t->moonend==2&&!t->dayhp&&!t->overflow);HAZARD_SHOT("black",0);HAZARD_STATE("black",0);
   printf("PASS MOONHAZARD full sweep at safe root and unchanged terminal contact\n");retro_unload_game();retro_deinit();dlclose(h);return 0;
   #undef HAZARD_STATE
   #undef HAZARD_SHOT
  }
  if(!strcmp(argv[4],"moonpinkcenter")){
   #define PK_STATE(tag,k) printf("PINKCENTER %s %d frame %u root %d %d %d yaw %d hp %u gems %x jumps %u seen %u drop %u\n",tag,k,t->frames,t->x,t->y,t->z,t->yaw,t->dayhp,t->moongemmask,t->moonpurplejumps,t->moonpurple,t->packetdrops)
   for(int pass=0;pass<2;pass++){
    if(pass){PK_MOVE(1u<<RETRO_DEVICE_ID_JOYPAD_UP,7);PK_MOVE(1u<<RETRO_DEVICE_ID_JOYPAD_LEFT,8);assert(t->x==1330&&t->z==2090);}
    PK_STATE("standing",pass);PK_SHOT("center-standing",pass);
    for(int k=0;k<30;k++){keys=k==0?(1u<<RETRO_DEVICE_ID_JOYPAD_B):0;TICKS(1);PK_STATE("jump",pass*30+k);if(k==5||k==10||k==20)PK_SHOT("center-jump",pass*30+k);}
    assert(t->y==-55&&t->dayhp==4&&t->moonpurplejumps==pass+1&&!t->overflow);
   }
   keys=0;PK_MOVE(1u<<RETRO_DEVICE_ID_JOYPAD_DOWN,7);PK_MOVE(1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT,8);assert(t->x==1260&&t->z==2010&&t->dayhp==4);PK_STATE("return",0);PK_SHOT("center-return",0);
   printf("PASS MOONPINKCENTER proxy and visual center jumps preserve existing HP and counters\n");retro_unload_game();retro_deinit();dlclose(h);return 0;
   #undef PK_STATE
  }
  // Step backward from the object to inspect its actual silhouette without
  // a head crossing the object, then orbit normal and close views.
  int near=!strcmp(argv[4],"moonpinknear");if(!near)PK_MOVE(1u<<RETRO_DEVICE_ID_JOYPAD_DOWN,10);assert(t->x==(near?1260:1160)&&t->z==2010);PK_SHOT("approach",0);
  for(int z=0;z<2;z++){
   unsigned peak=0;for(int k=1;k<=128;k++){keys=1u<<RETRO_DEVICE_ID_JOYPAD_R;TICKS(1);if(t->packetbytes>peak)peak=t->packetbytes;printf("PINKPACKET %d %d frame %u root %d %d %d yaw %d bytes %u drop %u\n",z,k,t->frames,t->x,t->y,t->z,t->yaw,t->packetbytes,t->packetdrops);if(k%16==0)PK_SHOT("orbit",z*128+k);}
   keys=0;TICKS(2);assert(t->x==(near?1260:1160)&&t->z==2010&&t->yaw==1024&&t->dayhp==4&&!t->overflow);printf("PINKSUMMARY %d peak %u overflow %u\n",z,peak,t->overflow);EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);
  }
  printf("PASS MOONPINK actual approach and normal/close orbit, existing object interaction unchanged\n");retro_unload_game();retro_deinit();dlclose(h);return 0;
  #undef PK_MOVE
  #undef PK_SHOT
  #undef EA_TAP
 }

 if(argc>4&&!strcmp(argv[4],"moonpillarallfast")){
  #define EA_TAP(mask) do{keys=(mask);TICKS(2);keys=0;TICKS(2);}while(0)
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_B);assert(t->menustate==2);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  for(int j=0;j<5;j++)EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_LEFT);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_LEFT);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  assert(t->menusub==6&&t->menulevel==3&&t->menuarea==5&&t->menurow==3);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  unsigned eb=40;while(t->menuarea!=15&&eb--){EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT);}
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_DOWN);assert(t->menuarea==15&&t->menusub==6&&t->menulevel==3);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(2);keys=0;TICKS(3);assert(t->scene==4&&!t->menustate&&t->moonphase==1);
  unsigned left=9000;while(t->moontick<1320&&left--)retro_run();assert(left);TICKS(3);
  assert(!t->moonphase&&t->x==0&&t->z==0&&t->dayhp==5);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(25);keys=0;TICKS(3);assert(t->x==190&&t->moonwalls>0);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_LEFT;TICKS(19);keys=0;TICKS(2);assert(t->x==0);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(70);keys=0;TICKS(2);assert(t->z==700&&t->moonzone==0);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_LEFT;TICKS(25);keys=0;TICKS(2);assert(t->x==-250&&t->z==700&&t->moonzone==1&&t->yaw==3072);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(90);keys=0;TICKS(3);assert(t->x==-1150&&t->moonreached&&t->moonzone==2);
  unsigned ml=130;while(!t->moonorbhits&&ml--)TICKS(1);
  assert(t->moonorbhits==1&&t->dayhp==4&&t->daydamage==1);TICKS(62);assert(t->moonorbstate==3&&!t->dayinvuln);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(50);keys=0;TICKS(3);assert(t->x==-1420&&t->scene==4);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_DOWN;TICKS(14);keys=0;TICKS(3);assert(t->x==-1280);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(39);keys=0;TICKS(3);assert(t->z==1090&&t->moonzone==3&&t->yaw==0&&t->moonside);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(44);keys=0;TICKS(2);assert(t->moongold&&t->dayhp==4);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(100);keys=0;TICKS(3);assert(t->z==2370&&t->moongold&&!t->overflow);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(21);keys=0;TICKS(3);assert(t->x==-1070&&t->z==2370&&t->moonzone==4&&t->yaw==1024&&(t->moonplatformmask&1));
  #define PA_SHOT(label,k) do{char file[80];snprintf(file,sizeof file,"build/pillarall-%s-%03d.ppm",label,k);shot(file);printf("PILLARALL %s %d frame %u root %d %d %d yaw %d heading %d zoom %u hp %u walls %u drop %u\n",label,k,t->frames,t->x,t->y,t->z,t->yaw,t->heading,t->zoom,t->dayhp,t->moonwalls,t->packetdrops);}while(0)
  #define PA_MOVE(mask,n) do{keys=(mask);TICKS(n);keys=0;TICKS(3);}while(0)
  #define PA_ORBIT(label) do{int ox=t->x,oy=t->y,oz=t->z,oa=t->yaw;for(int z=0;z<2;z++){for(int k=1;k<=128;k++){keys=1u<<RETRO_DEVICE_ID_JOYPAD_R;TICKS(1);if(k%16==0)PA_SHOT(label,z*128+k);}keys=0;TICKS(2);assert(t->x==ox&&t->y==oy&&t->z==oz&&t->yaw==oa&&!t->overflow);EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);}assert(!t->zoom);}while(0)
  for(int k=1;k<=14;k++){keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(1);if(k>=10)PA_SHOT("first-walk",k);}keys=0;TICKS(3);assert(t->x==-930&&t->z==2370);PA_SHOT("first-idle",0);PA_ORBIT("first-orbit");
  unsigned wa=t->moonwalls;PA_MOVE(1u<<RETRO_DEVICE_ID_JOYPAD_LEFT,12);assert(t->z==2370&&t->moonwalls==wa+12);PA_SHOT("first-block",0);
  PA_MOVE(1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT,5);assert(t->z==2320);PA_SHOT("first-retreat",0);PA_MOVE(1u<<RETRO_DEVICE_ID_JOYPAD_LEFT,5);PA_MOVE(1u<<RETRO_DEVICE_ID_JOYPAD_DOWN,14);assert(t->x==-1070&&t->z==2370);
  PA_MOVE(1u<<RETRO_DEVICE_ID_JOYPAD_UP,60);assert(t->x==-650&&t->y==0);
  keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(7);keys=0;TICKS(45);assert(t->x==-650&&t->y==0&&t->moonvoidreturns==1&&t->dayhp==4);
  keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(14);assert(t->y<0);keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(10);keys=0;TICKS(3);assert(t->x==-420&&t->y==-35&&t->moonplatformlands==1&&(t->moonplatformmask&2));
  for(int k=1;k<=15;k++){keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(1);if(k>=11)PA_SHOT("second-walk",k);}keys=0;TICKS(3);assert(t->x==-270&&t->z==2370);PA_SHOT("second-idle",0);PA_ORBIT("second-orbit");
  wa=t->moonwalls;PA_MOVE(1u<<RETRO_DEVICE_ID_JOYPAD_LEFT,12);assert(t->z==2370&&t->moonwalls==wa+12);PA_SHOT("second-block",0);
  PA_MOVE(1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT,5);PA_SHOT("second-retreat",0);PA_MOVE(1u<<RETRO_DEVICE_ID_JOYPAD_LEFT,5);PA_MOVE(1u<<RETRO_DEVICE_ID_JOYPAD_DOWN,15);assert(t->x==-420&&t->z==2370);
  PA_MOVE(1u<<RETRO_DEVICE_ID_JOYPAD_UP,50);assert(t->x==-70&&t->y==-35);
  keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(24);keys=0;TICKS(4);assert(t->x==160&&t->y==-55&&t->moonplatformlands==2&&(t->moonplatformmask&4));
  PA_MOVE(1u<<RETRO_DEVICE_ID_JOYPAD_UP,4);assert(t->x==200);
  for(int k=1;k<=27;k++){keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(1);if(k>=23)PA_SHOT("third-walk",k);}keys=0;TICKS(3);assert(t->x==200&&t->z==2100);PA_SHOT("third-idle",0);PA_ORBIT("third-orbit");
  wa=t->moonwalls;PA_MOVE(1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT,12);assert(t->z==2100&&t->moonwalls==wa+12);PA_SHOT("third-block",0);
  PA_MOVE(1u<<RETRO_DEVICE_ID_JOYPAD_LEFT,5);assert(t->z==2150);PA_SHOT("third-retreat",0);
  printf("PASS PILLARALL all three actual approach/orbit/blocked/retreat probes and two gap jumps\n");retro_unload_game();retro_deinit();dlclose(h);return 0;
  #undef PA_SHOT
  #undef PA_MOVE
  #undef PA_ORBIT
  #undef EA_TAP
 }

 if(argc>4&&!strcmp(argv[4],"mooncorridor")){
  #define EA_TAP(mask) do{keys=(mask);TICKS(2);keys=0;TICKS(2);}while(0)
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_B);assert(t->menustate==2);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  for(int j=0;j<5;j++)EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_LEFT);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_LEFT);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  assert(t->menusub==6&&t->menulevel==3&&t->menuarea==5&&t->menurow==3);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  unsigned eb=40;while(t->menuarea!=15&&eb--){EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT);}
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_DOWN);assert(t->menuarea==15&&t->menusub==6&&t->menulevel==3);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(2);keys=0;TICKS(3);assert(t->scene==4&&!t->menustate&&t->moonphase==1);
  unsigned left=9000;while(t->moontick<1320&&left--)retro_run();assert(left);TICKS(3);
  assert(!t->moonphase&&t->x==0&&t->z==0&&t->dayhp==5);
  #define MC_SHOT(tag) do{char file[100];snprintf(file,sizeof file,"build/mooncorridor-%s.ppm",tag);shot(file);printf("MOONCORRIDOR %s frame %u root %d %d %d yaw %d heading %d zoom %u hp %u walls %u lands %u zone %u overflow %u polys %u\n",tag,t->frames,t->x,t->y,t->z,t->yaw,t->heading,t->zoom,t->dayhp,t->moonwalls,t->moonlands,t->moonzone,t->overflow,t->polys);}while(0)
  #define MC_ORBIT(tag) do{int ox=t->x,oy=t->y,oz=t->z,oa=t->yaw,oh=t->dayhp;assert(!t->zoom);for(int zoom=0;zoom<2;zoom++){unsigned peak=0;for(int k=1;k<=128;k++){keys=1u<<RETRO_DEVICE_ID_JOYPAD_R;TICKS(1);if(t->packetbytes>peak)peak=t->packetbytes;printf("MOONPACKET %s %d %d frame %u bytes %u drop %u\n",tag,zoom,k,t->frames,t->packetbytes,t->packetdrops);if(k%16==0){char name[44];snprintf(name,sizeof name,"%s-orbit-%d-%d",tag,zoom,k/16);MC_SHOT(name);}}keys=0;TICKS(2);assert(t->x==ox&&t->y==oy&&t->z==oz&&t->yaw==oa&&t->dayhp==oh&&!t->overflow);printf("MOONPACKETSUMMARY %s %d peak %u overflow %u\n",tag,zoom,peak,t->overflow);EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);}assert(!t->zoom);unsigned ef=t->frames,maxpoly=0;for(int v=0;v<600;v++){retro_run();if(t->polys>maxpoly)maxpoly=t->polys;}printf("MOONBENCH %s 600 VBlanks updates %u max polygons %u overflow %u\n",tag,t->frames-ef,maxpoly,t->overflow);}while(0)
  MC_SHOT("entry");MC_ORBIT("entry");
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(25);keys=0;TICKS(3);assert(t->x==190&&t->moonwalls>0);MC_SHOT("wall");
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_LEFT;TICKS(19);keys=0;TICKS(2);assert(t->x==0);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(70);keys=0;TICKS(2);assert(t->z==700&&t->moonzone==0);MC_SHOT("turn");
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_LEFT;TICKS(25);keys=0;TICKS(2);assert(t->x==-250&&t->z==700&&t->moonzone==1&&t->yaw==3072);MC_SHOT("bend");
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(90);keys=0;TICKS(3);assert(t->x==-1150&&t->moonreached&&t->moonzone==2);
  unsigned ml=130;while(!t->moonorbhits&&ml--)TICKS(1);
  assert(t->moonorbhits==1&&t->dayhp==4&&t->daydamage==1);TICKS(62);assert(t->moonorbstate==3&&!t->dayinvuln);
  MC_SHOT("room");MC_ORBIT("room");
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(50);keys=0;TICKS(3);assert(t->x==-1420&&t->scene==4);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_DOWN;TICKS(14);keys=0;TICKS(3);assert(t->x==-1280);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(39);keys=0;TICKS(3);assert(t->z==1090&&t->moonzone==3&&t->yaw==0&&t->moonside);MC_SHOT("side");MC_ORBIT("side");
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(44);keys=0;TICKS(2);assert(t->moongold&&t->moongoldflash&&t->dayhp==4);MC_SHOT("gold");
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(100);keys=0;TICKS(3);assert(t->z==2370&&t->moongold&&!t->moonflash&&!t->overflow);MC_SHOT("relief");
  printf("PASS MOONCORRIDOR actual route, 768 orbit updates and three benchmarks\n");
  retro_unload_game();retro_deinit();dlclose(h);return 0;
  #undef MC_SHOT
  #undef MC_ORBIT
  #undef EA_TAP
 }

 if(argc>4&&!strcmp(argv[4],"moonload")){
  #define EA_TAP(mask) do{keys=(mask);TICKS(2);keys=0;TICKS(2);}while(0)
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_B);assert(t->menustate==2);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  for(int j=0;j<5;j++)EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_LEFT);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_LEFT);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  assert(t->menusub==6&&t->menulevel==3&&t->menuarea==5&&t->menurow==3);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  unsigned eb=40;while(t->menuarea!=15&&eb--){EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT);}
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_DOWN);assert(t->menuarea==15&&t->menusub==6&&t->menulevel==3);
  #define ML_LOAD(tag) do{unsigned b=0,v=0;keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;while((t->menustate||t->scene!=4)&&b<600){retro_run();b++;}assert(!t->menustate&&t->scene==4&&t->dayhp==5&&t->y==0&&t->moonphase==1);keys=0;unsigned goal=t->frames+1;while(t->frames<goal&&v<60){retro_run();v++;}assert(t->frames==goal&&!t->overflow);printf("MOONLOAD %s state %u VBlanks next %u frame %u root %d %d %d tick %u\n",tag,b,v,t->frames,t->x,t->y,t->z,t->moontick);shot("build/moonload-"tag".ppm");if(argc>5){uint8_t*ram=retro_get_memory_data(RETRO_MEMORY_SYSTEM_RAM);unsigned a=strtoul(argv[5],0,16)&0x1fffff;assert(ram&&a+16<=retro_get_memory_size(RETRO_MEMORY_SYSTEM_RAM));uint32_t v[4];memcpy(v,ram+a,16);printf("PINKVRAM %s count %u hash %08x bad %u adjacent %u\n",tag,v[0],v[1],v[2],v[3]);assert(!v[2]&&!v[3]);}}while(0)
  ML_LOAD("cold");
  #define ML_WAIT(n,tag) do{unsigned left=8000;while(t->moontick<(n)&&left--)retro_run();assert(t->moontick>=(n));TICKS(2);printf("MOONPHASE %s tick %u phase %u root %d %d %d hp %u overflow %u\n",tag,t->moontick,t->moonphase,t->x,t->y,t->z,t->dayhp,t->overflow);shot("build/moonload-"tag".ppm");}while(0)
  ML_WAIT(170,"clouds");ML_WAIT(425,"separated");ML_WAIT(645,"aligned");ML_WAIT(780,"fade");ML_WAIT(950,"black");ML_WAIT(1320,"corridor");
  assert(t->moonphase==0&&t->dayhp==5&&t->x==0&&t->z==0&&!t->overflow);
  #undef ML_WAIT
  for(int n=0;n<2;n++){
   EA_TAP((1u<<RETRO_DEVICE_ID_JOYPAD_SELECT)|(1u<<RETRO_DEVICE_ID_JOYPAD_START));assert(t->menustate==1);
   EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_B);assert(t->menustate==2&&t->menuarea==15);
   if(n==0){ML_LOAD("reload-1");}else{ML_LOAD("reload-2");}
  }
  printf("PASS MOONLOAD three actual area transitions\n");
  retro_unload_game();retro_deinit();dlclose(h);return 0;
  #undef ML_LOAD
  #undef EA_TAP
 }

 if(argc>4&&!strcmp(argv[4],"sandrock")){
  #define EA_TAP(mask) do{keys=(mask);TICKS(2);keys=0;TICKS(2);}while(0)
  #define SP_SHOT(tag) do{char file[96];snprintf(file,sizeof file,"build/sandrock-%s.ppm",tag);shot(file);printf("SANDROCK %s frame %u root %d %d %d yaw %d heading %d zoom %u lands %u walls %u hp %u mask %u plant %u overflow %u polys %u\n",tag,t->frames,t->x,t->y,t->z,t->yaw,t->heading,t->zoom,t->sandlands,t->sandwalls,t->dayhp,t->sandmask,t->sandplant,t->overflow,t->polys);}while(0)
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_B);assert(t->menustate==2);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  for(int j=0;j<5;j++)EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_LEFT);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_LEFT);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  assert(t->menusub==6&&t->menulevel==3&&t->menuarea==5&&t->menurow==3);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  unsigned eb=40;while(t->menuarea!=15&&eb--){EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT);}
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_DOWN);assert(t->menuarea==15&&t->menusub==6&&t->menulevel==3);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(2);keys=0;TICKS(3);assert(t->scene==4&&!t->menustate&&t->dayhp==5&&t->y==0&&t->moonphase==1);SP_SHOT("entry");printf("PASS C selector 6/1/7 distinct dark sandy area\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(65);keys=0;TICKS(2);assert(t->z==650&&t->y==0&&(t->sandmask&1)&&t->sandflash&&t->dayhp==5);SP_SHOT("clearing");printf("PASS C slope to ochre clearing, golden contact without health change\n");
 TICKS(30);assert(!t->sandflash&&t->sandmask==1);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(50);keys=0;TICKS(2);assert(t->z==1090&&t->sandwalls&&t->y==0);SP_SHOT("edge");printf("PASS C raised mossy rock blocks grounded movement\n");
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(11);keys=0;TICKS(18);assert(t->z==1160&&t->y==-65&&t->sandrocks==1&&(t->sandmask&4));SP_SHOT("top");printf("PASS C jump lands on rock and contacts second route gold object\n");
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);SP_SHOT("top-close");EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);
  for(int zoom=0;zoom<2;zoom++){
   unsigned peak=0;for(int k=1;k<=128;k++){keys=1u<<RETRO_DEVICE_ID_JOYPAD_R;TICKS(1);if(t->packetbytes>peak)peak=t->packetbytes;printf("SANDROCKPACKET %d %d frame %u bytes %u drop %u\n",zoom,k,t->frames,t->packetbytes,t->packetdrops);if(k%16==0){char tag[24];snprintf(tag,sizeof tag,"orbit-%d-%d",zoom,k/16);SP_SHOT(tag);}}
   keys=0;TICKS(2);assert(t->yaw==0&&t->dayhp==5&&t->z==1160);printf("SANDROCKPACKETSUMMARY %d peak %u overflow %u\n",zoom,peak,t->overflow);
   EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);
  }
  unsigned ef=t->frames,maxpoly=0;for(int v=0;v<600;v++){retro_run();if(t->polys>maxpoly)maxpoly=t->polys;}
  printf("PASS SANDROCK 600 VBlanks updates %u max polygons %u overflow %u\n",t->frames-ef,maxpoly,t->overflow);
  assert(!t->overflow);
  retro_unload_game();retro_deinit();dlclose(h);return 0;
  #undef SP_SHOT
  #undef EA_TAP
 }

 if(argc>4&&!strcmp(argv[4],"sandrocklate")){
  #define EA_TAP(mask) do{keys=(mask);TICKS(2);keys=0;TICKS(2);}while(0)
  #define SP_SHOT(tag) do{char file[96];snprintf(file,sizeof file,"build/sandrocklate-%s.ppm",tag);shot(file);printf("SANDROCKLATE %s frame %u root %d %d %d yaw %d heading %d zoom %u lands %u walls %u hp %u mask %u plant %u overflow %u polys %u\n",tag,t->frames,t->x,t->y,t->z,t->yaw,t->heading,t->zoom,t->sandlands,t->sandwalls,t->dayhp,t->sandmask,t->sandplant,t->overflow,t->polys);}while(0)
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_B);assert(t->menustate==2);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  for(int j=0;j<5;j++)EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_LEFT);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_LEFT);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  assert(t->menusub==6&&t->menulevel==3&&t->menuarea==5&&t->menurow==3);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  unsigned eb=40;while(t->menuarea!=15&&eb--){EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT);}
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_DOWN);assert(t->menuarea==15&&t->menusub==6&&t->menulevel==3);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(2);keys=0;TICKS(3);assert(t->scene==4&&!t->menustate&&t->dayhp==5&&t->y==0&&t->moonphase==1);printf("PASS C selector 6/1/7 distinct dark sandy area\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(65);keys=0;TICKS(2);assert(t->z==650&&t->y==0&&(t->sandmask&1)&&t->sandflash&&t->dayhp==5);printf("PASS C slope to ochre clearing, golden contact without health change\n");
 TICKS(30);assert(!t->sandflash&&t->sandmask==1);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(50);keys=0;TICKS(2);assert(t->z==1090&&t->sandwalls&&t->y==0);printf("PASS C raised mossy rock blocks grounded movement\n");
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(11);keys=0;TICKS(18);assert(t->z==1160&&t->y==-65&&t->sandrocks==1&&(t->sandmask&4));printf("PASS C jump lands on rock and contacts second route gold object\n");
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(14);keys=0;TICKS(2);assert(t->z==1300&&t->y==-65);
  keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(24);keys=0;TICKS(9);assert(t->z==1540&&t->y==-6);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(62);keys=0;TICKS(2);assert(t->z==2160&&t->sandplant&&t->dayhp==5);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(130);keys=0;TICKS(3);assert(t->z==3460&&t->sandlate);SP_SHOT("clearing");
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(60);keys=0;TICKS(2);assert(t->z==3890&&t->y==0);SP_SHOT("edge");
  keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(14);keys=0;TICKS(18);assert(t->z>=3980&&t->z<=4000&&t->y==-82&&t->sandlatelands==1);SP_SHOT("top");
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);SP_SHOT("top-close");EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);
  for(int i=0;i<8;i++){keys=1u<<RETRO_DEVICE_ID_JOYPAD_R;TICKS(16);keys=0;TICKS(2);char tag[24];snprintf(tag,sizeof tag,"orbit-%d",i);SP_SHOT(tag);}
  assert(t->yaw==0&&t->dayhp==5&&!t->overflow);
  unsigned ef=t->frames,maxpoly=0;for(int v=0;v<600;v++){retro_run();if(t->polys>maxpoly)maxpoly=t->polys;}
  printf("PASS SANDROCKLATE 600 VBlanks updates %u max polygons %u overflow %u\n",t->frames-ef,maxpoly,t->overflow);
  assert(!t->overflow);retro_unload_game();retro_deinit();dlclose(h);return 0;
  #undef SP_SHOT
  #undef EA_TAP
 }

 if(argc>4&&!strcmp(argv[4],"sandlight")){
  #define EA_TAP(mask) do{keys=(mask);TICKS(2);keys=0;TICKS(2);}while(0)
  #define SP_SHOT(tag) do{char file[96];snprintf(file,sizeof file,"build/sandlight-%s.ppm",tag);shot(file);printf("SANDLIGHT %s frame %u root %d %d %d yaw %d heading %d zoom %u lands %u walls %u hp %u mask %u plant %u overflow %u polys %u\n",tag,t->frames,t->x,t->y,t->z,t->yaw,t->heading,t->zoom,t->sandlands,t->sandwalls,t->dayhp,t->sandmask,t->sandplant,t->overflow,t->polys);}while(0)
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_B);assert(t->menustate==2);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  for(int j=0;j<5;j++)EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_LEFT);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_LEFT);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  assert(t->menusub==6&&t->menulevel==3&&t->menuarea==5&&t->menurow==3);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  unsigned eb=40;while(t->menuarea!=15&&eb--){EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT);}
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_DOWN);assert(t->menuarea==15&&t->menusub==6&&t->menulevel==3);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(2);keys=0;TICKS(3);assert(t->scene==4&&!t->menustate&&t->dayhp==5&&t->y==0&&t->moonphase==1);printf("PASS C selector 6/1/7 distinct dark sandy area\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(65);keys=0;TICKS(2);assert(t->z==650&&t->y==0&&(t->sandmask&1)&&t->sandflash&&t->dayhp==5);printf("PASS C slope to ochre clearing, golden contact without health change\n");
 TICKS(30);assert(!t->sandflash&&t->sandmask==1);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(50);keys=0;TICKS(2);assert(t->z==1090&&t->sandwalls&&t->y==0);printf("PASS C raised mossy rock blocks grounded movement\n");
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(11);keys=0;TICKS(18);assert(t->z==1160&&t->y==-65&&t->sandrocks==1&&(t->sandmask&4));printf("PASS C jump lands on rock and contacts second route gold object\n");
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(14);keys=0;TICKS(2);assert(t->z==1300&&t->y==-65);
  keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(24);keys=0;TICKS(9);assert(t->z==1540&&t->y==-6);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(62);keys=0;TICKS(2);assert(t->z==2160&&t->sandplant&&t->dayhp==5);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(130);keys=0;TICKS(3);assert(t->z==3460&&t->sandlate);SP_SHOT("clearing");
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(60);keys=0;TICKS(2);assert(t->z==3890&&t->y==0);SP_SHOT("edge");
  keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(14);keys=0;TICKS(18);assert(t->z>=3980&&t->z<=4000&&t->y==-82&&t->sandlatelands==1);SP_SHOT("top");
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(20);keys=0;TICKS(2);assert(t->z==4100);
  keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(20);keys=0;TICKS(18);assert(t->z==4300&&t->y==0);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(34);keys=0;TICKS(2);assert(t->x==340&&t->sandlamp&&t->dayhp==5);SP_SHOT("lamp");
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);SP_SHOT("lamp-close");EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);
  for(int zoom=0;zoom<2;zoom++){
   unsigned peak=0;for(int k=1;k<=128;k++){keys=1u<<RETRO_DEVICE_ID_JOYPAD_R;TICKS(1);if(t->packetbytes>peak)peak=t->packetbytes;printf("SANDLIGHTPACKET %d %d frame %u bytes %u drop %u\n",zoom,k,t->frames,t->packetbytes,t->packetdrops);if(k%16==0){char tag[24];snprintf(tag,sizeof tag,"orbit-%d-%d",zoom,k/16);SP_SHOT(tag);}}
   keys=0;TICKS(2);assert(t->yaw==0&&t->dayhp==5&&t->z==4300&&t->x==340);printf("SANDLIGHTPACKETSUMMARY %d peak %u overflow %u\n",zoom,peak,t->overflow);
   EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);
  }
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_LEFT;TICKS(120);keys=0;TICKS(3);assert(t->x==-690&&t->sandpale&&t->sandfeet>10);SP_SHOT("wall");
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(69);keys=0;TICKS(2);assert(t->x==0);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(70);keys=0;TICKS(2);assert(t->z==4950&&t->y==0);SP_SHOT("shelf-approach");
  keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(15);keys=0;TICKS(18);assert(t->z>=5050&&t->y==-75&&t->sandshelf&&t->sandlatelands>=2);SP_SHOT("shelf");
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(50);keys=0;TICKS(3);assert(t->z==5200&&t->scene==4&&!t->overflow&&t->dayhp==5);SP_SHOT("limit");
  unsigned ef=t->frames,maxpoly=0;for(int v=0;v<600;v++){retro_run();if(t->polys>maxpoly)maxpoly=t->polys;}
  printf("PASS SANDLIGHT 600 VBlanks updates %u max polygons %u overflow %u\n",t->frames-ef,maxpoly,t->overflow);
  assert(!t->overflow);retro_unload_game();retro_deinit();dlclose(h);return 0;
  #undef SP_SHOT
  #undef EA_TAP
 }

 if(argc>4&&!strcmp(argv[4],"firecorridor")){
  #define EA_TAP(mask) do{keys=(mask);TICKS(2);keys=0;TICKS(2);}while(0)
  #define FL_SHOT(tag) do{char file[96];snprintf(file,sizeof file,"build/firecorridor-%s.ppm",tag);shot(file);printf("FIRECORRIDOR %s frame %u root %d %d %d yaw %d heading %d zoom %u lands %u walls %u hp %u mask %u portal %u overflow %u polys %u\n",tag,t->frames,t->x,t->y,t->z,t->yaw,t->heading,t->zoom,t->firelands,t->firewalls,t->dayhp,t->firemask,t->fireportal,t->overflow,t->polys);}while(0)
  #define FL_BENCH(tag) do{unsigned ef=t->frames,maxpoly=0;for(int v=0;v<600;v++){retro_run();if(t->polys>maxpoly)maxpoly=t->polys;}printf("FIREBENCH %s 600 VBlanks updates %u max polygons %u overflow %u\n",tag,t->frames-ef,maxpoly,t->overflow);assert(!t->overflow);unsigned elapsed=t->frames-ef;assert(elapsed<=180);if(elapsed<180)TICKS(180-elapsed);}while(0)
  #define FL_ORBIT(label) do{for(int zm=0;zm<2;zm++){unsigned peak=0;for(int k=1;k<=128;k++){keys=1u<<RETRO_DEVICE_ID_JOYPAD_R;TICKS(1);if(t->packetbytes>peak)peak=t->packetbytes;printf("FIREPACKET %s %d %d frame %u bytes %u drop %u\n",label,zm,k,t->frames,t->packetbytes,t->packetdrops);if(k%16==0){char tag[48];snprintf(tag,sizeof tag,"%s-orbit-%d-%d",label,zm,k/16);FL_SHOT(tag);}}keys=0;TICKS(2);assert(t->yaw==0&&!t->overflow);printf("FIREPACKETSUMMARY %s %d peak %u overflow %u\n",label,zm,peak,t->overflow);EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);}}while(0)
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_B);assert(t->menustate==2);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  for(int j=0;j<5;j++)EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_LEFT);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_LEFT);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  assert(t->menusub==6&&t->menulevel==3&&t->menuarea==5&&t->menurow==3);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  unsigned eb=40;while(t->menuarea!=9&&eb--){EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT);}
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_DOWN);assert(t->menuarea==9&&t->menusub==6&&t->menulevel==3);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(2);keys=0;TICKS(3);assert(t->scene==7&&!t->menustate&&t->dayhp==5&&t->z==0);FL_SHOT("entry");FL_BENCH("entry");FL_ORBIT("entry");printf("PASS C selector 6/1/9 opens distinct warm inner corridor\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(48);keys=0;TICKS(2);assert(t->z==480&&t->firering&&t->dayhp==5);FL_SHOT("rings");printf("PASS C red concentric pad reached from opening\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_LEFT;TICKS(18);keys=0;TICKS(2);assert(t->x==-180);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(20);keys=0;TICKS(2);assert(t->z==680&&(t->firemask&1)&&t->fireflash&&t->dayhp==5);FL_SHOT("gold");printf("PASS C first local gold object and spark, HP retained\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(18);keys=0;TICKS(2);assert(t->x==0);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(22);keys=0;TICKS(2);assert(t->z==900&&(t->firemask&2));FL_SHOT("yellow");printf("PASS C yellow side opening and second local gold contact\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(37);keys=0;TICKS(2);assert(t->z==1270&&t->fireroom&&t->dayhp==5);FL_SHOT("room");printf("PASS C red chamber approached through dark inner route\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(4);keys=0;TICKS(3);assert(t->z==1310&&t->dayhp==4&&t->firedamage&&t->daydamage==1);FL_SHOT("damage");printf("PASS C observed 5/5 to 4/5 sequence with provisional local trigger\n");
 TICKS(65);assert(t->dayhp==4&&t->daydamage==1&&!t->dayinvuln);FL_SHOT("health4");FL_BENCH("red");FL_ORBIT("red");printf("PASS C no repeated damage after provisional one-time contact\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(16);keys=0;TICKS(2);assert(t->x==160);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(30);keys=0;TICKS(2);assert(t->z==1500&&t->y==0&&t->firewalls);FL_SHOT("shelf-edge");printf("PASS C purple raised shelf blocks grounded walk\n");
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(20);keys=0;TICKS(18);assert(t->z>=1640&&t->y==-85&&t->fireshelf&&t->firelands==1&&(t->firemask&8)&&t->dayhp==4);FL_SHOT("shelf");printf("PASS C jump lands on violet shelf and gold sparkle\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(40);keys=0;TICKS(2);assert(t->z==1790&&t->y==-85);
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(29);keys=0;TICKS(5);assert(t->z==2080&&t->y==0&&t->dayhp==4&&!t->overflow);FL_SHOT("old-limit");printf("PASS C previous boundary reaches later dark interior\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(17);keys=0;TICKS(2);assert(t->z==2250&&t->firelate&&t->dayhp==3&&t->firelatedamage==1&&t->firepuff&&t->daydamage==2);FL_SHOT("late-puff");printf("PASS C pale puff and observed 4/5 to 3/5 sequence\n");
 TICKS(44);assert(t->dayhp==3&&!t->firepuff&&!t->dayinvuln);FL_SHOT("late-health3");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_LEFT;TICKS(16);keys=0;TICKS(2);assert(t->x==0);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(25);keys=0;TICKS(2);assert(t->z==2500&&t->dayhp==0&&t->firelatedamage==3&&t->daydamage==5);FL_SHOT("late-zero");printf("PASS C observed 3/5 to 0/5 remains in playable scene\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(28);keys=0;TICKS(2);assert(t->z==2780&&t->dayhp==0&&t->firezeromoves>=28&&(t->firemask&32));FL_SHOT("late-move-zero");printf("PASS C continued movement and gold contact at zero HUD, no inferred end\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(25);keys=0;TICKS(2);assert(t->x==250&&t->fireleaf&&t->dayhp==0);FL_SHOT("late-leaf");printf("PASS C green leaf form approached without invented reward or attack\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_LEFT;TICKS(45);keys=0;TICKS(2);assert(t->x==-200);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(45);keys=0;TICKS(2);assert((t->z==3080||t->z==3000)&&t->y==0);
 int wedge_extra=(3080-t->z)/10;keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(16+wedge_extra);keys=0;TICKS(18-wedge_extra);assert(t->z>=3190&&t->y==-80&&t->firelateshelf&&t->firezerojumps==1&&t->dayhp==0);FL_SHOT("late-wedge");printf("PASS C jump at 0/5 lands on local triangular purple ledge\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(20);keys=0;TICKS(2);assert(t->z==3310&&t->y==-80);
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(24);keys=0;TICKS(15);assert(t->z==3550&&t->y==0&&t->firelatering&&t->dayhp==0);FL_SHOT("late-rings");FL_BENCH("late");printf("PASS C later red concentric pad and hanging forms reachable at 0/5\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(33);keys=0;TICKS(3);assert(t->z==3880&&t->dayhp==0&&!t->overflow);FL_SHOT("old-late-limit");printf("PASS C narrow continuation from previous local boundary\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(33);keys=0;TICKS(3);assert(t->z==4210&&t->dayhp==1&&t->firerecover&&t->daydamage==5);FL_SHOT("final-health1");printf("PASS C observed zero to one HUD recovery with provisional trigger\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(55);keys=0;TICKS(3);assert(t->z==4660&&t->dayhp==1);FL_SHOT("final-cluster");printf("PASS C overhead violet cluster and local narrow passage boundary\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_DOWN;TICKS(111);keys=0;TICKS(2);assert(t->z==3550&&t->firereturnring&&t->firepuff&&t->dayhp==1);FL_SHOT("final-ring-return");printf("PASS C return to concentric pad and pale puff, HP retained\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(115);keys=0;TICKS(3);assert(t->x==950&&t->firebranch&&!t->fireportal&&t->dayhp==1);FL_SHOT("final-yellow");printf("PASS C lateral route to bright yellow polygon\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(15);keys=0;TICKS(2);assert(t->x==1100&&t->fireportal==1&&t->dayhp==1);FL_SHOT("final-enter");printf("PASS C bright opening reached; no original destination asserted\n");
 TICKS(20);assert(t->fireportal==2&&!t->polys&&t->dayhp==1);FL_SHOT("final-black");printf("PASS C black transition consistent with recording\n");
 TICKS(90);assert(t->fireportal==3&&t->firereturns==1&&!t->x&&!t->z&&t->dayhp==1&&t->scene==7);FL_SHOT("final-return");printf("PASS C local replay of observed interior return retaining 1/5; skipped unverified exterior\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(48);keys=0;TICKS(3);assert(t->z==480&&t->dayhp==0&&t->firereturnhit&&t->daydamage==6&&t->scene==7&&!t->overflow);FL_SHOT("limit");printf("PASS C observed 1/5 to 0/5 reaction after return, no invented ending\n");
 assert(!t->overflow);printf("PASS FIRECORRIDOR actual area route and two orbit groups\n");retro_unload_game();retro_deinit();dlclose(h);return 0;
  #undef FL_ORBIT
  #undef FL_BENCH
  #undef FL_SHOT
  #undef EA_TAP
 }

 if(argc>4&&!strcmp(argv[4],"fireboundary")){
  #define EA_TAP(mask) do{keys=(mask);TICKS(2);keys=0;TICKS(2);}while(0)
  #define FL_SHOT(tag) do{char file[96];snprintf(file,sizeof file,"build/fireboundary-%s.ppm",tag);shot(file);printf("FIREBOUNDARY %s frame %u root %d %d %d yaw %d heading %d zoom %u lands %u walls %u hp %u mask %u portal %u overflow %u polys %u\n",tag,t->frames,t->x,t->y,t->z,t->yaw,t->heading,t->zoom,t->firelands,t->firewalls,t->dayhp,t->firemask,t->fireportal,t->overflow,t->polys);}while(0)
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_B);assert(t->menustate==2);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  for(int j=0;j<5;j++)EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_LEFT);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_LEFT);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  assert(t->menusub==6&&t->menulevel==3&&t->menuarea==5&&t->menurow==3);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  unsigned eb=40;while(t->menuarea!=9&&eb--){EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT);}
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_DOWN);assert(t->menuarea==9&&t->menusub==6&&t->menulevel==3);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(2);keys=0;TICKS(3);assert(t->scene==7&&!t->menustate&&t->dayhp==5&&t->z==0);FL_SHOT("entry");printf("PASS C selector 6/1/9 opens distinct warm inner corridor\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(48);keys=0;TICKS(2);assert(t->z==480&&t->firering&&t->dayhp==5);FL_SHOT("rings");printf("PASS C red concentric pad reached from opening\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(13);keys=0;TICKS(2);assert(t->z==610);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(45);keys=0;TICKS(2);assert(t->x==330&&t->z==610&&t->y==0&&t->dayhp==5);FL_SHOT("early-edge");
 EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);FL_SHOT("early-edge-close");EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_LEFT;TICKS(33);keys=0;TICKS(2);assert(t->x==0);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_DOWN;TICKS(13);keys=0;TICKS(2);assert(t->z==480);

 keys=1u<<RETRO_DEVICE_ID_JOYPAD_LEFT;TICKS(18);keys=0;TICKS(2);assert(t->x==-180);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(20);keys=0;TICKS(2);assert(t->z==680&&(t->firemask&1)&&t->fireflash&&t->dayhp==5);FL_SHOT("gold");printf("PASS C first local gold object and spark, HP retained\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(18);keys=0;TICKS(2);assert(t->x==0);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(22);keys=0;TICKS(2);assert(t->z==900&&(t->firemask&2));FL_SHOT("yellow");printf("PASS C yellow side opening and second local gold contact\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(37);keys=0;TICKS(2);assert(t->z==1270&&t->fireroom&&t->dayhp==5);FL_SHOT("room");printf("PASS C red chamber approached through dark inner route\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(4);keys=0;TICKS(3);assert(t->z==1310&&t->dayhp==4&&t->firedamage&&t->daydamage==1);FL_SHOT("damage");printf("PASS C observed 5/5 to 4/5 sequence with provisional local trigger\n");
 TICKS(65);assert(t->dayhp==4&&t->daydamage==1&&!t->dayinvuln);FL_SHOT("health4");printf("PASS C no repeated damage after provisional one-time contact\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(16);keys=0;TICKS(2);assert(t->x==160);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(30);keys=0;TICKS(2);assert(t->z==1500&&t->y==0&&t->firewalls);FL_SHOT("shelf-edge");printf("PASS C purple raised shelf blocks grounded walk\n");
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(20);keys=0;TICKS(18);assert(t->z>=1640&&t->y==-85&&t->fireshelf&&t->firelands==1&&(t->firemask&8)&&t->dayhp==4);FL_SHOT("shelf");printf("PASS C jump lands on violet shelf and gold sparkle\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(40);keys=0;TICKS(2);assert(t->z==1790&&t->y==-85);
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(29);keys=0;TICKS(5);assert(t->z==2080&&t->y==0&&t->dayhp==4&&!t->overflow);FL_SHOT("old-limit");printf("PASS C previous boundary reaches later dark interior\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(17);keys=0;TICKS(2);assert(t->z==2250&&t->firelate&&t->dayhp==3&&t->firelatedamage==1&&t->firepuff&&t->daydamage==2);FL_SHOT("late-puff");printf("PASS C pale puff and observed 4/5 to 3/5 sequence\n");
 TICKS(44);assert(t->dayhp==3&&!t->firepuff&&!t->dayinvuln);FL_SHOT("late-health3");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_LEFT;TICKS(16);keys=0;TICKS(2);assert(t->x==0);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(25);keys=0;TICKS(2);assert(t->z==2500&&t->dayhp==0&&t->firelatedamage==3&&t->daydamage==5);FL_SHOT("late-zero");printf("PASS C observed 3/5 to 0/5 remains in playable scene\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(28);keys=0;TICKS(2);assert(t->z==2780&&t->dayhp==0&&t->firezeromoves>=28&&(t->firemask&32));FL_SHOT("late-move-zero");printf("PASS C continued movement and gold contact at zero HUD, no inferred end\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(25);keys=0;TICKS(2);assert(t->x==250&&t->fireleaf&&t->dayhp==0);FL_SHOT("late-leaf");printf("PASS C green leaf form approached without invented reward or attack\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_LEFT;TICKS(45);keys=0;TICKS(2);assert(t->x==-200);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(45);keys=0;TICKS(2);assert((t->z==3080||t->z==3000)&&t->y==0);
 int wedge_extra=(3080-t->z)/10;keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(16+wedge_extra);keys=0;TICKS(18-wedge_extra);assert(t->z>=3190&&t->y==-80&&t->firelateshelf&&t->firezerojumps==1&&t->dayhp==0);FL_SHOT("late-wedge");printf("PASS C jump at 0/5 lands on local triangular purple ledge\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(20);keys=0;TICKS(2);assert(t->z==3310&&t->y==-80);
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(24);keys=0;TICKS(15);assert(t->z==3550&&t->y==0&&t->firelatering&&t->dayhp==0);FL_SHOT("late-rings");printf("PASS C later red concentric pad and hanging forms reachable at 0/5\n");

 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(31);keys=0;TICKS(2);assert(t->z==3860&&t->x==-200);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(70);keys=0;TICKS(2);assert(t->x==500&&t->z==3860&&t->y==0&&t->dayhp==0);FL_SHOT("late-support");
 EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);FL_SHOT("late-support-close");EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(10);keys=0;TICKS(2);assert(t->x==520&&t->z==3860);FL_SHOT("late-edge");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(5);keys=0;TICKS(2);assert(t->z==3870&&t->x==520&&t->y==0);FL_SHOT("narrow-block");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_LEFT;TICKS(15);keys=0;TICKS(2);assert(t->x==370);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(1);keys=0;TICKS(2);assert(t->z==3880&&t->x==370&&t->y==0);FL_SHOT("narrow-enter");
 assert(!t->overflow);printf("PASS FIREBOUNDARY two actual side routes and unchanged collisions\n");retro_unload_game();retro_deinit();dlclose(h);return 0;
 #undef FL_SHOT
 #undef EA_TAP
 }

 if(argc>4&&!strcmp(argv[4],"fireleaf")){
  #define EA_TAP(mask) do{keys=(mask);TICKS(2);keys=0;TICKS(2);}while(0)
  #define FL_SHOT(tag) do{char file[96];snprintf(file,sizeof file,"build/fireleaf-%s.ppm",tag);shot(file);printf("FIRELEAF %s frame %u root %d %d %d yaw %d heading %d zoom %u lands %u walls %u hp %u mask %u portal %u overflow %u polys %u\n",tag,t->frames,t->x,t->y,t->z,t->yaw,t->heading,t->zoom,t->firelands,t->firewalls,t->dayhp,t->firemask,t->fireportal,t->overflow,t->polys);}while(0)
  #define FL_BENCH(tag) do{unsigned ef=t->frames,maxpoly=0;for(int v=0;v<600;v++){retro_run();if(t->polys>maxpoly)maxpoly=t->polys;}printf("FIRELEAFBENCH %s 600 VBlanks updates %u max polygons %u overflow %u\n",tag,t->frames-ef,maxpoly,t->overflow);assert(!t->overflow);unsigned elapsed=t->frames-ef;assert(elapsed<=180);if(elapsed<180)TICKS(180-elapsed);}while(0)
  #define FL_ORBIT(label) do{for(int zm=0;zm<2;zm++){unsigned peak=0;for(int k=1;k<=128;k++){keys=1u<<RETRO_DEVICE_ID_JOYPAD_R;TICKS(1);if(t->packetbytes>peak)peak=t->packetbytes;printf("FIRELEAFPACKET %s %d %d frame %u bytes %u drop %u\n",label,zm,k,t->frames,t->packetbytes,t->packetdrops);if(k%16==0){char tag[48];snprintf(tag,sizeof tag,"%s-orbit-%d-%d",label,zm,k/16);FL_SHOT(tag);}}keys=0;TICKS(2);assert(t->yaw==0&&!t->overflow);printf("FIRELEAFPACKETSUMMARY %s %d peak %u overflow %u\n",label,zm,peak,t->overflow);EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);}}while(0)
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_B);assert(t->menustate==2);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  for(int j=0;j<5;j++)EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_LEFT);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_LEFT);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  assert(t->menusub==6&&t->menulevel==3&&t->menuarea==5&&t->menurow==3);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  unsigned eb=40;while(t->menuarea!=9&&eb--){EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT);}
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_DOWN);assert(t->menuarea==9&&t->menusub==6&&t->menulevel==3);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(2);keys=0;TICKS(3);assert(t->scene==7&&!t->menustate&&t->dayhp==5&&t->z==0);FL_SHOT("entry");printf("PASS C selector 6/1/9 opens distinct warm inner corridor\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(48);keys=0;TICKS(2);assert(t->z==480&&t->firering&&t->dayhp==5);FL_SHOT("rings");printf("PASS C red concentric pad reached from opening\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_LEFT;TICKS(18);keys=0;TICKS(2);assert(t->x==-180);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(20);keys=0;TICKS(2);assert(t->z==680&&(t->firemask&1)&&t->fireflash&&t->dayhp==5);FL_SHOT("gold");printf("PASS C first local gold object and spark, HP retained\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(18);keys=0;TICKS(2);assert(t->x==0);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(22);keys=0;TICKS(2);assert(t->z==900&&(t->firemask&2));FL_SHOT("yellow");printf("PASS C yellow side opening and second local gold contact\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(37);keys=0;TICKS(2);assert(t->z==1270&&t->fireroom&&t->dayhp==5);FL_SHOT("room");printf("PASS C red chamber approached through dark inner route\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(4);keys=0;TICKS(3);assert(t->z==1310&&t->dayhp==4&&t->firedamage&&t->daydamage==1);FL_SHOT("damage");printf("PASS C observed 5/5 to 4/5 sequence with provisional local trigger\n");
 TICKS(65);assert(t->dayhp==4&&t->daydamage==1&&!t->dayinvuln);FL_SHOT("health4");printf("PASS C no repeated damage after provisional one-time contact\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(16);keys=0;TICKS(2);assert(t->x==160);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(30);keys=0;TICKS(2);assert(t->z==1500&&t->y==0&&t->firewalls);FL_SHOT("shelf-edge");printf("PASS C purple raised shelf blocks grounded walk\n");
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(20);keys=0;TICKS(18);assert(t->z>=1640&&t->y==-85&&t->fireshelf&&t->firelands==1&&(t->firemask&8)&&t->dayhp==4);FL_SHOT("shelf");printf("PASS C jump lands on violet shelf and gold sparkle\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(40);keys=0;TICKS(2);assert(t->z==1790&&t->y==-85);
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(29);keys=0;TICKS(5);assert(t->z==2080&&t->y==0&&t->dayhp==4&&!t->overflow);FL_SHOT("old-limit");printf("PASS C previous boundary reaches later dark interior\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(17);keys=0;TICKS(2);assert(t->z==2250&&t->firelate&&t->dayhp==3&&t->firelatedamage==1&&t->firepuff&&t->daydamage==2);FL_SHOT("late-puff");printf("PASS C pale puff and observed 4/5 to 3/5 sequence\n");
 TICKS(44);assert(t->dayhp==3&&!t->firepuff&&!t->dayinvuln);FL_SHOT("late-health3");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_LEFT;TICKS(16);keys=0;TICKS(2);assert(t->x==0);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(25);keys=0;TICKS(2);assert(t->z==2500&&t->dayhp==0&&t->firelatedamage==3&&t->daydamage==5);FL_SHOT("late-zero");printf("PASS C observed 3/5 to 0/5 remains in playable scene\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(28);keys=0;TICKS(2);assert(t->z==2780&&t->dayhp==0&&t->firezeromoves>=28&&(t->firemask&32));FL_SHOT("late-move-zero");printf("PASS C continued movement and gold contact at zero HUD, no inferred end\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(25);keys=0;TICKS(2);assert(t->x==250&&t->fireleaf&&t->dayhp==0);FL_SHOT("late-leaf");printf("PASS C green leaf form approached without invented reward or attack\n");
 FL_BENCH("leaf");FL_ORBIT("leaf");
 assert(t->x==250&&t->z==2780&&t->dayhp==0&&!t->overflow);
 printf("PASS FIRELEAF actual approach and normal/close orbit\n");retro_unload_game();retro_deinit();dlclose(h);return 0;
 #undef FL_ORBIT
 #undef FL_BENCH
 #undef FL_SHOT
 #undef EA_TAP
 }

 if(argc>4&&!strcmp(argv[4],"fireoverhead")){
  #define EA_TAP(mask) do{keys=(mask);TICKS(2);keys=0;TICKS(2);}while(0)
  #define FL_SHOT(tag) do{char file[96];snprintf(file,sizeof file,"build/fireoverhead-%s.ppm",tag);shot(file);printf("FIREOVERHEAD %s frame %u root %d %d %d yaw %d heading %d zoom %u lands %u walls %u hp %u mask %u portal %u overflow %u polys %u\n",tag,t->frames,t->x,t->y,t->z,t->yaw,t->heading,t->zoom,t->firelands,t->firewalls,t->dayhp,t->firemask,t->fireportal,t->overflow,t->polys);}while(0)
  #define FL_BENCH(tag) do{unsigned ef=t->frames,maxpoly=0;for(int v=0;v<600;v++){retro_run();if(t->polys>maxpoly)maxpoly=t->polys;}printf("FIREOVERHEADBENCH %s 600 VBlanks updates %u max polygons %u overflow %u\n",tag,t->frames-ef,maxpoly,t->overflow);assert(!t->overflow);unsigned elapsed=t->frames-ef;assert(elapsed<=180);if(elapsed<180)TICKS(180-elapsed);}while(0)
  #define FL_ORBIT(label) do{for(int zm=0;zm<2;zm++){unsigned peak=0;for(int k=1;k<=128;k++){keys=1u<<RETRO_DEVICE_ID_JOYPAD_R;TICKS(1);if(t->packetbytes>peak)peak=t->packetbytes;printf("FIREOVERHEADPACKET %s %d %d frame %u bytes %u drop %u\n",label,zm,k,t->frames,t->packetbytes,t->packetdrops);if(k%16==0){char tag[48];snprintf(tag,sizeof tag,"%s-orbit-%d-%d",label,zm,k/16);FL_SHOT(tag);}}keys=0;TICKS(2);assert(t->yaw==0&&!t->overflow);printf("FIREOVERHEADPACKETSUMMARY %s %d peak %u overflow %u\n",label,zm,peak,t->overflow);EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT);}}while(0)
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_B);assert(t->menustate==2);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  for(int j=0;j<5;j++)EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_LEFT);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_LEFT);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  assert(t->menusub==6&&t->menulevel==3&&t->menuarea==5&&t->menurow==3);
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  unsigned eb=40;while(t->menuarea!=9&&eb--){EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT);}
  EA_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_DOWN);assert(t->menuarea==9&&t->menusub==6&&t->menulevel==3);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(2);keys=0;TICKS(3);assert(t->scene==7&&!t->menustate&&t->dayhp==5&&t->z==0);FL_SHOT("entry");printf("PASS C selector 6/1/9 opens distinct warm inner corridor\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(48);keys=0;TICKS(2);assert(t->z==480&&t->firering&&t->dayhp==5);FL_SHOT("rings");printf("PASS C red concentric pad reached from opening\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_LEFT;TICKS(18);keys=0;TICKS(2);assert(t->x==-180);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(20);keys=0;TICKS(2);assert(t->z==680&&(t->firemask&1)&&t->fireflash&&t->dayhp==5);FL_SHOT("gold");printf("PASS C first local gold object and spark, HP retained\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(18);keys=0;TICKS(2);assert(t->x==0);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(22);keys=0;TICKS(2);assert(t->z==900&&(t->firemask&2));FL_SHOT("yellow");printf("PASS C yellow side opening and second local gold contact\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(37);keys=0;TICKS(2);assert(t->z==1270&&t->fireroom&&t->dayhp==5);FL_SHOT("room");printf("PASS C red chamber approached through dark inner route\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(4);keys=0;TICKS(3);assert(t->z==1310&&t->dayhp==4&&t->firedamage&&t->daydamage==1);FL_SHOT("damage");printf("PASS C observed 5/5 to 4/5 sequence with provisional local trigger\n");
 TICKS(65);assert(t->dayhp==4&&t->daydamage==1&&!t->dayinvuln);FL_SHOT("health4");printf("PASS C no repeated damage after provisional one-time contact\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(16);keys=0;TICKS(2);assert(t->x==160);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(30);keys=0;TICKS(2);assert(t->z==1500&&t->y==0&&t->firewalls);FL_SHOT("shelf-edge");printf("PASS C purple raised shelf blocks grounded walk\n");
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(20);keys=0;TICKS(18);assert(t->z>=1640&&t->y==-85&&t->fireshelf&&t->firelands==1&&(t->firemask&8)&&t->dayhp==4);FL_SHOT("shelf");printf("PASS C jump lands on violet shelf and gold sparkle\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(40);keys=0;TICKS(2);assert(t->z==1790&&t->y==-85);
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(29);keys=0;TICKS(5);assert(t->z==2080&&t->y==0&&t->dayhp==4&&!t->overflow);FL_SHOT("old-limit");printf("PASS C previous boundary reaches later dark interior\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(17);keys=0;TICKS(2);assert(t->z==2250&&t->firelate&&t->dayhp==3&&t->firelatedamage==1&&t->firepuff&&t->daydamage==2);FL_SHOT("late-puff");printf("PASS C pale puff and observed 4/5 to 3/5 sequence\n");
 TICKS(44);assert(t->dayhp==3&&!t->firepuff&&!t->dayinvuln);FL_SHOT("late-health3");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_LEFT;TICKS(16);keys=0;TICKS(2);assert(t->x==0);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(25);keys=0;TICKS(2);assert(t->z==2500&&t->dayhp==0&&t->firelatedamage==3&&t->daydamage==5);FL_SHOT("late-zero");printf("PASS C observed 3/5 to 0/5 remains in playable scene\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(28);keys=0;TICKS(2);assert(t->z==2780&&t->dayhp==0&&t->firezeromoves>=28&&(t->firemask&32));FL_SHOT("late-move-zero");printf("PASS C continued movement and gold contact at zero HUD, no inferred end\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(25);keys=0;TICKS(2);assert(t->x==250&&t->fireleaf&&t->dayhp==0);FL_SHOT("late-leaf");printf("PASS C green leaf form approached without invented reward or attack\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_LEFT;TICKS(45);keys=0;TICKS(2);assert(t->x==-200);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(45);keys=0;TICKS(2);assert((t->z==3080||t->z==3000)&&t->y==0);
 int wedge_extra=(3080-t->z)/10;keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(16+wedge_extra);keys=0;TICKS(18-wedge_extra);assert(t->z>=3190&&t->y==-80&&t->firelateshelf&&t->firezerojumps==1&&t->dayhp==0);FL_SHOT("late-wedge");printf("PASS C jump at 0/5 lands on local triangular purple ledge\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(20);keys=0;TICKS(2);assert(t->z==3310&&t->y==-80);
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(24);keys=0;TICKS(15);assert(t->z==3550&&t->y==0&&t->firelatering&&t->dayhp==0);FL_SHOT("late-rings");printf("PASS C later red concentric pad and hanging forms reachable at 0/5\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(33);keys=0;TICKS(3);assert(t->z==3880&&t->dayhp==0&&!t->overflow);FL_SHOT("old-late-limit");printf("PASS C narrow continuation from previous local boundary\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(33);keys=0;TICKS(3);assert(t->z==4210&&t->dayhp==1&&t->firerecover&&t->daydamage==5);FL_SHOT("final-health1");printf("PASS C observed zero to one HUD recovery with provisional trigger\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(20);keys=0;TICKS(2);assert(t->x==0&&t->z==4210&&t->dayhp==1);FL_SHOT("center-entry");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(20);keys=0;TICKS(2);assert(t->z==4410&&t->x==0&&t->dayhp==1);FL_SHOT("cluster-near");
 FL_BENCH("cluster");FL_ORBIT("cluster");
 assert(t->x==0&&t->z==4410&&t->dayhp==1&&!t->overflow);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(25);keys=0;TICKS(3);assert(t->z==4660&&t->dayhp==1);FL_SHOT("cluster-limit");
 printf("PASS FIREOVERHEAD actual approach and normal/close orbit\n");retro_unload_game();retro_deinit();dlclose(h);return 0;
 #undef FL_ORBIT
 #undef FL_BENCH
 #undef FL_SHOT
 #undef EA_TAP
 }

 if(argc>4&&!strcmp(argv[4],"menuatlas")){
  // Real input to state submission, plus the next completed frame to
  // account for double buffering. Both counts are measured in VBlanks.
  printf("MATLAS boot %u VBlanks to trace10\n",n);
  #define MATLAS_TRANS(tag,mask,cond) do{unsigned b=0,v=0;keys=(mask);while(!(cond)&&b<600){retro_run();b++;}assert(cond);keys=0;unsigned goal=t->frames+1;while(t->frames<goal&&v<30){retro_run();v++;}assert(t->frames==goal&&!t->overflow);printf("MATLAS %s state %u VBlanks next %u state %u scene %u root %d %d %d\n",tag,b,v,t->menustate,t->scene,t->x,t->y,t->z);}while(0)
  #define MATLAS_TAP(mask) do{keys=(mask);TICKS(2);keys=0;TICKS(2);}while(0)
  #define MATLAS_VRAM(tag) do{if(argc>6){uint8_t*ram=retro_get_memory_data(RETRO_MEMORY_SYSTEM_RAM);unsigned a=strtoul(argv[5],0,16)&0x1fffff,b=strtoul(argv[6],0,16)&0x1fffff;assert(ram&&a+4<=retro_get_memory_size(RETRO_MEMORY_SYSTEM_RAM)&&b+4<=retro_get_memory_size(RETRO_MEMORY_SYSTEM_RAM));uint32_t vh,vc;memcpy(&vh,ram+a,4);memcpy(&vc,ram+b,4);printf("MATLAS VRAM %s %08x count %u\n",tag,vh,vc);}}while(0)
  #define MATLAS_TITLE(tag) do{unsigned budget=600;while(t->titleelapsed<120&&budget--)retro_run();TICKS(2);assert(t->menustate==1&&t->titlephase==0&&t->titlelabel==1);printf("MATLAS %s title elapsed %u route %u\n",tag,t->titleelapsed,t->titleroute);shot("build/matlas-" tag ".ppm");MATLAS_VRAM(tag);}while(0)
  MATLAS_TITLE("cold");
  MATLAS_TRANS("title-selector",1u<<RETRO_DEVICE_ID_JOYPAD_B,t->menustate==2);TICKS(2);shot("build/matlas-selector.ppm");
  MATLAS_TRANS("selector-unavailable",1u<<RETRO_DEVICE_ID_JOYPAD_B,t->menustate==3);TICKS(2);shot("build/matlas-unavailable.ppm");
  MATLAS_TRANS("unavailable-back",1u<<RETRO_DEVICE_ID_JOYPAD_A,t->menustate==2);
  MATLAS_TRANS("selector-A",1u<<RETRO_DEVICE_ID_JOYPAD_X,!t->menustate&&t->scene==1);TICKS(4);shot("build/matlas-A.ppm");
  MATLAS_TRANS("A-title",(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT)|(1u<<RETRO_DEVICE_ID_JOYPAD_START),t->menustate==1);
  MATLAS_TITLE("A-title");
  MATLAS_TRANS("title-selector2",1u<<RETRO_DEVICE_ID_JOYPAD_B,t->menustate==2);
  MATLAS_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  for(int j=0;j<5;j++)MATLAS_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT);
  MATLAS_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);MATLAS_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_LEFT);
  MATLAS_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);MATLAS_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_LEFT);
  MATLAS_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  assert(t->menusub==6&&t->menulevel==3&&t->menuarea==5&&t->menurow==3);shot("build/matlas-selector-day.ppm");
  MATLAS_TRANS("selector-day",1u<<RETRO_DEVICE_ID_JOYPAD_B,!t->menustate&&t->scene==3);TICKS(4);shot("build/matlas-day.ppm");
  MATLAS_TRANS("day-title",(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT)|(1u<<RETRO_DEVICE_ID_JOYPAD_START),t->menustate==1);
  MATLAS_TITLE("day-title");
  MATLAS_TRANS("title-selector3",1u<<RETRO_DEVICE_ID_JOYPAD_B,t->menustate==2);
  MATLAS_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_UP);
  for(int j=0;j<3;j++)MATLAS_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_LEFT);
  MATLAS_TAP(1u<<RETRO_DEVICE_ID_JOYPAD_DOWN);
  assert(t->menusub==6&&t->menulevel==3&&t->menuarea==2&&t->menurow==3);shot("build/matlas-selector-cat.ppm");
  MATLAS_TRANS("selector-cat",1u<<RETRO_DEVICE_ID_JOYPAD_B,!t->menustate&&t->scene==2);TICKS(4);shot("build/matlas-cat.ppm");
  MATLAS_TRANS("cat-title",(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT)|(1u<<RETRO_DEVICE_ID_JOYPAD_START),t->menustate==1);
  MATLAS_TITLE("cat-title");
  MATLAS_TRANS("continue",(1u<<RETRO_DEVICE_ID_JOYPAD_L)|(1u<<RETRO_DEVICE_ID_JOYPAD_R),t->menustate==4);TICKS(2);shot("build/matlas-continue.ppm");
  MATLAS_TRANS("continue-title",1u<<RETRO_DEVICE_ID_JOYPAD_B,t->menustate==1);
  MATLAS_TITLE("continue-title");
  MATLAS_TRANS("A-reentry",1u<<RETRO_DEVICE_ID_JOYPAD_X,!t->menustate&&t->scene==1);TICKS(4);shot("build/matlas-A-reentry.ppm");
  #undef MATLAS_TRANS
  #undef MATLAS_TAP
  #undef MATLAS_TITLE
  #undef MATLAS_VRAM
  retro_unload_game();retro_deinit();dlclose(h);return 0;
 }
 TICKS(8);assert(t->menustate==1&&t->titlephase==0&&t->titlelabel==1);shot("build/menu-title.ppm");
 // V2/C observed attract route: time in VBlanks, independent of render ticks.
 #define WAIT_TITLE(v) do {unsigned left=8000;while(t->titleelapsed<(v)&&left--)retro_run();assert(t->titleelapsed>=(v));} while(0)
 WAIT_TITLE(390);TICKS(2);assert(t->titlephase==0&&t->titleroute>=4);shot("build/title-pillar.ppm");
 WAIT_TITLE(660);TICKS(2);assert(t->titlephase==0&&t->titleroute>=7);shot("build/title-bridge.ppm");
 WAIT_TITLE(960);TICKS(2);assert(t->titlephase==0&&t->titleroute>=10);shot("build/title-ramp.ppm");
 WAIT_TITLE(1170);TICKS(2);assert(t->titlephase==0&&t->titleroute>=12);shot("build/title-moon.ppm");
 WAIT_TITLE(1380);TICKS(2);assert(t->titlephase==0&&t->titleroute>=14);shot("build/title-beam.ppm");
 printf("PASS V2 native title route traverses pillar, bridge, ramp, orb and beam\n");
 WAIT_TITLE(1440);TICKS(2);assert(t->titlephase==1&&!t->titlelabel&&t->polys==0);shot("build/title-black.ppm");
 WAIT_TITLE(1860);TICKS(2);assert(t->titlephase==2&&!t->titlelabel&&t->titleroute==0);shot("build/title-demo-off.ppm");
 WAIT_TITLE(1890);TICKS(2);assert(t->titlephase==2&&t->titlelabel==2);shot("build/menu-demo.ppm");
 WAIT_TITLE(1920);TICKS(2);assert(t->titlephase==2&&!t->titlelabel);shot("build/title-demo-off2.ppm");
 printf("PASS V2 24-second title phase and blinking upper demo label\n");
 WAIT_TITLE(3300);TICKS(2);assert(t->titlephase==3&&!t->titlelabel);
 unsigned wrap=1000;while(t->titlephase==3&&wrap--)retro_run();assert(t->titlephase==0&&t->titleelapsed<20&&t->titlelabel==1);printf("PASS V2 attract loops to New Game with no packet overflow\n");
 WAIT_TITLE(1890);TICKS(1);assert(t->titlephase==2&&t->titlelabel==2&&t->overflow==0);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(2);keys=0;TICKS(4);assert(t->menustate==2&&t->menurow==3&&t->menusub==1&&t->menuarea==0);shot("build/menu-selector.ppm");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(2);keys=0;TICKS(3);assert(t->menurow==2);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(2);keys=0;TICKS(3);assert(t->menuarea==1);shot("build/menu-area.ppm");
 for(int n=2;n<=16;n++){keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(1);keys=0;TICKS(1);assert(t->menuarea==(unsigned)(n%16));}
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(1);keys=0;TICKS(2);assert(t->menuarea==1);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(1);keys=0;TICKS(1);assert(t->menurow==1);
 for(int n=1;n<=4;n++){keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(1);keys=0;TICKS(1);assert(t->menulevel==(unsigned)(n%4));}
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(1);keys=0;TICKS(1);assert(t->menurow==0);
 for(int n=1;n<=6;n++){keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(1);keys=0;TICKS(1);assert(t->menusub==(unsigned)(n%6+1));}
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(1);keys=0;TICKS(1);assert(t->menurow==3);
 printf("PASS C selector shows 6 observed subcontinent values, 4 type/level examples, 16 area values\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(2);keys=0;TICKS(3);assert(t->menustate==3);shot("build/menu-unavailable.ppm");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(2);keys=0;TICKS(3);assert(t->menustate==2);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_A;TICKS(2);keys=0;TICKS(3);assert(t->menustate==1);
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_L)|(1u<<RETRO_DEVICE_ID_JOYPAD_R);TICKS(2);keys=0;TICKS(3);assert(t->menustate==4);shot("build/menu-continue.ppm");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(2);keys=0;TICKS(3);assert(t->menuchoice==1);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(2);keys=0;TICKS(3);assert(t->menustate==1);
 printf("PASS C title attract, selector row and observed code, unavailable guard, Continue preview\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_X;TICKS(2);keys=0;TICKS(4);assert(t->menustate==0&&t->scene==1);shot("build/forest-initial.ppm");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_X;TICKS(2);keys=0;TICKS(4);assert(!t->scene&&t->z==240);
 TICKS(30);shot("build/calibration-initial.ppm");
 int initialz=t->z;keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(40);keys=0;TICKS(8);
 printf("move z %d -> %d pad=%x frames %u polys %u\n",initialz,t->z,t->pad,t->frames,t->polys);
 assert(t->z>initialz+400&&t->z<initialz+470);shot("build/calibration-move.ppm");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(3);keys=0;TICKS(8);
 printf("jump y %d jumps %u vy %d\n",t->y,t->jumps,t->vy);assert(t->jumps==1&&t->y<0);shot("build/calibration-jump.ppm");
 TICKS(35);assert(t->y==0&&t->landings);keys=1u<<RETRO_DEVICE_ID_JOYPAD_R;TICKS(30);keys=0;TICKS(4);
 assert(t->yaw>0&&t->overflow==0);shot("build/calibration-camera.ppm");printf("PASS jump/landing and orbit yaw %d, frames %u, overflow %u\n",t->yaw,t->frames,t->overflow);
 // Reset, drive into the calibration obstacle, and verify collision.
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_START;TICKS(2);keys=0;TICKS(3);assert(t->x==0&&t->z==240&&t->yaw==0);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(40);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(29);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(35);keys=0;TICKS(4);
 assert(t->collisions>0&&t->z<=800&&t->z>=780);shot("build/calibration-collision.ppm");printf("PASS obstacle collision x %d z %d blocked %u ticks\n",t->x,t->z,t->collisions);
 unsigned f0=t->frames,maxpoly=t->polys;for(int i=0;i<600;i++){retro_run();if(t->polys>maxpoly)maxpoly=t->polys;}
 assert(t->frames>=f0+240&&t->overflow==0);printf("PASS 600 emulated VBlanks, game ticks %u max polygons %u, packet overflow %u\n",t->frames-f0,maxpoly,t->overflow);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_START;TICKS(2);keys=0;TICKS(4);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_SELECT;TICKS(2);keys=0;TICKS(6);shot("build/model-rear.ppm");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_R;TICKS(32);keys=0;TICKS(6);shot("build/model-side.ppm");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_R;TICKS(32);keys=0;TICKS(6);shot("build/model-front.ppm");
 assert(t->overflow==0);printf("PASS zoom and 3 model angles, yaw %d\n",t->yaw);

 keys=1u<<RETRO_DEVICE_ID_JOYPAD_X;TICKS(2);keys=0;TICKS(4);assert(t->scene==1&&t->z==-115);
 // Reproduce held-out camera angle; actor moved by normal inputs (not RAM writes).
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(14);keys=0;TICKS(2);
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT);TICKS(17);keys=0;TICKS(2);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_R2;TICKS(6);shot("build/forest-heldout.ppm");keys=0;TICKS(3);
 printf("PASS held-out camera view at player x%d z%d\n",t->x,t->z);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_START;TICKS(2);keys=0;TICKS(3);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(37);keys=0;TICKS(3);
 assert(t->z>240);shot("build/forest-path.ppm");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(65);keys=0;TICKS(3);
 assert(t->collisions>0&&t->x<450);shot("build/forest-trunk.ppm");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_R;TICKS(16);keys=0;TICKS(5);shot("build/forest-turned.ppm");
 assert(t->clipped>0&&t->overflow==0);printf("PASS forest close-trunk approach and turn, x%d z%d clip events%u polys%u overflow%u\n",t->x,t->z,t->clipped,t->polys,t->overflow);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_START;TICKS(2);keys=0;TICKS(3);assert(t->scene==1&&t->z==-115);
 f0=t->frames;maxpoly=t->polys;for(int i=0;i<600;i++){retro_run();if(t->polys>maxpoly)maxpoly=t->polys;}
 assert(t->frames>=f0+100&&t->overflow==0);printf("PASS forest stability 600 VBlanks, updates %u max polygons%u overflow%u\n",t->frames-f0,maxpoly,t->overflow);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(111);keys=0;TICKS(3);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(91);keys=0;TICKS(4);
 printf("warning approach x%d z%d flag%u\n",t->x,t->z,t->warning);assert(t->warning);
 shot("build/forest-warning.ppm");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(50);keys=0;TICKS(4);
 assert(t->z<1380&&t->z>=1300&&t->warning&&t->overflow==0);printf("PASS striped barrier collision and warning at x%d z%d\n",t->x,t->z);

 // B-specific controls explicitly documented by tutorial; mode separate from A geometry.
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_START;TICKS(2);keys=0;TICKS(3);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_L2;TICKS(2);keys=0;TICKS(3);assert(t->bmode);
 unsigned basejump=t->jumps,base2=t->doublejumps;
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(1);keys=0;TICKS(1);keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(1);keys=0;TICKS(2);keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(1);keys=0;TICKS(9);shot("build/b-doublejump.ppm");TICKS(40);
 unsigned fast=t->peak;assert(t->y==0&&t->jumps==basejump+1&&t->doublejumps==base2+1);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(1);keys=0;TICKS(9);keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(1);keys=0;TICKS(40);
 unsigned late=t->peak;assert(t->y==0&&t->doublejumps==base2+2&&fast>late);printf("PASS B double jump: quick tap peak %u, late tap peak %u\n",fast,late);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_L;TICKS(1);keys=0;TICKS(4);assert(t->yaw==t->heading);printf("PASS B L1 camera behind heading %d\n",t->heading);
 int yaw0=t->yaw;
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_R2)|(1u<<RETRO_DEVICE_ID_JOYPAD_Y);TICKS(8);keys=0;TICKS(3);assert(t->yaw!=yaw0);
 int yaw1=t->yaw;keys=(1u<<RETRO_DEVICE_ID_JOYPAD_R2)|(1u<<RETRO_DEVICE_ID_JOYPAD_A);TICKS(8);keys=0;TICKS(3);assert(t->yaw==yaw0&&t->yaw!=yaw1);
 unsigned z0=t->zoom;keys=(1u<<RETRO_DEVICE_ID_JOYPAD_R2)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(2);keys=0;TICKS(3);assert(t->zoom!=z0&&t->jumps==basejump+2);
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_R2)|(1u<<RETRO_DEVICE_ID_JOYPAD_X);TICKS(2);assert(t->look&&t->scene==1);
 int x0=t->x,zz0=t->z;keys=(1u<<RETRO_DEVICE_ID_JOYPAD_R2)|(1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT);TICKS(6);keys=0;TICKS(3);assert(t->x==x0&&t->z==zz0&&t->yaw!=yaw0);
 printf("PASS B R2 modifier: square/circle orbit, X distance, triangle lookaround\n");
 unsigned k0=t->kicks;keys=1u<<RETRO_DEVICE_ID_JOYPAD_Y;TICKS(2);keys=0;TICKS(4);assert(t->kicks==k0+1);shot("build/b-kick.ppm");TICKS(15);
 assert(t->overflow==0);printf("PASS B square kick pose (no mushroom enemy yet)\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_START;TICKS(2);keys=0;TICKS(3);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_L;TICKS(1);keys=0;TICKS(2);
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_R2)|(1u<<RETRO_DEVICE_ID_JOYPAD_A);TICKS(64);keys=0;TICKS(2);
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_R2)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(2);keys=0;TICKS(3);assert(t->bmode&&t->zoom);
 while(t->frames%115>105)TICKS(1);
 shot("build/b-front.ppm");
 while(t->frames%115!=113)TICKS(1);
 shot("build/b-blink.ppm");printf("PASS B normal face blink frame %u\n",t->frames);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_L2;TICKS(2);keys=0;TICKS(3);assert(!t->bmode);printf("PASS B mode returns to separate A controls\n");
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT)|(1u<<RETRO_DEVICE_ID_JOYPAD_START);TICKS(2);keys=0;TICKS(3);assert(t->menustate==1&&t->overflow==0);printf("PASS A sandbox returns to C UI preview\n");
 // Exact supported C selector tuple: Subcontinent6 / Level1 / Area2.
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(2);keys=0;TICKS(2);assert(t->menustate==2);
 for(int i=0;i<3;i++){keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(1);keys=0;TICKS(1);}assert(t->menurow==0);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_LEFT;TICKS(1);keys=0;TICKS(1);assert(t->menusub==6);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_DOWN;TICKS(1);keys=0;TICKS(1);assert(t->menurow==1);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_LEFT;TICKS(1);keys=0;TICKS(1);assert(t->menulevel==3);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_DOWN;TICKS(1);keys=0;TICKS(1);assert(t->menurow==2);
 while(t->menuarea!=2){keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(1);keys=0;TICKS(1);}
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_DOWN;TICKS(1);keys=0;TICKS(2);assert(t->menurow==3);shot("build/cat-selector.ppm");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(2);keys=0;TICKS(4);assert(!t->menustate&&t->scene==2&&t->catmask==0);shot("build/cat-initial.ppm");printf("PASS C selector 6/1/2 loads partial cat forest\n");
 if(argc>4&&!strcmp(argv[4],"forestreplay")){
  for(int n=0;n<2;n++){
   keys=(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT)|(1u<<RETRO_DEVICE_ID_JOYPAD_START);TICKS(2);keys=0;TICKS(3);assert(t->menustate==1);
   keys=1u<<RETRO_DEVICE_ID_JOYPAD_X;TICKS(2);keys=0;TICKS(3);assert(t->scene==1&&!t->menustate&&t->x==0&&t->z==-115);
   keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(64);keys=0;TICKS(4);
   shot(n?"build/forestreplay-after.ppm":"build/forestreplay-before.ppm");
   printf("FORESTREPLAY %d frames %u yaw %d root %d %d %d polys %u\n",n,t->frames,t->yaw,t->x,t->y,t->z,t->polys);
   if(n==1)break;
   keys=(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT)|(1u<<RETRO_DEVICE_ID_JOYPAD_START);TICKS(2);keys=0;TICKS(3);assert(t->menustate==1);
   keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(2);keys=0;TICKS(2);assert(t->menustate==2&&t->menusub==6&&t->menulevel==3);
   keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(1);keys=0;TICKS(1);assert(t->menurow==2);
   for(int k=0;k<16&&t->menuarea!=5;k++){keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(1);keys=0;TICKS(1);}
   assert(t->menuarea==5);keys=1u<<RETRO_DEVICE_ID_JOYPAD_DOWN;TICKS(1);keys=0;TICKS(1);
   keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(2);keys=0;TICKS(6);assert(!t->menustate&&t->scene==3);
   printf("FORESTREPLAY scene %u after selector 5\n",t->scene);
  }
  retro_unload_game();retro_deinit();dlclose(h);return 0;
 }
 if(argc>4&&!strcmp(argv[4],"catreplay")){
  for(int n=0;n<2;n++){
   keys=1u<<RETRO_DEVICE_ID_JOYPAD_R;for(int a=0;a<100&&t->yaw!=1536;a++)retro_run();keys=0;TICKS(2);
   assert(t->yaw==1568&&t->x==0&&t->z==-173&&!t->catmask);
   for(int a=0;a<2048&&t->frames%1024!=700;a++)retro_run();
   assert(t->frames%1024==700&&t->scene==2&&!t->overflow);
   shot(n?"build/catreplay-after.ppm":"build/catreplay-before.ppm");
   printf("CATREPLAY %d frames %u yaw %d root %d %d %d polys %u\n",n,t->frames,t->yaw,t->x,t->y,t->z,t->polys);
   if(n==1)break;
   for(int a=0;a<2;a++){
    keys=(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT)|(1u<<RETRO_DEVICE_ID_JOYPAD_START);TICKS(2);keys=0;TICKS(3);assert(t->menustate==1);
    keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(2);keys=0;TICKS(2);assert(t->menustate==2&&t->menusub==6&&t->menulevel==3);
    keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(1);keys=0;TICKS(1);assert(t->menurow==2);
    int target=a?2:5;
    for(int k=0;k<16&&t->menuarea!=target;k++){keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(1);keys=0;TICKS(1);}
    assert(t->menuarea==target);keys=1u<<RETRO_DEVICE_ID_JOYPAD_DOWN;TICKS(1);keys=0;TICKS(1);
    keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(2);keys=0;TICKS(6);assert(!t->menustate&&t->scene==(a?2:3));
    printf("CATREPLAY scene %u after selector %d\n",t->scene,target);
   }
  }
  retro_unload_game();retro_deinit();dlclose(h);return 0;
 }
 if(argc>4&&!strcmp(argv[4],"cattrunk")){
  unsigned col0=t->collisions;
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(93);keys=0;TICKS(2);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_LEFT;TICKS(100);keys=0;TICKS(3);
  assert(t->collisions>col0&&t->x==-561&&t->z==850&&t->y==0&&!t->overflow);
  int x=t->x,z=t->z,head=t->heading,yaw=t->yaw;
  for(int n=0;n<8;n++){
   if(n){int goal=(yaw+n*512)&4095;keys=1u<<RETRO_DEVICE_ID_JOYPAD_R;for(int a=0;a<100&&t->yaw!=goal;a++)retro_run();keys=0;assert(t->yaw==goal);}
   TICKS(2);assert(t->x==x&&t->z==z&&t->y==0&&t->heading==head&&!t->overflow);
   char file[90];snprintf(file,sizeof file,"build/cattrunk-%d.ppm",n);shot(file);
   printf("CATTRUNK %d frame %u yaw %d root %d %d %d heading %d cols %u polys %u mask %x\n",n,t->frames,t->yaw,t->x,t->y,t->z,t->heading,t->collisions-col0,t->polys,t->catmask);
  }
  retro_unload_game();retro_deinit();dlclose(h);return 0;
 }
 if(argc>4&&!strcmp(argv[4],"catframe")){
  for(int zoom=0;zoom<2;zoom++){
   keys=1u<<RETRO_DEVICE_ID_JOYPAD_START;TICKS(2);keys=0;TICKS(3);
   if(zoom){keys=1u<<RETRO_DEVICE_ID_JOYPAD_SELECT;TICKS(2);keys=0;TICKS(3);}
   assert(t->zoom==zoom&&t->yaw==0&&t->x==0&&t->z==-173);
   for(int n=0;n<8;n++){
    if(n){int goal=n*512;keys=1u<<RETRO_DEVICE_ID_JOYPAD_R;for(int a=0;a<100&&t->yaw!=goal;a++)retro_run();keys=0;assert(t->yaw==goal);}
    TICKS(2);assert(t->x==0&&t->z==-173&&t->y==0&&t->heading==0&&!t->overflow);
    char file[90];snprintf(file,sizeof file,"build/catframe-%d-orbit-%d.ppm",zoom,n);shot(file);
    printf("CATFRAME %d orbit %d frame %u yaw %d root %d %d %d heading %d age %d flips %u startles %u swipes %u polys %u\n",zoom,n,t->frames,t->yaw,t->x,t->y,t->z,t->heading,t->first_age,t->catflips,t->catstartles,t->catswipes,t->polys);
   }
   keys=1u<<RETRO_DEVICE_ID_JOYPAD_START;TICKS(2);keys=0;TICKS(3);
   if(zoom){keys=1u<<RETRO_DEVICE_ID_JOYPAD_SELECT;TICKS(2);keys=0;TICKS(3);}
   for(int action=0;action<3;action++){
    keys=1u<<(action==0?RETRO_DEVICE_ID_JOYPAD_B:action==1?RETRO_DEVICE_ID_JOYPAD_A:RETRO_DEVICE_ID_JOYPAD_Y);
    TICKS(2);keys=0;
    for(int n=0;n<6;n++){
     TICKS(3);assert(t->x==0&&t->z==-173&&t->heading==0&&!t->overflow);
     char file[90];snprintf(file,sizeof file,"build/catframe-%d-act%d-%d.ppm",zoom,action,n);shot(file);
     printf("CATFRAME %d act%d %d frame %u yaw %d root %d %d %d heading %d age %d flips %u startles %u swipes %u polys %u\n",zoom,action,n,t->frames,t->yaw,t->x,t->y,t->z,t->heading,t->first_age,t->catflips,t->catstartles,t->catswipes,t->polys);
    }
    TICKS(30);assert(t->y==0);
   }
  }
  retro_unload_game();retro_deinit();dlclose(h);return 0;
 }
 if(argc>4&&!strcmp(argv[4],"catmodel")){
  int x=t->x,y=t->y,z=t->z,heading=t->heading,yaw=t->yaw;
  for(int n=0;n<8;n++){
   if(n){int goal=(yaw+n*512)&4095;keys=1u<<RETRO_DEVICE_ID_JOYPAD_R;for(int a=0;a<100&&t->yaw!=goal;a++)retro_run();keys=0;assert(t->yaw==goal);}
   TICKS(2);assert(t->x==x&&t->y==y&&t->z==z&&t->heading==heading&&!t->catmask&&!t->overflow);
   char filename[90];snprintf(filename,sizeof(filename),"build/catmodel-%d.ppm",n);shot(filename);
   printf("CATMODEL %d yaw %d frame %u heading %d polys %u root %d %d %d\n",n,t->yaw,t->frames,t->heading,t->polys,t->x,t->y,t->z);
  }
  retro_unload_game();retro_deinit();dlclose(h);return 0;
 }
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_R2;TICKS(3);shot("build/cat-reference-angle.ppm");
 if(argc>4&&!strcmp(argv[4],"catground")){
  shot("build/catground-reference.ppm");
  printf("CATGROUND reference frame %u yaw %d root %d %d %d heading %d polys %u mask %x\n",t->frames,t->yaw,t->x,t->y,t->z,t->heading,t->polys,t->catmask);
  keys=0;TICKS(6);shot("build/catground-normal.ppm");
  printf("CATGROUND normal frame %u yaw %d root %d %d %d heading %d polys %u mask %x\n",t->frames,t->yaw,t->x,t->y,t->z,t->heading,t->polys,t->catmask);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(62);keys=0;TICKS(3);
  assert(t->z>450&&t->z<575&&t->y==0&&!t->overflow);
  shot("build/catground-approach.ppm");
  printf("CATGROUND approach frame %u yaw %d root %d %d %d heading %d polys %u mask %x\n",t->frames,t->yaw,t->x,t->y,t->z,t->heading,t->polys,t->catmask);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_R;TICKS(32);keys=0;TICKS(3);
  assert(t->yaw>=1024&&t->yaw<=1088&&t->heading==0&&!t->overflow);
  shot("build/catground-orbit.ppm");
  printf("CATGROUND orbit frame %u yaw %d root %d %d %d heading %d polys %u mask %x\n",t->frames,t->yaw,t->x,t->y,t->z,t->heading,t->polys,t->catmask);
  retro_unload_game();retro_deinit();dlclose(h);return 0;
 }
 keys=0;TICKS(2);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(3);keys=0;TICKS(6);assert(t->catflips==1&&t->y<0);shot("build/cat-flip.ppm");TICKS(30);assert(t->y==0);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_LEFT;TICKS(5);keys=0;TICKS(3);shot("build/cat-side.ppm");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_START;TICKS(2);keys=0;TICKS(3);

 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(104);keys=0;TICKS(3);assert(t->catmask&2);shot("build/cat-first-pickup.ppm");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(46);keys=0;TICKS(3);assert(t->catmask&4);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_DOWN;TICKS(38);keys=0;TICKS(2);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(32);keys=0;TICKS(3);assert(t->catmask&8);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(44);keys=0;TICKS(2);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_DOWN;TICKS(16);keys=0;TICKS(3);assert(t->catmask&16);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_LEFT;TICKS(124);keys=0;TICKS(3);assert(t->catmask==31&&t->catpickups==5);
 printf("PASS C cat flip lands; 5/5 distinct crystals collected mask %x x%d z%d\n",t->catmask,t->x,t->z);
 TICKS(15);assert(t->catpickups==5);shot("build/cat-collected.ppm");
 f0=t->frames;maxpoly=t->polys;for(int i=0;i<600;i++){retro_run();if(t->polys>maxpoly)maxpoly=t->polys;}
 assert(t->frames>=f0+100&&t->overflow==0);printf("PASS C cat 600 VBlanks %u ticks max %u polys overflow %u\n",t->frames-f0,maxpoly,t->overflow);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_START;TICKS(2);keys=0;TICKS(3);assert(t->catmask==0&&t->catpickups==0&&t->z==-173);
 printf("PASS C cat reset restores five crystals\n");
 // Travel forward through extension using only pad input. Nest trigger,
 // input freeze, caption/bird shots, and exactly one return to cat play.
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;
 for(int i=0;i<530&&!t->nesttick;i++){retro_run();if(t->z>2200&&t->z<2230)shot("build/cat-extension.ppm");}
 keys=0;assert(t->nesttick&&t->nestseen==1&&(t->catmask&32));
 int nestx=t->x,nestz=t->z;unsigned nestmask=t->catmask;
 unsigned nestblanks=0;
 while(t->nesttick<133){retro_run();nestblanks++;}shot("build/cat-nest-caption.ppm");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;for(int i=0;i<30;i++){retro_run();nestblanks++;}keys=0;
 assert(t->x==nestx&&t->z==nestz&&t->catmask==nestmask);
 while(t->nesttick<360){retro_run();nestblanks++;}shot("build/cat-nest-bird.ppm");
 unsigned maxnest=t->polys;
 for(int i=0;i<1200&&t->nesttick;i++){retro_run();nestblanks++;if(t->polys>maxnest)maxnest=t->polys;}
 assert(nestblanks>=506&&nestblanks<=513);
 printf("PASS C cutaway duration %u emulated VBlanks\n",nestblanks);
 assert(t->nesttick==0&&t->nestreturns==1&&t->x==nestx&&t->z==nestz&&t->overflow==0);TICKS(4);shot("build/cat-nest-return.ppm");
 printf("PASS C nest camera, caption, bird silhouette, freeze and return x%d z%d mask %x, max %u polys\n",t->x,t->z,t->catmask,maxnest);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;for(int i=0;i<240&&t->z<3490;i++)retro_run();keys=0;TICKS(2);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;for(int i=0;i<150&&!(t->catmask&64);i++)retro_run();keys=0;TICKS(3);
 assert((t->catmask&64)&&t->nestreturns==1&&t->nesttick==0);shot("build/cat-after-nest.ppm");
 printf("PASS C later clearing crystal collected, x%d z%d mask %x, one nest visit\n",t->x,t->z,t->catmask);
 // Continue natural-input route from z3501 into the witch-house approach.
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;
 for(int i=0;i<750&&t->z<5400;i++){retro_run();if(t->z>=5040&&t->z<5070)shot("build/witch-path.ppm");}
 keys=0;TICKS(3);printf("witch path x%d z%d mask %x\n",t->x,t->z,t->catmask);assert((t->catmask&0x380)==0x380);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_LEFT;for(int i=0;i<90&&t->x>20;i++)retro_run();keys=0;TICKS(2);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;int wapp=0;
 int sideentry=argc>4&&!strcmp(argv[4],"witchdialogleft")?-1:argc>4&&!strcmp(argv[4],"witchdialogright")?1:0;
 for(int i=0;i<450&&!t->witchpage;i++){retro_run();if(t->z>5900&&t->z<5925)shot("build/witch-approach.ppm");
  if(sideentry&&!wapp&&t->z>=5900){
   keys=sideentry<0?1u<<RETRO_DEVICE_ID_JOYPAD_LEFT:1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;
   for(int j=0;j<90&&sideentry*t->x<190;j++)retro_run();
   keys=0;TICKS(2);assert(sideentry*t->x>=190&&sideentry*t->x<240&&!t->witchpage);
   wapp=1;keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;
  }
  if(argc>4&&(!strcmp(argv[4],"witchpath")||!strcmp(argv[4],"witchpathdiag"))&&!wapp&&t->z>=5900){keys=0;TICKS(4);WPATH_SHOT("approach");wapp=1;keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;}}
 keys=0;assert(t->witchpage==1&&t->witchseen==1&&(t->catmask&0x400));
 int wx=t->x,wz=t->z;unsigned oldmask=t->catmask;
 if(argc>4&&!strcmp(argv[4],"witchfont")){TICKS(8);FONT_SHOT("reveal");TICKS(57);}else TICKS(65);shot("build/witch-first.ppm");WPATH_SHOT("dialog");FONT_PAGE();
 if(sideentry){
  assert(sideentry*t->x>=190&&sideentry*t->x<240&&t->witchpage==1);
  shot("build/witchdialog-side.ppm");
  printf("WDIALOG SIDE %d root %d %d %d eye %d %d %d page %u heading %d\n",sideentry,t->x,t->y,t->z,t->camx,t->camy,t->camz,t->witchpage,t->heading);
  assert(t->camx==t->x+15&&t->camy==-330&&t->camz==t->z-410);
  f0=t->frames;maxpoly=t->polys;for(int j=0;j<600;j++){retro_run();if(t->polys>maxpoly)maxpoly=t->polys;}
  assert(t->x==wx&&t->z==wz&&t->witchpage==1&&!t->overflow);
  printf("WDIALOG SIDE benchmark %u updates max %u polygons overflow %u\n",t->frames-f0,maxpoly,t->overflow);
  retro_unload_game();retro_deinit();dlclose(h);return 0;
 }
 if(argc>4&&!strcmp(argv[4],"witchdialogidle")){
  for(int j=0;j<32;j++){
   char name[96];snprintf(name,sizeof name,"build/witchdialog-idle-%02d.ppm",j);shot(name);
   printf("WDIALOG IDLE %d frame %u root %d %d %d page %u\n",j,t->frames,t->x,t->y,t->z,t->witchpage);
   assert(t->x==wx&&t->z==wz&&t->witchpage==1&&!t->overflow);TICKS(8);
  }
  retro_unload_game();retro_deinit();dlclose(h);return 0;
 }
 if(argc>4&&!strcmp(argv[4],"witchpathdiag")){retro_unload_game();retro_deinit();dlclose(h);return 0;}
 f0=t->frames;maxpoly=t->polys;for(int i=0;i<600;i++){retro_run();if(t->polys>maxpoly)maxpoly=t->polys;}
 assert(t->frames>=f0+100&&t->overflow==0&&t->witchpage==1);printf("PASS C witch 600 VBlanks, updates %u max polygons %u overflow %u\n",t->frames-f0,maxpoly,t->overflow);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(15);keys=0;assert(t->x==wx&&t->z==wz&&t->witchpage==1);FONT_SHOT("prompt");
 for(unsigned page=2;page<=7;page++){
  for(int i=0;i<180;i++)retro_run();
  if(page>2)FONT_PAGE();
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(2);keys=0;TICKS(4);assert(t->witchpage==page);
  if(page==6){TICKS(65);shot("build/witch-items.ppm");WPATH_SHOT("items");}
 }
 for(int i=0;i<180;i++)retro_run();shot("build/witch-spore-prompt.ppm");FONT_PAGE();
 // Page seven launches the actual two-stage timed cutaway.
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;
 for(int i=0;i<30&&!t->witchdemo;i++)retro_run();
 keys=0;assert(t->witchdemo&&!t->witchdone&&!t->mushrooms);
 unsigned demoblanks=0;
 while(t->witchdemo<175&&demoblanks<600){retro_run();demoblanks++;}shot("build/witch-spores.ppm");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;
 while(t->witchdemo<370&&demoblanks<600){retro_run();demoblanks++;}keys=0;
 assert(t->witchpage==8&&t->mushrooms&&t->x==wx&&t->z==wz);shot("build/mushroom-growing.ppm");
 while(t->witchdemo<510&&demoblanks<600){retro_run();demoblanks++;}shot("build/mushroom-tutorial.ppm");FONT_PAGE();
 while(t->witchdemo&&demoblanks<600){retro_run();demoblanks++;}
 assert(demoblanks>=537&&demoblanks<=542&&t->witchpage==9&&t->x==wx&&t->z==wz&&t->catmask==oldmask);
 printf("PASS C spore and mushroom cutaway %u VBlanks, page9 auto return, player frozen\n",demoblanks);
 for(unsigned page=10;page<=11;page++){
  for(int i=0;i<180;i++)retro_run();FONT_PAGE();keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(2);keys=0;TICKS(5);assert(t->witchpage==page);
  TICKS(65);FONT_PAGE();if(page==10){shot("build/cat-control-circle.ppm");WPATH_SHOT("circle");}else{shot("build/cat-control-square.ppm");WPATH_SHOT("square");}
 }
 for(int i=0;i<180;i++)retro_run();keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(2);keys=0;TICKS(10);
 assert(t->witchpage==0&&t->witchseen&&t->witchdone&&t->mushrooms&&t->catmask==oldmask&&t->x==wx&&t->z==wz);
 printf("PASS C eleven observed main dialogue pages, input freeze, return x%d z%d mask %x\n",t->x,t->z,t->catmask);
 if(argc>4&&!strcmp(argv[4],"witchactor")){
  // Walk toward the witch while staying outside repeat-dialogue proximity.
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;
  for(int i=0;i<240&&t->x<285;i++)retro_run();
  keys=0;TICKS(2);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;
  for(int i=0;i<240&&t->z<6340;i++)retro_run();
  keys=0;TICKS(4);
  int x=t->x,z=t->z;assert(x>=285&&x<=345&&z>=6340&&z<=6400&&!t->witchpage&&!t->overflow);
  for(int i=0;i<12;i++){
   char name[90];snprintf(name,sizeof name,"build/witchactor-%02d.ppm",i);shot(name);
   printf("WACTOR %d frame %u root %d %d %d yaw %d page %u polys %u\n",i,t->frames,t->x,t->y,t->z,t->yaw,t->witchpage,t->polys);
   assert(t->x==x&&t->z==z&&!t->witchpage&&!t->overflow);TICKS(12);
  }
  retro_unload_game();retro_deinit();dlclose(h);return 0;
 }
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_A;TICKS(10);keys=0;TICKS(1);assert(t->catstartles==1&&t->catswipes==0);shot("build/cat-startle.ppm");TICKS(24);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_Y;TICKS(5);keys=0;TICKS(1);assert(t->catstartles==1&&t->catswipes==1);shot("build/cat-swipe.ppm");TICKS(24);
 printf("PASS C circle startle and square swipe distinct edge-triggered actions\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;for(int i=0;i<280;i++)retro_run();keys=0;TICKS(4);
 assert(t->z>=6500&&t->z<6820&&!t->witchpage&&t->witchdone&&t->overflow==0);
 shot("build/witch-door.ppm");printf("PASS C witch doorway solid, no repeated dialogue at door x%d z%d\n",t->x,t->z);
 WPATH_SHOT("door");
 if(argc>4&&(!strcmp(argv[4],"witchpath")||!strcmp(argv[4],"witchpathdiag"))){
  int x=t->x,z=t->z;keys=1u<<RETRO_DEVICE_ID_JOYPAD_R;TICKS(32);keys=0;TICKS(4);
  assert(t->x==x&&t->z==z&&!t->overflow);WPATH_SHOT("door-side");
  printf("WITCHCAM side yaw %d angle %d blocked %d eye %d %d %d root %d %d %d\n",t->yaw,t->camangle,t->camblocked,t->camx,t->camy,t->camz,t->x,t->y,t->z);
  for(int n=0;n<8;n++){
   if(n){keys=1u<<RETRO_DEVICE_ID_JOYPAD_R;TICKS(16);keys=0;TICKS(4);}
   assert(t->x==x&&t->z==z&&!t->overflow);
   char file[90];snprintf(file,sizeof file,"build/witchpath-camera-%d.ppm",n);shot(file);
   printf("WITCHCAM %d yaw %d angle %d blocked %d eye %d %d %d root %d %d %d\n",n,t->yaw,t->camangle,t->camblocked,t->camx,t->camy,t->camz,t->x,t->y,t->z);
  }
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_SELECT;TICKS(2);keys=0;TICKS(4);assert(t->zoom&&t->x==x&&t->z==z&&!t->overflow);shot("build/witchpath-camera-zoom.ppm");
  printf("WITCHCAM zoom yaw %d angle %d blocked %d eye %d %d %d root %d %d %d\n",t->yaw,t->camangle,t->camblocked,t->camx,t->camy,t->camz,t->x,t->y,t->z);
  retro_unload_game();retro_deinit();dlclose(h);return 0;
 }

 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;for(int i=0;i<150&&!t->witchpage;i++)retro_run();keys=0;assert(t->witchpage==12);TICKS(65);shot("build/witch-repeat.ppm");FONT_PAGE();
 for(int i=0;i<180;i++)retro_run();keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(2);keys=0;TICKS(5);assert(!t->witchpage&&t->witchrepeat==1&&t->witchdone);
 printf("PASS C witch revisit missing-ingredients response, quest not invented\n");
 if(argc>4&&!strcmp(argv[4],"witchfont")){retro_unload_game();retro_deinit();dlclose(h);return 0;}
 // Return to the side clearing and reach mushroom platform tops by normal jumps.
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_DOWN;for(int i=0;i<300&&t->z>6108;i++)retro_run();keys=0;TICKS(2);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_LEFT;for(int i=0;i<400&&t->x>-620;i++)retro_run();keys=0;TICKS(2);
 printf("mushroom launch x%d z%d y%d\n",t->x,t->z,t->y);
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_LEFT)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(18);keys=0;TICKS(18);
 printf("mushroom first x%d z%d y%d landings %u\n",t->x,t->z,t->y,t->mushroomlandings);
 assert(t->y==-80&&t->mushroomlandings==1);shot("build/mushroom-land1.ppm");
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_LEFT)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(20);keys=0;TICKS(18);
 printf("mushroom second x%d z%d y%d landings %u\n",t->x,t->z,t->y,t->mushroomlandings);
 assert(t->y==-155&&t->mushroomlandings==2);shot("build/mushroom-land2.ppm");
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_LEFT)|(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(10);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_LEFT;TICKS(5);keys=0;TICKS(25);
 printf("mushroom third x%d z%d y%d landings %u\n",t->x,t->z,t->y,t->mushroomlandings);
 assert(t->y==-225&&t->mushroomlandings==3);shot("build/mushroom-land3.ppm");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_DOWN;TICKS(23);keys=0;TICKS(40);assert(t->y==0);
 printf("PASS C three ascending mushroom landings (-80,-155,-225), walk off to ground\n");
 // Continue west from the side clearing at z5954. Six observed yellow pickups.
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_L;TICKS(32);keys=0;TICKS(2);assert(t->yaw==3072);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;
 for(int i=0;i<1200&&t->x>-4250;i++){retro_run();if(t->x<-1780&&t->x>-1810)shot("build/side-route.ppm");if(t->x<-2410&&t->x>-2440)shot("build/side-arch.ppm");}
 keys=0;TICKS(4);printf("side route x%d z%d mask%x\n",t->x,t->z,t->catmask);
 assert(t->x<=-4250&&(t->catmask&0x1f800)==0x1f800);printf("PASS C side route, ivy arch and six additional pickups\n");
 // Orbit to look west along the pond (D-pad is camera-relative).
 shot("build/pond-shore.ppm");POND_SHOT("shore");
 if(argc>4&&!strcmp(argv[4],"pondcross")){
  assert(t->x==-4268&&t->z==5954&&t->yaw==3072&&t->y==0);
  unsigned flips=t->catflips,mask=t->catmask;
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(1);keys=0;TICKS(7);
  for(int j=0;j<5;j++){
   char f[72];snprintf(f,sizeof f,"build/pondcross-%u.ppm",j);shot(f);
   printf("PONDCROSS %d frame %u root %d %d %d age %d vy %d yaw %d flips %u mask %x wet %u contacts %u overflow %u\n",j,t->frames,t->x,t->y,t->z,t->first_age,t->vy,t->yaw,t->catflips,t->catmask,t->pondwet,t->watercontacts,t->overflow);
   if(j<4){keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(1);}
  }
  keys=0;assert(t->x<-4300&&t->catmask==mask&&t->catflips==flips+1&&t->y<0);
  TICKS(25);assert(t->y==0&&t->pondwet&&t->catmask==mask&&t->catflips==flips+1&&!t->overflow);
  printf("PASS C shoreline jump crosses X cutoff without pose-family reset; normal landing\n");
  retro_unload_game();retro_deinit();dlclose(h);return 0;
 }
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;for(int i=0;i<150&&t->x>-4350;i++)retro_run();keys=0;TICKS(3);
 assert(t->pondseen&&t->pondwet&&t->watercontacts>=1);shot("build/pond-water.ppm");POND_SHOT("water");
 if(argc>4&&(!strcmp(argv[4],"pondedge")||!strcmp(argv[4],"pondwalkoff"))){
  int contact=t->watercontacts;
  keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(7);keys=0;TICKS(33);
  printf("PONDEDGE x%d y%d z%d wet %u contacts %u landings %u frame %u overflow %u\n",t->x,t->y,t->z,t->pondwet,t->watercontacts,t->lilylandings,t->frames,t->overflow);
  assert(t->x>-4450&&t->x<=-4424&&t->y==-18&&t->lilylandings==1&&!t->pondwet&&t->watercontacts==contact&&!t->overflow);
  shot("build/pondedge-land.ppm");
  if(!strcmp(argv[4],"pondwalkoff")){
   unsigned flips=t->catflips,mask=t->catmask,contact=t->watercontacts;
   for(int j=0;j<10;j++){
    char f[72];snprintf(f,sizeof f,"build/pondwalkoff-%u.ppm",j);shot(f);
    printf("PONDWALKOFF %d frame %u root %d %d %d age %d vy %d yaw %d flips %u mask %x wet %u contacts %u overflow %u\n",j,t->frames,t->x,t->y,t->z,t->first_age,t->vy,t->yaw,t->catflips,t->catmask,t->pondwet,t->watercontacts,t->overflow);
    if(j<9){keys=j<3?(1u<<RETRO_DEVICE_ID_JOYPAD_DOWN):0;TICKS(1);}
   }
   keys=0;assert(t->x>-4430&&t->y==0&&t->pondwet&&t->watercontacts==contact+1&&t->catflips==flips&&t->catmask==mask&&!t->overflow);
   printf("PASS C plain pad walk-off creates no Cross flip and unchanged wet landing\n");
  }
  retro_unload_game();retro_deinit();dlclose(h);return 0;
 }
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(20);keys=0;TICKS(20);
 printf("pond first x%d z%d y%d landings %u\n",t->x,t->z,t->y,t->lilylandings);
 assert(t->y==-18&&t->lilylandings==1&&!t->pondwet);shot("build/pond-lily1.ppm");POND_SHOT("lily1");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;for(int i=0;i<150&&t->x>-4690;i++)retro_run();keys=0;TICKS(2);
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(24);keys=0;TICKS(20);
 printf("pond second x%d z%d y%d landings %u\n",t->x,t->z,t->y,t->lilylandings);
 assert(t->y==-18&&t->lilylandings==2);shot("build/pond-lily2.ppm");POND_SHOT("lily2");
 if(argc>4&&!strcmp(argv[4],"pondmodel")){
  int px=t->x,py=t->y,pz=t->z,yaw=t->yaw;
  for(int j=0;j<8;j++){
   char tag[32];snprintf(tag,sizeof tag,"orbit-%d",j);POND_SHOT(tag);
   assert(t->x==px&&t->y==py&&t->z==pz&&t->yaw==((yaw+512*j)&4095)&&!t->overflow);
   if(j==2||j==6){
    keys=1u<<RETRO_DEVICE_ID_JOYPAD_SELECT;TICKS(2);keys=0;TICKS(4);assert(t->zoom);
    snprintf(tag,sizeof tag,"zoom-%d",j);POND_SHOT(tag);
    keys=1u<<RETRO_DEVICE_ID_JOYPAD_SELECT;TICKS(2);keys=0;TICKS(4);assert(!t->zoom);
   }
   keys=1u<<RETRO_DEVICE_ID_JOYPAD_R;TICKS(16);keys=0;TICKS(4);
  }
  assert(t->x==px&&t->y==py&&t->z==pz&&t->yaw==yaw&&!t->overflow);POND_SHOT("orbit-return");
  if(argc>5){
   // Read the actual fixed-point geometry cached by the native game.
   unsigned at=strtoul(argv[5],0,16)&0x1fffff;uint8_t*ram=retro_get_memory_data(RETRO_MEMORY_SYSTEM_RAM);
   enum{STRIDE=1872};assert(ram&&at+5*STRIDE<=retro_get_memory_size(RETRO_MEMORY_SYSTEM_RAM));
   int centers[5][4]={{-4580,5950,172,18},{-5010,5950,208,18},{-5230,5750,220,18},{-5230,6140,210,18},{-5480,5940,212,18}};
   for(int i=0;i<5;i++){
    int32_t center[3],rim[16][3],lower[16][3];uint8_t uv[32];uint32_t faces;
    uint8_t*leaf=ram+at+i*STRIDE;
    memcpy(center,leaf,12);memcpy(rim,leaf+12,sizeof rim);memcpy(lower,leaf+204,sizeof lower);memcpy(uv,leaf+396,32);memcpy(&faces,leaf+1868,4);
    assert(center[0]==centers[i][0]&&center[1]==-centers[i][3]&&center[2]==centers[i][1]);
    assert(faces==(i==0||i==2||i==3?36:0));
    for(int k=0;k<16;k++){
     int j=(k+1)%16,ax=rim[k][0]-center[0],az=rim[k][2]-center[2],bx=rim[j][0]-center[0],bz=rim[j][2]-center[2];
     int64_t cross=(int64_t)ax*bz-(int64_t)az*bx,dx=bx-ax,dz=bz-az,R=centers[i][2]-16;
     assert(cross>0&&cross*cross>=R*R*(dx*dx+dz*dz)); // edge outside support disc
     assert(lower[k][0]==rim[k][0]&&lower[k][2]==rim[k][2]&&lower[k][1]==rim[k][1]+10);
     assert(uv[k]>=3&&uv[k]<=59&&uv[k+16]>=226&&uv[k+16]<=254);
     printf("PONDRIM %d %d %d %d %d %u %u\n",i,k,rim[k][0],rim[k][1],rim[k][2],uv[k],uv[k+16]);
    }
   }
   printf("PASS native cached pond rim: all 80 support edges enclose existing support disc, 80 matching rim side vertices/UVs, 108 flower faces\n");
  }
  if(argc>6){
   unsigned at=strtoul(argv[6],0,16)&0x1fffff;uint8_t*ram=retro_get_memory_data(RETRO_MEMORY_SYSTEM_RAM);
   assert(ram&&at+40*24<=retro_get_memory_size(RETRO_MEMORY_SYSTEM_RAM));
   for(int i=0;i<40;i++){
    int32_t p[6];memcpy(p,ram+at+24*i,24);assert(p[1]==-1&&p[4]==0);
    printf("PONDSHORE %d %d %d %d %d %d %d\n",i,p[0],p[1],p[2],p[3],p[4],p[5]);
   }
   printf("PASS native cached shore: 40 inner/outer pairs read from guest RAM\n");
  }
 }
 // Walk across the overlapping lily cluster, then jump on the blue cap.
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;for(int i=0;i<200&&t->x>-5200;i++)retro_run();keys=0;TICKS(3);
 printf("pond cluster x%d z%d y%d\n",t->x,t->z,t->y);
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(19);keys=0;TICKS(25);
 printf("pond cap x%d z%d y%d landings %u\n",t->x,t->z,t->y,t->lilylandings);
 assert(t->y==-108&&t->lilylandings>=3);shot("build/pond-cap.ppm");POND_SHOT("cap");CAP_SHOT("landing");
 printf("PASS C pond edge contact, two lily pads, and raised blue platform\n");
 f0=t->frames;maxpoly=t->polys;for(int i=0;i<600;i++){retro_run();if(t->polys>maxpoly)maxpoly=t->polys;}
 assert(t->frames>=f0+100&&t->overflow==0);printf("PASS C pond 600 VBlanks, updates %u max polygons %u overflow %u\n",t->frames-f0,maxpoly,t->overflow);
 if(argc>4&&!strcmp(argv[4],"pondcap")){
  int px=t->x,py=t->y,pz=t->z,yaw=t->yaw;
  for(int j=0;j<8;j++){
   char tag[32];snprintf(tag,sizeof tag,"orbit-%d",j);CAP_SHOT(tag);
   assert(t->x==px&&t->y==py&&t->z==pz&&t->yaw==((yaw+512*j)&4095)&&!t->overflow);
   if(j==1||j==5){
    keys=1u<<RETRO_DEVICE_ID_JOYPAD_SELECT;TICKS(2);keys=0;TICKS(4);assert(t->zoom);
    snprintf(tag,sizeof tag,"zoom-%d",j);CAP_SHOT(tag);
    keys=1u<<RETRO_DEVICE_ID_JOYPAD_SELECT;TICKS(2);keys=0;TICKS(4);assert(!t->zoom);
   }
   keys=1u<<RETRO_DEVICE_ID_JOYPAD_R;TICKS(16);keys=0;TICKS(4);
  }
  assert(t->x==px&&t->y==py&&t->z==pz&&t->yaw==yaw&&!t->overflow);CAP_SHOT("return");
  if(argc>5){
   // Native fixed-point cap mesh layout. Read actual guest RAM.
   unsigned at=strtoul(argv[5],0,16)&0x1fffff;uint8_t*ram=retro_get_memory_data(RETRO_MEMORY_SYSTEM_RAM);
   assert(ram&&at+888<=retro_get_memory_size(RETRO_MEMORY_SYSTEM_RAM));
   int32_t c[3],rim[16][3],side[16][3],lower[16][3],under[3],stem[3][8][3];
   memcpy(c,ram+at,12);memcpy(rim,ram+at+12,192);memcpy(side,ram+at+204,192);memcpy(lower,ram+at+396,192);memcpy(under,ram+at+588,12);memcpy(stem,ram+at+600,288);
   assert(c[0]==-5410&&c[1]==-108&&c[2]==5940&&under[1]>c[1]);
   for(int k=0;k<16;k++){
    int j=(k+1)%16,ax=rim[k][0]-c[0],az=rim[k][2]-c[2],bx=rim[j][0]-c[0],bz=rim[j][2]-c[2];
    int64_t cross=(int64_t)ax*bz-(int64_t)az*bx,dx=bx-ax,dz=bz-az,R=120;
    assert(cross>0&&cross*cross>=R*R*(dx*dx+dz*dz));
    assert(rim[k][1]<=-102&&rim[k][1]>=-108&&side[k][1]>rim[k][1]&&lower[k][1]>side[k][1]);
    printf("CAPRIM %d %d %d %d %d %d %d %d %d %d\n",k,rim[k][0],rim[k][1],rim[k][2],side[k][0],side[k][1],side[k][2],lower[k][0],lower[k][1],lower[k][2]);
   }
   for(int r=0;r<3;r++)for(int k=0;k<8;k++)printf("CAPSTEM %d %d %d %d %d\n",r,k,stem[r][k][0],stem[r][k][1],stem[r][k][2]);
   printf("PASS native cached blue cap: all 16 top edges enclose unchanged 120-unit support, 48 cap rim and 24 stem vertices\n");
  }
  retro_unload_game();retro_deinit();dlclose(h);return 0;
 }
 if(argc>4&&(!strcmp(argv[4],"pondjump")||!strcmp(argv[4],"pondjump-side"))){
  int side=!strcmp(argv[4],"pondjump-side");
  unsigned mask=t->catmask,pickups=t->catpickups;
  assert(mask==0x1ffe6&&pickups==14&&t->yaw==3072&&t->y==-108);
  if(side){keys=1u<<RETRO_DEVICE_ID_JOYPAD_R;TICKS(32);keys=0;TICKS(4);assert(t->yaw==0);}
  #define PONDJUMP_SHOT(tag) do{char file[96];snprintf(file,sizeof file,"build/pondjump-%02d.ppm",tag);shot(file);printf("PONDJUMP %d frame %u root %d %d %d yaw %d heading %d age %d vy %d flips %u landings %u mask %x picks %u contacts %u overflow %u polys %u\n",tag,t->frames,t->x,t->y,t->z,t->yaw,t->heading,t->first_age,t->vy,t->catflips,t->lilylandings,t->catmask,t->catpickups,t->watercontacts,t->overflow,t->polys);}while(0)
  PONDJUMP_SHOT(0);
  unsigned diag=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<(side?RETRO_DEVICE_ID_JOYPAD_LEFT:RETRO_DEVICE_ID_JOYPAD_RIGHT));
  unsigned forward=1u<<(side?RETRO_DEVICE_ID_JOYPAD_LEFT:RETRO_DEVICE_ID_JOYPAD_UP);
  // Same diagonal world movement in either view: first jump from the cap.
  for(int j=1;j<=13;j++){keys=diag|(j==1?(1u<<RETRO_DEVICE_ID_JOYPAD_B):0);TICKS(1);if(j%2||j==13)PONDJUMP_SHOT(j);}
  keys=0;TICKS(2);PONDJUMP_SHOT(15);
  for(int j=16;j<=31;j++){keys=j<=19?forward:0;TICKS(1);if(j%2)PONDJUMP_SHOT(j);}
  keys=0;assert(t->y>=-18&&!t->overflow&&(t->catmask&0x20000)&&t->catpickups==15);
  printf("PASS C sampled pond cap jump and first crystal, natural landing unchanged\n");
  // A separate stationary water-origin jump retains the established flip.
  assert(t->y==0&&t->pondwet);unsigned wm=t->catmask,wp=t->catpickups;
  for(int j=1;j<=27;j++){
   keys=j==1?(1u<<RETRO_DEVICE_ID_JOYPAD_B):0;TICKS(1);
   if(j==1||j==7||j==13||j==17||j==21||j==27)PONDJUMP_SHOT(100+j);
  }
  keys=0;assert(t->y==0&&t->catmask==wm&&t->catpickups==wp&&!t->overflow);
  printf("PASS C separate water-origin flip and landing preserved\n");
  #undef PONDJUMP_SHOT
  retro_unload_game();retro_deinit();dlclose(h);return 0;
 }
 if(argc>4&&!strcmp(argv[4],"pondgems")){
  unsigned mask=t->catmask,pickups=t->catpickups;
  assert(mask==0x1ffe6&&pickups==14&&t->yaw==3072&&t->y==-108&&t->lilylandings==3);
  shot("build/pondgems-start.ppm");printf("PONDGEMS start frame %u root %d %d %d mask %x pickups %u water %u contacts %u landings %u\n",t->frames,t->x,t->y,t->z,t->catmask,t->catpickups,t->pondwet,t->watercontacts,t->lilylandings);
  // All movement is normal D-pad from the cap, not RAM injection.
  int zs[3]={6100,6350,6650},xs[3]={-5780,-6200,-6500};
  keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(13);keys=0;TICKS(2);
  assert(t->y<-108&&t->catmask==mask);shot("build/pondgems-leap.ppm");
  printf("PONDGEMS leap frame %u root %d %d %d mask %x pickups %u water %u contacts %u landings %u\n",t->frames,t->x,t->y,t->z,t->catmask,t->catpickups,t->pondwet,t->watercontacts,t->lilylandings);
  for(unsigned j=0;j<3;j++){
   unsigned target=1u<<(17+j);int bound=600;keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;
   while(t->z<zs[j]-5&&bound--)retro_run();
   keys=0;TICKS(2);assert(bound>0&&!(t->catmask&target)&&t->x>xs[j]-100);
   char file[96];snprintf(file,sizeof file,"build/pondgems-before-%u.ppm",j);shot(file);
   keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;bound=600;
   while(!(t->catmask&target)&&t->x>xs[j]-100&&bound--)retro_run();
   keys=0;TICKS(2);assert(bound>0&&t->catmask==(mask|((target<<1)-0x20000))&&t->catpickups==pickups+j+1&&!t->overflow);
   printf("PONDGEMS pickup %u frame %u root %d %d %d mask %x pickups %u water %u contacts %u landings %u\n",j,t->frames,t->x,t->y,t->z,t->catmask,t->catpickups,t->pondwet,t->watercontacts,t->lilylandings);
   snprintf(file,sizeof file,"build/pondgems-pickup-%u.ppm",j);shot(file);
   TICKS(20);assert(t->catpickups==pickups+j+1);
  }
  assert((t->catmask&0xe0000)==0xe0000&&t->catpickups==pickups+3&&t->pondwet);
  // Pass back through the completed pickup corridor and back to the last site.
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_DOWN;TICKS(45);keys=0;TICKS(2);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(45);keys=0;TICKS(2);
  assert(t->catmask==(mask|0xe0000)&&t->catpickups==pickups+3&&!t->overflow);
  shot("build/pondgems-return.ppm");printf("PONDGEMS revisit frame %u root %d %d %d mask %x pickups %u water %u contacts %u landings %u\n",t->frames,t->x,t->y,t->z,t->catmask,t->catpickups,t->pondwet,t->watercontacts,t->lilylandings);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_START;TICKS(2);keys=0;TICKS(3);
  assert(!t->catmask&&!t->catpickups&&!t->pondseen&&!t->pondwet&&!t->watercontacts&&!t->lilylandings&&t->z==-173);
  shot("build/pondgems-reset.ppm");printf("PASS C three late pond crystal contacts, no duplicate on revisit, reset all 20 sites\n");
  retro_unload_game();retro_deinit();dlclose(h);return 0;
 }
 if(argc>4&&!strcmp(argv[4],"pondmodel")){retro_unload_game();retro_deinit();dlclose(h);return 0;}

 keys=1u<<RETRO_DEVICE_ID_JOYPAD_START;TICKS(2);keys=0;TICKS(3);assert(!t->catmask&&!t->nesttick&&!t->nestseen&&!t->nestreturns&&!t->witchpage&&!t->witchseen&&!t->witchdone&&!t->witchdemo&&!t->mushrooms&&!t->mushroomlandings&&!t->witchrepeat&&!t->catstartles&&!t->catswipes&&!t->pondseen&&!t->pondwet&&!t->watercontacts&&!t->lilylandings);
 printf("PASS C reset clears extension gems, nest script and witch pages\n");
 unsigned col0=t->collisions;
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(93);keys=0;TICKS(2);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_LEFT;TICKS(100);keys=0;TICKS(3);
 assert(t->collisions>col0&&t->x>-700);shot("build/cat-trunk.ppm");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_R;TICKS(20);keys=0;TICKS(3);assert(t->overflow==0);printf("PASS C trunk collision and camera turn x%d z%d\n",t->x,t->z);
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT)|(1u<<RETRO_DEVICE_ID_JOYPAD_START);TICKS(2);keys=0;TICKS(3);assert(t->menustate==1);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_X;TICKS(2);keys=0;TICKS(3);assert(t->scene==1&&!t->menustate);shot("build/cat-return-a.ppm");
 printf("PASS C return to title then A restores terrain atlas\n");
 // Genuine 6/1/5 selector entry alongside prior 6/1/2.
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT)|(1u<<RETRO_DEVICE_ID_JOYPAD_START);TICKS(2);keys=0;TICKS(3);assert(t->menustate==1);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(2);keys=0;TICKS(2);assert(t->menustate==2&&t->menusub==6&&t->menulevel==3);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(1);keys=0;TICKS(1);assert(t->menurow==2);
 while(t->menuarea!=5){keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(1);keys=0;TICKS(1);}
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_DOWN;TICKS(1);keys=0;TICKS(1);shot("build/day-selector.ppm");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(2);keys=0;TICKS(3);assert(!t->menustate&&t->scene==3&&t->daypage==6&&t->dayintrotick);printf("PASS C selector 6/1/5 loads riddle intro\n");
 int ix=t->x,iz=t->z;keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;
 for(int i=0;i<500&&t->dayintrotick<250;i++)retro_run();
 assert(t->daypage==6&&t->dayintrotick>=250&&t->x==ix&&t->z==iz&&!t->overflow);shot("build/day-riddle-first.ppm");printf("PASS C intro first riddle caption and normal-input lock\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_Y;
 for(int i=0;i<500&&t->dayintrotick<505;i++)retro_run();
 assert(t->daypage==7&&t->dayintrotick>=505&&!t->dayslashes&&!t->overflow);shot("build/day-riddle-second.ppm");printf("PASS C intro second riddle caption and camera pullback\n");
 keys=0;for(int i=0;i<500&&t->dayintrotick<760;i++)retro_run();
 assert(t->dayintrotick>=760&&!t->daypage&&!t->overflow);shot("build/day-riddle-pan.ppm");
 for(int i=0;i<500&&t->dayintrotick<950;i++)retro_run();
 assert(t->dayintrotick>=950&&!t->daypage);shot("build/day-riddle-shore.ppm");
 for(int i=0;i<250&&t->dayintrotick;i++)retro_run();TICKS(3);
 assert(!t->dayintrotick&&t->dayintroseen&&t->daypage==1&&t->x==ix&&t->z==iz&&!t->daygems&&!t->overflow);printf("PASS C timed cinematic returns to normal tutorial without extra game state\n");
 int dx0=t->x,dz0=t->z;keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(12);keys=0;TICKS(2);assert(t->x==dx0&&t->z==dz0);
 for(int pg=1;pg<=3;pg++){assert(t->daypage==(unsigned)pg);TICKS(45);if(pg==1)shot("build/day-tutorial.ppm");if(pg==2)shot("build/day-square-text.ppm");if(pg==3)shot("build/day-circle-text.ppm");keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(2);keys=0;TICKS(2);}
 assert(!t->daypage&&t->x==dx0&&t->z==dz0);shot("build/day-initial.ppm");printf("PASS C three observed Bat tutorial pages and input freeze\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(38);keys=0;TICKS(2);assert(t->z>=230&&t->z<=260);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_DOWN;TICKS(1);keys=0;TICKS(1);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_Y;TICKS(3);keys=0;TICKS(2);assert(t->dayslashes==1&&!t->dayhits);printf("PASS C Square slash misses behind Alice\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(1);keys=0;TICKS(1);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_Y;TICKS(4);keys=0;TICKS(2);assert(t->dayslashes==2&&t->dayhits==1&&t->dayenemy);shot("build/day-slash.ppm");printf("PASS C Square forward hit on provisional creature\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_START;TICKS(2);keys=0;TICKS(3);assert(t->daypage==1&&!t->dayenemy&&!t->dayhits&&!t->daygems);
 for(int pg=1;pg<=3;pg++){TICKS(45);keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(2);keys=0;TICKS(2);}
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(38);keys=0;TICKS(2);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_DOWN;TICKS(1);keys=0;TICKS(1);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_A;TICKS(4);keys=0;TICKS(2);assert(t->dayquakes==1&&t->dayhits==1&&t->dayenemy);shot("build/day-quake.ppm");printf("PASS C Circle proximity quake reaches behind Alice\n");
 // Normal input: yellow pickup, trunk collision, then shore red cap.
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_LEFT;TICKS(15);keys=0;TICKS(2);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;for(int i=0;i<400&&t->z<590;i++)retro_run();keys=0;TICKS(2);
 printf("day gem x%d z%d mask%x\n",t->x,t->z,t->daygems);assert(t->daygems&1);shot("build/day-gem.ppm");printf("CAM gem yaw=%d angle=%d eye=%d,%d,%d blocked=%d\n",t->yaw,t->camangle,t->camx,t->camy,t->camz,t->camblocked);
 if(argc>4&&!strcmp(argv[4],"camera")){
  int px=t->x,pz=t->z,py=t->y,oldangle=t->camangle,initialyaw=t->yaw,corrected=0,maxstep=0;
  assert(t->camblocked&&t->camangle!=t->yaw&&camera_clearance2(t,530)>=427.0*427.0&&!t->overflow);
  shot("build/day-camera-approach.ppm");
  printf("PASS near trunk camera finds clear sight ray while requested yaw stays %d\n",initialyaw);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_R;
  int j=0,oldyaw=initialyaw;
  for(int budget=0;j<128&&budget<144;budget++){
   TICKS(1);int delta=(t->yaw-oldyaw)&4095,step=angdiff(t->camangle,oldangle);
   if(step>maxstep)maxstep=step;oldangle=t->camangle;oldyaw=t->yaw;
   if((delta!=0&&delta!=32)||t->x!=px||t->z!=pz||t->y!=py||t->overflow)printf("CAM orbit state j=%d delta=%d position=%d,%d,%d expected=%d,%d,%d overflow=%u\n",j,delta,t->x,t->y,t->z,px,py,pz,t->overflow);
   assert((delta==0||delta==32)&&t->x==px&&t->z==pz&&t->y==py&&!t->overflow);
   double c=camera_clearance2(t,530);if(c<427.0*427.0||step>96)printf("CAM orbit clearance j=%d step=%d d2=%.0f requested=%d actual=%d\n",j,step,c,t->yaw,t->camangle);
   assert(c>=427.0*427.0&&step<=96);
   if(!delta)continue;
   j++;if(t->camangle!=t->yaw)corrected++;
   if(j%16==0){char file[64];snprintf(file,sizeof file,"build/day-camera-orbit-%03d.ppm",j);shot(file);}
  }
  assert(j==128);
  keys=0;TICKS(48);int settledyaw=t->yaw;
  printf("CAM after release yaw=%d angle=%d pos=%d,%d,%d corrected=%d maxstep=%d\n",settledyaw,t->camangle,t->x,t->y,t->z,corrected,maxstep);
  assert(angdiff(settledyaw,initialyaw)<=64&&t->x==px&&t->z==pz&&corrected>0&&camera_clearance2(t,530)>=427.0*427.0);
  printf("PASS near-trunk 128-step orbit: %d corrected angles, max step %d, no player movement or overflow\n",corrected,maxstep);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_SELECT;TICKS(2);keys=0;TICKS(12);
  assert(t->zoom&&t->x==px&&t->z==pz&&camera_clearance2(t,380)>=427.0*427.0&&!t->overflow);shot("build/day-camera-zoom.ppm");printf("CLIP zoom camera %d,%d,%d angle=%d clipped=%u ground=%u emitted=%u screen=%u\n",t->camx,t->camy,t->camz,t->camangle,t->dayclip,t->daylandclip,t->dayclipemit,t->dayscreenclip);assert(t->daylandclip>0&&t->dayclipemit>0&&t->dayscreenclip>0);printf("PASS near-trunk ground intersects near plane and oversized screen geometry is clipped\n");
  printf("PASS near-trunk zoom preserves clear ray and position\n");
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_SELECT;TICKS(2);keys=0;TICKS(12);assert(!t->zoom);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(70);keys=0;TICKS(12);
  printf("CAM departing pos=%d,%d,%d yaw=%d angle=%d blocked=%d\n",t->x,t->y,t->z,t->yaw,t->camangle,t->camblocked);
  assert(t->x>px+600&&abs(t->z-pz)<150&&t->yaw==settledyaw&&t->camangle==t->yaw&&!t->camblocked&&!t->overflow);
  shot("build/day-camera-recovered.ppm");
  printf("PASS departing trunk restores requested camera and normal rightward movement\n");
  retro_unload_game();retro_deinit();dlclose(h);return 0;
 }

 col0=t->collisions;keys=1u<<RETRO_DEVICE_ID_JOYPAD_LEFT;TICKS(25);keys=0;TICKS(2);assert(t->collisions>col0);printf("PASS C daylight gem and tree collision\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;for(int i=0;i<500&&t->x<610;i++)retro_run();keys=0;TICKS(2);assert(t->x>=610&&t->y==0);shot("build/day-shore.ppm");
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(14);keys=0;TICKS(20);
 printf("day cap x%d z%d y%d landings%u\n",t->x,t->z,t->y,t->daymushlands);
 assert(t->y==-68&&t->daymushlands==1);shot("build/day-red-cap.ppm");printf("PASS C jump onto red cap from shore\n");
 // The cap's first contact reveals the documented ride invitation.
 assert(t->daypage==4&&t->dayinvited&&!t->dayriding);
 int px=t->x,pz=t->z;keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(10);keys=0;TICKS(40);assert(t->x==px&&t->z==pz&&t->daypage==4);shot("build/day-ride-invite.ppm");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(2);keys=0;TICKS(3);assert(!t->daypage&&t->y==-68&&t->dayinvited);assert(t->hazelevel==0&&t->hazecutoff==2640&&t->hazecolumns==0&&t->hazetiles>0);printf("PASS C ride invitation and input lock on cap\n");
 f0=t->frames;maxpoly=t->polys;for(int i=0;i<600;i++){retro_run();if(t->polys>maxpoly)maxpoly=t->polys;}assert(t->frames>=f0+100&&t->overflow==0);printf("PASS C daylight 600 VBlanks updates %u max polygons %u overflow %u\n",t->frames-f0,maxpoly,t->overflow);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(1);keys=0;TICKS(5);assert(t->dayriding==1&&t->dayboosts==1&&t->y<-148);shot("build/day-ride-catch.ppm");printf("PASS C boosted cap jump catches flying creature\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_LEFT;for(int i=0;i<220&&t->dayridetick<100;i++)retro_run();keys=0;TICKS(2);assert(t->dayriding==1&&t->x>=960&&t->z>=800);shot("build/day-ride-flight.ppm");printf("HAZE early tick=%u level=%u cutoff=%u columns=%u tiles=%u\n",t->dayridetick,t->hazelevel,t->hazecutoff,t->hazecolumns,t->hazetiles);
 unsigned hzprev=t->hazelevel,cutprev=t->hazecutoff,hzchanges=0,hzstep=0,flightmax=t->polys;
 unsigned flybins=0,flymax=0,flysamples=0;int flymin=10000,flyhi=-10000,flyspanmin=10000,flyspanmax=0,lastfly=-1;
 for(int i=0;i<420&&t->dayridetick<400;i++){retro_run();
  assert(t->hazelevel>=hzprev&&t->hazecutoff<=cutprev&&t->hazelevel<=4096&&!t->overflow);
  unsigned step=t->hazelevel-hzprev;if(step){hzchanges++;if(step>hzstep)hzstep=step;}
  hzprev=t->hazelevel;cutprev=t->hazecutoff;if(t->polys>flightmax)flightmax=t->polys;
  if(t->dayriding==1&&t->flypolys){
   assert(t->flygrip==0&&t->flywings==3&&t->flyhash&&t->flyphase>=0&&t->flyphase<4096);
   if(t->flyphase!=lastfly){
    lastfly=t->flyphase;flysamples++;
    if(t->flytip<flymin)flymin=t->flytip;if(t->flytip>flyhi)flyhi=t->flytip;
    if(t->flyspan<flyspanmin)flyspanmin=t->flyspan;if(t->flyspan>flyspanmax)flyspanmax=t->flyspan;
    if(t->flypolys>flymax)flymax=t->flypolys;
    unsigned bin=(unsigned)t->flyphase>>9;
    if(!(flybins&(1u<<bin))){char name[80];snprintf(name,sizeof name,"build/day-fly-pose-%u.ppm",bin);shot(name);
     printf("FLY pose %u phase=%d tip=%d span=%d polys=%u grip=%d wings=%u hash=%08x\n",bin,t->flyphase,t->flytip,t->flyspan,t->flypolys,t->flygrip,t->flywings,t->flyhash);flybins|=1u<<bin;}
   }
  }
 }
 assert(t->dayriding==1&&t->y<-420&&t->hazelevel==4096&&t->hazecutoff==720&&hzchanges>20&&hzstep<300);
 assert(flybins==255&&flysamples>=30&&flymin<-160&&flyhi>160&&flyspanmax>350&&flyspanmin<200&&flymax<90);
 printf("FLY %u distinct update samples, eight phase bins, tip %d..%d span %d..%d max polygons %u, exact grip\n",flysamples,flymin,flyhi,flyspanmin,flyspanmax,flymax);
 printf("HAZE transition %u updates maximum step %u of 4096, max polygons %u\n",hzchanges,hzstep,flightmax);shot("build/day-ride-islands.ppm");printf("HAZE flight tick=%u level=%u cutoff=%u columns=%u tiles=%u\n",t->dayridetick,t->hazelevel,t->hazecutoff,t->hazecolumns,t->hazetiles);printf("PASS C attached flight toward islands under normal input\n");
 for(int i=0;i<200&&t->dayridetick<545;i++)retro_run();assert(t->dayriding==2&&t->x==1840&&t->z==1600);shot("build/day-ride-release.ppm");printf("PASS C release above first island\n");
 for(int i=0;i<180&&!t->dayrides;i++)retro_run();TICKS(3);assert(!t->dayriding&&t->dayrides==1&&t->dayislandlands==1&&t->x==1840&&t->z==1600&&t->y==-230&&(t->daygems&8)&&t->dayridetick==600);shot("build/day-island-land.ppm");printf("FERNS landing mask=%x polys=%u far=%u camera=%d,%d,%d\n",t->fernmask,t->fernpolys,t->farislets,t->camx,t->camy,t->camz);printf("PASS C first island touchdown and fourth crystal\n");
 if(argc>4&&!strcmp(argv[4],"horizon")){
  int px=t->x,py=t->y,pz=t->z,oldyaw=t->yaw,baseyaw=t->yaw,j=0,wraps=0,pagecross=0,twopackets=0;
  unsigned oldoffset=t->dayhorizon,gems=t->daygems,collisions=t->collisions,shoreviews=0,openviews=0,colmax=0,orbitmax=t->polys,fernunion=t->fernmask,fernmax=t->fernpolys,farmax=t->farislets;
  assert(oldoffset==(((baseyaw>>3)+512-56)&511));
  shot("build/day-horizon-orbit-000.ppm");printf("WATER fades %08x %08x %08x %08x strips=%u\n",t->waterfadehash[0],t->waterfadehash[1],t->waterfadehash[2],t->waterfadehash[3],t->waterfadestrips);
  assert(t->hazelevel==4096&&t->hazecutoff==720&&t->columnhash&&t->hazecolumns>0);printf("HAZE level=%u cutoff=%u columns=%u tiles=%u hash=%08x\n",t->hazelevel,t->hazecutoff,t->hazecolumns,t->hazetiles,t->columnhash);printf("ISLAND side=%08x support=%08x\n",t->islandsidehash,t->islandsupport);assert(t->islandsidehash&&t->islandsupport==0xffffffffu);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_R;
  for(int budget=0;j<128&&budget<144;budget++){
   TICKS(1);int delta=(t->yaw-oldyaw)&4095;oldyaw=t->yaw;
   assert((delta==0||delta==32)&&t->camangle==t->yaw&&t->x==px&&t->y==py&&t->z==pz&&t->daygems==gems&&t->collisions==collisions&&!t->overflow);
   unsigned offset=((t->yaw>>3)+512-56)&511,packets=(offset%256+112>256)?2:1;
   assert(t->dayhorizon==offset&&t->dayhorizonpackets==packets);
   assert(t->hazelevel==4096&&t->hazecutoff==720&&t->columnhash==0x59312910u&&t->islandsupport==0xffffffffu);
   if(!delta)continue;
   if(t->hazetiles)shoreviews++;else openviews++;
   if(t->hazecolumns>colmax)colmax=t->hazecolumns;
   if(t->polys>orbitmax)orbitmax=t->polys;fernunion|=t->fernmask;if(t->fernpolys>fernmax)fernmax=t->fernpolys;if(t->farislets>farmax)farmax=t->farislets;
   if(offset<oldoffset)wraps++;
   if((offset>>8)!=(oldoffset>>8))pagecross++;
   if(packets==2)twopackets++;
   assert(offset==((oldoffset+4)&511));oldoffset=offset;j++;
   if(j%16==0){char file[64];snprintf(file,sizeof file,"build/day-horizon-orbit-%03d.ppm",j);shot(file);}
  }
  assert(j==128&&t->yaw==baseyaw&&t->dayhorizon==(((baseyaw>>3)+512-56)&511)&&wraps==1&&pagecross==2&&twopackets>0);
  assert(shoreviews>0&&openviews>0&&colmax==3);
  printf("FERNS orbit union=%x max=%u far=%u\n",fernunion,fernmax,farmax);printf("HAZE orbit %u shore views, %u open views, max %u forms, max polygons %u\n",shoreviews,openviews,colmax,orbitmax);
  printf("PASS C horizon 128 orbit increments, %d full wraps, %d page crossings, %d split-page views; position/gems/collision preserved\n",wraps,pagecross,twopackets);
  keys=0;TICKS(4);
  // Release may leave one normal pad-latch increment. A brief opposite
  // controller pulse brings the requested angle back without editing RAM.
  for(int tries=0;t->yaw!=baseyaw&&tries<8;tries++){
   int diff=((t->yaw-baseyaw+2048)&4095)-2048;keys=1u<<(diff>0?RETRO_DEVICE_ID_JOYPAD_L:RETRO_DEVICE_ID_JOYPAD_R);
   TICKS(1);keys=0;TICKS(4);
  }
  assert(t->yaw==baseyaw&&t->dayhorizon==(((baseyaw>>3)+512-56)&511)&&t->x==px&&t->y==py&&t->z==pz&&!t->overflow);
  TICKS(4);shot("build/day-horizon-orbit-settled.ppm");
  printf("PASS C horizon settles at original yaw %d, offset %u, pages %u after wrap\n",t->yaw,t->dayhorizon,t->dayhorizonpackets);

  retro_unload_game();retro_deinit();dlclose(h);return 0;
 }

 // Native adjacent-island traversal: align the camera, then jump the gap.
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_L;TICKS(16);keys=0;TICKS(2);assert(t->yaw==0&&t->dayisland==1);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(12);keys=0;TICKS(2);assert(t->y==-230&&t->dayisland==1&&!t->daykeys);shot("build/day-key-launch.ppm");
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(22);keys=0;TICKS(12);
 printf("key island x%d z%d y%d index%u keys%u lands%u\n",t->x,t->z,t->y,t->dayisland,t->daykeys,t->dayislandlands);
 assert(t->dayisland==2&&t->y==-180&&t->dayislandlands==2);shot("build/day-key-island.ppm");printf("PASS C jump across gap to adjacent key island\n");
 assert(t->daykeys==1&&t->daykeypickups==1);TICKS(45);assert(t->daykeys==1&&t->daykeypickups==1);shot("build/day-key-hud.ppm");printf("PASS C unique local key pickup and HUD count\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_LEFT;TICKS(3);keys=0;TICKS(2);
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_LEFT)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(22);keys=0;TICKS(12);
 printf("return island x%d z%d y%d index%u lands%u\n",t->x,t->z,t->y,t->dayisland,t->dayislandlands);
 assert(t->dayisland==1&&t->y==-230&&t->dayislandlands==3&&t->daykeys==1);shot("build/day-key-return.ppm");printf("PASS C return jump to first island retains key\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_LEFT;for(int i=0;i<200&&t->x>1690;i++)retro_run();keys=0;TICKS(2);assert(t->dayisland==1&&t->y==-230);
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_LEFT)|(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(11);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_LEFT;TICKS(8);keys=0;TICKS(13);
 printf("west island x%d z%d y%d index%u lands%u\n",t->x,t->z,t->y,t->dayisland,t->dayislandlands);
 assert(t->dayisland==4&&t->y==-270&&t->dayislandlands==4&&t->daykeys==1);shot("build/day-west-island.ppm");printf("PASS C westward jump to third local cap\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_LEFT;TICKS(35);keys=0;TICKS(45);assert(t->dayfalls>=1&&t->y==0&&t->daykeys==1);printf("PASS C local void safety reset (provisional)\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_START;TICKS(2);keys=0;TICKS(3);assert(t->daypage==1&&!t->dayinvited&&!t->dayriding&&!t->dayrides&&!t->dayislandlands&&!t->dayboosts&&!t->daykeys&&!t->daykeypickups);printf("PASS C ride state resets with stage\n");
 // The source returns to the main shore before walking behind the tree.
 for(int pg=1;pg<=3;pg++){TICKS(45);keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(2);keys=0;TICKS(2);}
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;for(int i=0;i<600&&t->z<840;i++)retro_run();keys=0;TICKS(2);
 assert(t->x==0&&t->y==0&&t->z>=840);shot("build/day-nest-approach.ppm");
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_LEFT)|(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(10);keys=0;TICKS(27);
 printf("day ledge x%d z%d y%d nest%u\n",t->x,t->z,t->y,t->dayneststate);
 assert(t->y==-55&&!t->dayneststate);shot("build/day-nest-ledge.ppm");printf("PASS C jump onto branch-side ledge behind tree\n");
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_LEFT)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(11);keys=0;
 for(int i=0;i<160&&!t->dayneststate;i++)retro_run();assert(t->dayneststate==1&&t->daynestlands==1&&t->y==-138);
 shot("build/day-nest-red.ppm");printf("PASS C landing on red lobes triggers local effect\n");
 for(int i=0;i<100&&t->daynesttick<70;i++)retro_run();assert(t->dayneststate==1&&t->daynesttick>=70);shot("build/day-nest-effect.ppm");
 for(int i=0;i<150&&t->dayneststate!=2;i++)retro_run();TICKS(25);
 printf("nest clear x%d z%d y%d state%u lands%u clears%u\n",t->x,t->z,t->y,t->dayneststate,t->daynestlands,t->daynestclears);
 assert(t->dayneststate==2&&t->daynestclears==1&&t->daynestlands>=2&&t->y==-85);shot("build/day-nest-empty.ppm");printf("PASS C white crescent effect and empty wicker opening\n");
 // Orbit to see the branch from the same general side as C.
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_L;TICKS(48);keys=0;TICKS(3);assert(t->yaw==2560&&t->y==-85&&t->dayneststate==2);shot("build/day-nest-orbit.ppm");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_R;TICKS(48);keys=0;TICKS(2);assert(t->yaw==0&&t->y==-85);printf("PASS C empty nest persists during camera orbit\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;for(int i=0;i<180&&t->x<70;i++)retro_run();keys=0;TICKS(25);assert(t->y==0&&t->dayneststate==2);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;for(int i=0;i<600&&t->z<2050;i++)retro_run();keys=0;TICKS(2);assert(t->z>=2050&&!t->dayfalls);shot("build/day-hill-approach.ppm");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;for(int i=0;i<180&&t->x<120;i++)retro_run();keys=0;TICKS(2);
 assert(t->daygems&16);
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT)|(1u<<RETRO_DEVICE_ID_JOYPAD_UP);for(int i=0;i<200&&t->x<300;i++)retro_run();keys=0;TICKS(2);
 printf("hill center x%d z%d y%d mask%x seen%u\n",t->x,t->z,t->y,t->daygems,t->dayhillseen);
 assert((t->daygems&48)==48&&t->dayhillseen&&t->y<-80);shot("build/day-hill-center.ppm");
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT)|(1u<<RETRO_DEVICE_ID_JOYPAD_UP);for(int i=0;i<200&&t->x<420;i++)retro_run();keys=0;TICKS(3);
 printf("hill end x%d z%d y%d mask%x\n",t->x,t->z,t->y,t->daygems);
 assert((t->daygems&112)==112&&!t->dayfalls);shot("build/day-hill-gems.ppm");printf("PASS C behind-tree route and three yellow mound crystals\n");
 // This is a separate cold main-shore route after the stage reset, not the
 // prior floating island key. C shows key 1 near the bone and key 2 on grass.
 assert(!t->daykeys&&!t->daykeymask&&!t->daykeypickups);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;for(int i=0;i<500&&t->z<3080;i++)retro_run();keys=0;TICKS(2);
 assert(t->y==0&&t->z>=3080&&!t->daykeys);shot("build/day-bone-approach.ppm");
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(22);keys=0;TICKS(10);
 printf("bone x%d z%d y%d keys%u mask%x land%u page%u\n",t->x,t->z,t->y,t->daykeys,t->daykeymask,t->daybonelands,t->daypage);
 assert(t->y==-30&&t->daybonelands==1&&t->daykeys==1&&t->daykeymask==2&&t->daykeypickups==1);shot("build/day-bone-key.ppm");
 printf("PASS C cold shore-to-bone key collection count 1\n");
 assert(t->daypage==5);int bz=t->z;
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(22);keys=0;TICKS(12);
 printf("skull bank x%d z%d y%d key%u seen%u\n",t->x,t->z,t->y,t->daykeys,t->dayskullseen);
 assert(t->z>bz&&t->dayskullseen&&t->y==0&&t->daykeys==1);shot("build/day-skull-approach.ppm");printf("PASS C key caption permits moving and jump to skull bank\n");
 col0=t->collisions;keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(25);keys=0;TICKS(15);
 assert(t->collisions>col0&&t->daykeys==1&&t->daykeymask==2);shot("build/day-skull-eye.ppm");printf("PASS C attempted eye approach leaves unverified socket key untouched\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;for(int i=0;i<350&&t->x<980;i++)retro_run();keys=0;TICKS(2);assert(t->x>=980&&t->daykeys==1);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;for(int i=0;i<400&&t->z<4100;i++)retro_run();keys=0;TICKS(4);
 printf("grass key x%d z%d y%d keys%u mask%x pickups%u\n",t->x,t->z,t->y,t->daykeys,t->daykeymask,t->daykeypickups);
 assert(t->y==0&&t->daykeys==2&&t->daykeymask==6&&t->daykeypickups==2&&!t->dayfalls);shot("build/day-grass-key.ppm");TICKS(55);assert(t->daykeys==2&&t->daykeypickups==2);printf("PASS C second observed grass key and no duplicate on idle\n");
 // Local optional encounter: approach the side meadow and observe health.
 assert(t->dayhp==5&&t->dayfoehp==2&&!t->daydamage);
 int gx=t->x,gz=t->z;
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_R;TICKS(32);keys=0;TICKS(2);assert(t->yaw==1024);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(22);keys=0;TICKS(2);
 assert(t->x==gx+242&&t->z==gz&&t->dayfoestate==1&&t->dayhp==5);shot("build/day-foe-approach.ppm");
 printf("PASS C meadow opponent winds up with keys retained\n");
 for(int h=4;h>=2;h--){
  for(int i=0;i<800&&t->dayhp>h;i++)retro_run();
  assert(t->dayhp==h&&t->daydamage==5-h&&t->dayinvuln&&t->daykeys==2);
  TICKS(5);if(h==4)shot("build/day-health4.ppm");if(h==3)shot("build/day-health3.ppm");if(h==2)shot("build/day-health2.ppm");
  TICKS(7);assert(t->dayhp==h&&t->daydamage==5-h);
  printf("PASS C one damage per enemy swing and immunity, HUD %d/5\n",h);
 }
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_Y;TICKS(1);keys=0;TICKS(2);
 assert(t->dayfoehp==2&&!t->dayfoehits);printf("PASS C side-facing slash misses meadow opponent\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_A;TICKS(1);keys=0;TICKS(2);
 assert(t->dayfoehp==1&&t->dayfoehits==1&&t->dayfoestate==2&&t->dayhp==2);
 shot("build/day-foe-recoil.ppm");printf("PASS C Circle proximity hit interrupts attack\n");
 TICKS(20);keys=1u<<RETRO_DEVICE_ID_JOYPAD_LEFT;TICKS(1);keys=0;TICKS(2);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_Y;TICKS(1);keys=0;TICKS(5);
 assert(!t->dayfoehp&&t->dayfoehits==2&&t->dayfoestate==3&&t->dayhp==2);shot("build/day-foe-fragments.ppm");
 printf("PASS C forward Square hit defeats local foe with fragments\n");
 TICKS(90);assert(t->dayhp==2&&t->daydamage==3&&t->dayfoephase==45&&t->daykeys==2);shot("build/day-foe-cleared.ppm");
 printf("PASS C cleared opponent cannot deal more damage or duplicate keys\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(1);keys=0;TICKS(1);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_DOWN;TICKS(22);keys=0;TICKS(2);assert(t->x==gx&&t->z==gz&&t->dayhp==2);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_L;TICKS(32);keys=0;TICKS(2);assert(t->yaw==0);

 // The source shows a continuous grass-to-red-cap ascent after key 2.
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;for(int i=0;i<300&&t->z<4480;i++)retro_run();keys=0;TICKS(2);
 assert(t->y==0&&t->daykeys==2&&!t->dayfalls);shot("build/day-cliff-approach.ppm");
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(15);keys=0;TICKS(18);
 printf("cliff cap1 x%d z%d y%d mask%x lands%u\n",t->x,t->z,t->y,t->daycliffmask,t->dayclifflands);
 assert(t->y==-60&&t->daycliffmask==1&&t->dayclifflands==1&&!t->dayfalls);shot("build/day-cliff-cap1.ppm");printf("PASS C first red cap landing after skull route\n");
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(22);keys=0;TICKS(10);
 printf("cliff cap2 x%d z%d y%d mask%x lands%u\n",t->x,t->z,t->y,t->daycliffmask,t->dayclifflands);
 assert(t->y==-145&&t->daycliffmask==3&&t->dayclifflands==2&&!t->dayfalls);shot("build/day-cliff-cap2.ppm");printf("PASS C second glowing cap landing\n");
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(22);keys=0;TICKS(10);
 printf("cliff cap3 x%d z%d y%d mask%x lands%u\n",t->x,t->z,t->y,t->daycliffmask,t->dayclifflands);
 assert(t->y==-235&&t->daycliffmask==7&&t->dayclifflands==3&&!t->dayfalls);shot("build/day-cliff-cap3.ppm");printf("PASS C third cap landing above blue cliff\n");
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(22);keys=0;TICKS(12);
 printf("cliff terrace x%d z%d y%d seen%u\n",t->x,t->z,t->y,t->daycliffseen);
 assert(t->y==-310&&t->daycliffseen&&t->daykeys==2&&!t->dayfalls);shot("build/day-cliff-terrace.ppm");printf("PASS C jump from upper cap to elevated key terrace\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;for(int i=0;i<150&&t->z<5480;i++)retro_run();keys=0;TICKS(2);
 printf("cliff key x%d z%d y%d keys%u mask%x\n",t->x,t->z,t->y,t->daykeys,t->daykeymask);
 assert(t->y==-310&&t->daykeys==3&&t->daykeymask==14&&t->daykeypickups==3&&!t->dayfalls);shot("build/day-cliff-key.ppm");
 TICKS(50);assert(t->daykeys==3&&t->daykeypickups==3&&!t->overflow);printf("PASS C third observed key and unique pickup on high terrace\n");
 // Continuous route along the upper terrace toward three tall nest creatures.
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;for(int i=0;i<150&&t->z<5570;i++)retro_run();keys=0;TICKS(2);assert(t->y==-310);
 // At this slow terrace, 220 real VBlanks can finish just before
 // the last movement update. Bound actual simulation and real time.
 assert(t->x==1001&&t->z>=5570&&t->z<=5605&&t->y==-310);
 unsigned birdapproach0=t->frames,birdapproachblanks=0;
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;
 while(t->x<1480&&birdapproachblanks<250){retro_run();birdapproachblanks++;}
 keys=0;printf("bird approach move: %u VBlanks, %u simulation updates, x%d z%d y%d\n",birdapproachblanks,t->frames-birdapproach0,t->x,t->z,t->y);
 assert(t->x==1485&&t->frames-birdapproach0>=44&&t->frames-birdapproach0<=46);
 TICKS(2);
 printf("bird approach x%d z%d y%d seen%u keys%u lower%x falls%u\n",t->x,t->z,t->y,t->daybirdseen,t->daykeys,t->daybirdlower,t->dayfalls);
 assert(t->daybirdseen&&t->daykeys==3&&!t->daybirdlower&&!t->dayfalls);shot("build/day-bird-standing.ppm");printf("PASS C tall nest forms approached with three carried ground-route keys\n");
 for(int n=0;n<3;n++){
  unsigned k=4+n;keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;for(int i=0;i<160&&t->daykeys<k;i++)retro_run();keys=0;TICKS(65);
  printf("bird %d x%d z%d y%d keys%u mask%x lower%x\n",n,t->x,t->z,t->y,t->daykeys,t->daykeymask,t->daybirdlower);
  assert(t->y==-310&&t->daykeys==k&&t->daykeypickups==k&&t->daybirdlower==((1u<<(n+1))-1)&&!t->dayfalls&&!t->overflow);
  if(n==0)shot("build/day-bird-key4.ppm");if(n==1)shot("build/day-bird-key5.ppm");if(n==2)shot("build/day-bird-key6.ppm");
  printf("PASS C unique local nest key %u and lowered head\n",k);
 }
 assert(t->daykeymask==126&&t->daybirdlower==7);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;for(int i=0;i<150&&t->x<2250;i++)retro_run();keys=0;TICKS(2);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(1);keys=0;TICKS(30);
 printf("bird head x%d z%d y%d lands%u\n",t->x,t->z,t->y,t->daybirdlands);
 assert(t->y==-400&&t->daybirdlands==1&&t->daykeys==6&&!t->dayfalls);shot("build/day-bird-head.ppm");printf("PASS C jump onto lowered broad head platform after nest key sequence\n");
 // Ascend the second and third broad heads from their conservative edges.
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_LEFT;for(int i=0;i<100&&t->x>2180;i++)retro_run();keys=0;TICKS(2);assert(t->y==-400);
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_LEFT)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(22);keys=0;TICKS(12);
 printf("head middle x%d z%d y%d lands%u\n",t->x,t->z,t->y,t->daybirdlands);
 assert(t->y==-464&&t->daybirdlands==2&&!t->dayfalls);shot("build/day-bird-head-middle.ppm");printf("PASS C second head platform reached by jump\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_LEFT;for(int i=0;i<100&&t->x>1870;i++)retro_run();keys=0;TICKS(2);assert(t->y==-464);
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_LEFT)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(22);keys=0;TICKS(12);
 printf("head high x%d z%d y%d lands%u\n",t->x,t->z,t->y,t->daybirdlands);
 assert(t->y==-528&&t->daybirdlands==3&&!t->dayfalls);shot("build/day-bird-head-high.ppm");printf("PASS C third highest head reached by jump\n");
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(22);keys=0;TICKS(12);
 printf("exit ledge x%d z%d y%d seen%u lands%u\n",t->x,t->z,t->y,t->dayexitseen,t->dayexitland);
 assert(t->y==-600&&t->dayexitseen&&t->dayexitland==1&&t->daykeys==6&&!t->dayfalls);shot("build/day-exit-ledge.ppm");printf("PASS C high grass ledge above three lowered heads\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;for(int i=0;i<150&&t->z<5980;i++)retro_run();keys=0;TICKS(2);
 assert(t->daykeys==6&&!t->dayexitentered&&t->y==-600);shot("build/day-exit-approach.ppm");
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(15);keys=0;TICKS(2);
 printf("exit key x%d z%d y%d keys%u mask%x entered%u\n",t->x,t->z,t->y,t->daykeys,t->daykeymask,t->dayexitentered);
 assert(t->daykeys==7&&t->daykeymask==254&&t->daykeypickups==7&&t->dayexitentered&&!t->dayfalls);shot("build/day-exit-key.ppm");printf("PASS C seventh observed key collected by jumping into orange aperture\n");
 TICKS(30);keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(40);keys=0;TICKS(2);
 assert(t->z==6210&&t->y==-600&&t->daykeys==7&&t->scene==3&&!t->overflow);shot("build/day-exit-limit.ppm");printf("PASS C local alcove ends without invented destination or duplicate key\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_START;TICKS(2);keys=0;TICKS(3);assert(!t->dayneststate&&!t->daynestclears&&!t->daynestlands&&!t->dayhillseen&&!t->daygems&&!t->daykeys&&!t->daykeymask&&!t->daybonelands&&!t->dayskullseen&&!t->dayclifflands&&!t->daycliffmask&&!t->daycliffseen&&!t->daybirdlands&&!t->daybirdseen&&!t->daybirdlower&&!t->dayexitseen&&!t->dayexitentered&&!t->dayexitland);assert(t->dayhp==5&&t->dayfoehp==2&&!t->daydamage&&!t->dayfoehits&&!t->dayfoestate);printf("PASS C nest/mound reset, health and local foe restored\n");
 // Model inspection via ordinary controller inputs; no change to position/keys.
 for(int pg=1;pg<=3;pg++){TICKS(45);keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(2);keys=0;TICKS(2);}
 int mx=t->x,mz=t->z;keys=1u<<RETRO_DEVICE_ID_JOYPAD_SELECT;TICKS(1);keys=0;TICKS(2);
 if(argc>4&&!strcmp(argv[4],"humanphase")){
  // Equal visible idle phase, not forced pose memory. Same root & heading.
  for(int angle=0;angle<8;angle++){
   if(angle){keys=1u<<RETRO_DEVICE_ID_JOYPAD_R;TICKS(16);keys=0;TICKS(2);}
   unsigned left=2400;
   while((t->modelhair!=4||(((t->frames-1)*154)&4095)>1024||t->modelblink||(t->frames+114)%115<5||(t->frames+114)%115>100)&&left--)TICKS(1);
   assert(left&&t->yaw==angle*512&&t->heading==0&&t->x==mx&&t->z==mz&&t->modelhair==4&&!t->modelblink&&!t->overflow);
   char file[80];snprintf(file,sizeof file,"build/humanphase-%d.ppm",angle);shot(file);
   printf("HUMANPHASE %d yaw %d heading %d root %d %d %d hair %d blink %d hp %u overflow %u polys %u\n",angle,t->yaw,t->heading,t->x,t->y,t->z,t->modelhair,t->modelblink,t->dayhp,t->overflow,t->polys);
  }
  printf("PASS HUMANPHASE eight actual equal-phase orbit angles\n");
  retro_unload_game();retro_deinit();dlclose(h);return 0;
 }
 if(argc>4&&!strcmp(argv[4],"humanphaseexact")){
  // Equal visible idle phase, not forced pose memory. Same root & heading.
  for(int angle=0;angle<8;angle++){
   if(angle){keys=1u<<RETRO_DEVICE_ID_JOYPAD_R;TICKS(16);keys=0;TICKS(2);}
   // Absolute frame floor removes distant collectible phase drift between
   // renders with different GPU submission costs; actual controller orbit.
   unsigned target=16000+angle*100;
   assert(t->frames<target);TICKS(target-t->frames);
   unsigned left=2400;
   while((t->modelhair!=4||(((t->frames-1)*154)&4095)>1024||t->modelblink||(t->frames+114)%115<5||(t->frames+114)%115>100)&&left--)TICKS(1);
   assert(left&&t->yaw==angle*512&&t->heading==0&&t->x==mx&&t->z==mz&&t->modelhair==4&&!t->modelblink&&!t->overflow);
   char file[80];snprintf(file,sizeof file,"build/humanexact-%d.ppm",angle);shot(file);
   printf("HUMANEXACT %d frame %u yaw %d heading %d root %d %d %d hair %d blink %d hp %u overflow %u polys %u\n",angle,t->frames,t->yaw,t->heading,t->x,t->y,t->z,t->modelhair,t->modelblink,t->dayhp,t->overflow,t->polys);
  }
  printf("PASS HUMANEXACT eight actual equal absolute-frame orbit angles\n");
  retro_unload_game();retro_deinit();dlclose(h);return 0;
 }
 if(argc>4&&!strcmp(argv[4],"humanwalk")){
  assert(t->frames<16000);TICKS(16000-t->frames);
  #define HW_SHOT(tag,k) do{char file[80];snprintf(file,sizeof file,"build/humanwalk-%s-%02d.ppm",tag,k);shot(file);printf("HUMANWALK %s %d frame %u root %d %d %d yaw %d heading %d jump %u land %u hp %u overflow %u polys %u\n",tag,k,t->frames,t->x,t->y,t->z,t->yaw,t->heading,t->jumps,t->landings,t->dayhp,t->overflow,t->polys);}while(0)
  HW_SHOT("idle",0);
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;
  for(int j=1;j<=16;j++){TICKS(1);HW_SHOT("stride",j);}
  keys=0;TICKS(10);HW_SHOT("stop",0);
  keys=(1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);
  for(int j=1;j<=12;j++){TICKS(1);HW_SHOT("jump",j);}
  keys=0;TICKS(45);HW_SHOT("land",0);
  assert(!t->overflow&&t->dayhp==5&&t->y==0);
  printf("PASS HUMANWALK actual stride and jump local path\n");
  retro_unload_game();retro_deinit();dlclose(h);return 0;
  #undef HW_SHOT
 }
 #define POSE(h,b) do {int left=2400;while((t->modelhair/2!=(h)||t->modelblink!=(b)||(!(b)&&((t->frames+114)%115<5||(t->frames+114)%115>100)))&&left--)TICKS(1);assert(left>0&&t->modelhair/2==(h)&&t->modelblink==(b));} while(0)
 POSE(-6,0);
 assert(t->zoom&&t->heading==0&&t->x==mx&&t->z==mz&&!t->overflow);shot("build/day-model-rear.ppm");printf("PASS C revised rear silhouette and Bat in normal zoom\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_R;TICKS(16);keys=0;TICKS(2);
 assert(t->yaw==512&&t->heading==0&&t->x==mx&&t->z==mz&&!t->overflow);POSE(5,0);shot("build/day-model-rear-quarter.ppm");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_R;TICKS(16);keys=0;TICKS(2);
 assert(t->yaw==1024&&t->heading==0&&t->x==mx&&t->z==mz&&!t->overflow);POSE(0,0);shot("build/day-model-side.ppm");printf("PASS C side orbit preserves pose and gameplay state\n");
 // Cover one full idle hair sway cycle; retain the normal orbit state.
 for(int i=0;i<28;i++){
  char path[80];TICKS(1);assert(t->yaw==1024&&t->heading==0&&t->x==mx&&t->z==mz&&!t->overflow);
  snprintf(path,sizeof(path),"build/day-model-side-sway-%02d.ppm",i);shot(path);
 }
 printf("PASS C full idle side sway cycle preserves camera and gameplay state\n");

 keys=1u<<RETRO_DEVICE_ID_JOYPAD_R;TICKS(16);keys=0;TICKS(2);
 assert(t->yaw==1536&&t->heading==0&&t->x==mx&&t->z==mz&&!t->overflow);POSE(-6,0);shot("build/day-model-front-quarter.ppm");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_R;TICKS(16);keys=0;TICKS(2);
 assert(t->yaw==2048&&t->heading==0&&t->x==mx&&t->z==mz&&!t->overflow);
 // Full hair value, not the previous two-value /2 bin, for the frontal
 // silhouette sample. Keep the existing visual acceptance bounds.
 int frontbudget=2400;
 while((t->modelhair!=4||(((t->frames-1)*154)&4095)>1024||t->modelblink||(t->frames+114)%115<5||(t->frames+114)%115>100)&&frontbudget--)TICKS(1);
 assert(frontbudget>0&&t->modelhair==4&&!t->modelblink);
 printf("FRONTPHASE frame %u exact hair %d blink %d\n",t->frames,t->modelhair,t->modelblink);
 shot("build/day-model-front.ppm");printf("PASS C face UV under front orbit\n");printf("PASS C rear and front three-quarter views at 45-degree orbit intervals\n");
 // g_trace.frames increments after drawing; capture both existing expression
 // phases by ordinary idle updates, away from phase boundaries.
 POSE(1,0);shot("build/day-model-face-open.ppm");
 int blink_budget=2400;
 while((t->modelhair/2!=6||!t->modelblink||(t->frames+114)%115<111||(t->frames+114)%115>113)&&blink_budget--)TICKS(1);
 assert(blink_budget>0);shot("build/day-model-face-blink.ppm");
 assert(t->yaw==2048&&t->heading==0&&t->x==mx&&t->z==mz&&!t->overflow);
 printf("PASS C open and closed face phases captured at fixed zoom and position\n");
 #undef POSE

 keys=1u<<RETRO_DEVICE_ID_JOYPAD_Y;TICKS(6);keys=0;TICKS(2);shot("build/day-model-swing.ppm");
 assert(t->dayslashes==1&&t->daykeys==0&&t->x==mx&&t->z==mz&&!t->overflow);printf("PASS C Bat swing preserves logical attack and position\n");

 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT)|(1u<<RETRO_DEVICE_ID_JOYPAD_START);TICKS(2);keys=0;TICKS(3);assert(t->menustate==1);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_X;TICKS(2);keys=0;TICKS(3);assert(t->scene==1&&!t->menustate);shot("build/day-return-a.ppm");printf("PASS C daylight return restores old forest atlas\n");
 // C 6/1/15 genuine selector, independent eclipse and first corridor.
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT)|(1u<<RETRO_DEVICE_ID_JOYPAD_START);TICKS(2);keys=0;TICKS(3);assert(t->menustate==1);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(2);keys=0;TICKS(2);assert(t->menustate==2&&t->menusub==6&&t->menulevel==3);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(1);keys=0;TICKS(1);
 while(t->menuarea!=15){keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(1);keys=0;TICKS(1);}
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_DOWN;TICKS(1);keys=0;TICKS(2);shot("build/moon-selector.ppm");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(2);keys=0;TICKS(3);
 assert(t->scene==4&&!t->menustate&&t->moonphase==1&&t->dayhp==5);printf("PASS C selector 6/1/15 opens eclipse sequence\n");
 #define WAIT_MOON(v) do {unsigned left=8000;while(t->moontick<(v)&&left--)retro_run();assert(t->moontick>=(v));} while(0)
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;WAIT_MOON(170);TICKS(2);assert(t->moonphase==1&&t->x==0&&t->z==0);shot("build/moon-clouds.ppm");printf("PASS C moving clouds and input freeze during eclipse\n");
 keys=0;WAIT_MOON(425);TICKS(2);assert(t->moonphase==2);shot("build/moon-separated.ppm");printf("PASS C native moon and spiral sun separate\n");
 WAIT_MOON(645);TICKS(2);assert(t->moonphase==3);shot("build/moon-aligned.ppm");printf("PASS C celestial alignment and illuminated face\n");
 WAIT_MOON(780);TICKS(2);assert(t->moonphase==4);shot("build/moon-fade.ppm");
 WAIT_MOON(950);TICKS(2);assert(t->moonphase==5&&t->polys==0&&t->x==0&&t->z==0);shot("build/moon-black.ppm");printf("PASS C fade to observed black interval\n");
 WAIT_MOON(1320);TICKS(3);assert(t->moonphase==0&&t->scene==4&&t->dayhp==5&&t->x==0&&t->z==0);shot("build/moon-corridor.ppm");printf("PASS C cutaway returns to playable first stone corridor\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(25);keys=0;TICKS(3);assert(t->x==190&&t->moonwalls>0);shot("build/moon-wall.ppm");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_LEFT;TICKS(19);keys=0;TICKS(2);assert(t->x==0);printf("PASS C corridor wall collision and recovery\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(70);keys=0;TICKS(2);assert(t->z==700&&t->moonzone==0);shot("build/moon-turn.ppm");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_LEFT;TICKS(25);keys=0;TICKS(2);assert(t->x==-250&&t->z==700&&t->moonzone==1&&t->yaw==3072);shot("build/moon-bend.ppm");printf("PASS C traversable local corridor bend and camera turn\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(90);keys=0;TICKS(3);assert(t->x==-1150&&t->moonreached&&t->moonzone==2);shot("build/moon-room.ppm");printf("PASS C first lit stone chamber reached under normal input\n");
 assert(t->moonorbstate==1&&t->dayhp==5);shot("build/moon-orb-approach.ppm");
 unsigned ml=130;while(!t->moonorbhits&&ml--)TICKS(1);
 assert(t->moonorbhits==1&&t->dayhp==4&&t->daydamage==1&&t->moonflash>0&&t->dayinvuln>0);TICKS(8);assert(t->dayhp==4&&t->moonflash>0);shot("build/moon-orb-hit.ppm");printf("PASS C chamber orange luminous hazard and single health loss\n");
 TICKS(54);assert(t->dayhp==4&&t->moonorbhits==1&&t->moonorbstate==3&&!t->moonflash&&!t->dayinvuln);shot("build/moon-orb-rest.ppm");printf("PASS C hazard rebounds, rests at wall and does not repeat damage\n");

 keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(1);keys=0;TICKS(7);assert(t->y<0);shot("build/moon-jump.ppm");TICKS(27);assert(!t->y&&t->moonlands==1);printf("PASS C local corridor jump and landing\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(50);keys=0;TICKS(3);assert(t->x==-1420&&t->scene==4&&!t->overflow);shot("build/moon-limit.ppm");printf("PASS C chamber far wall collision\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_DOWN;TICKS(14);keys=0;TICKS(3);assert(t->x==-1280);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(39);keys=0;TICKS(3);assert(t->z==1090&&t->moonzone==3&&t->yaw==0&&t->moonside);shot("build/moon-side-corridor.ppm");printf("PASS C darker continuation reachable from chamber\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(44);keys=0;TICKS(2);assert(t->moongold&&t->moongoldflash&&t->dayhp==4);shot("build/moon-gold-flash.ppm");printf("PASS C gold object contact produces flash without invented HUD reward\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(100);keys=0;TICKS(3);assert(t->z==2370&&t->moongold&&!t->moongoldflash&&!t->overflow);shot("build/moon-green-relief.ppm");printf("PASS C green relief corridor end and existing health retained\n");
 /* Dedicated late-platform camera and support probe. Actual controller
  * route, same guest state and no direct memory edits. */
 #define MR_ORBIT(label) do{if(argc>4&&!strcmp(argv[4],"moonruin")){int ox=t->x,oy=t->y,oz=t->z,oa=t->yaw,oh=t->dayhp,om=t->moonplatformmask,ol=t->moonplatformlands,ow=t->moonwalls;unsigned peak=0;for(int k=1;k<=128;k++){keys=1u<<RETRO_DEVICE_ID_JOYPAD_R;TICKS(1);if(t->packetbytes>peak)peak=t->packetbytes;printf("RUINPACKET %s %d frame %u root %d %d %d yaw %d mask %u lands %u walls %u hp %u bytes %u drop %u\n",label,k,t->frames,t->x,t->y,t->z,t->yaw,t->moonplatformmask,t->moonplatformlands,t->moonwalls,t->dayhp,t->packetbytes,t->packetdrops);if(k%16==0){char file[80];snprintf(file,sizeof file,"build/moonruin-%s-%03d.ppm",label,k);shot(file);}}keys=0;TICKS(2);assert(t->x==ox&&t->y==oy&&t->z==oz&&t->yaw==oa&&t->dayhp==oh&&t->moonplatformmask==om&&t->moonplatformlands==ol&&t->moonwalls==ow&&!t->overflow);printf("RUINSUMMARY %s peak %u overflow %u\n",label,peak,t->overflow);}}while(0)
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(21);keys=0;TICKS(3);assert(t->x==-1070&&t->z==2370&&t->moonzone==4&&t->yaw==1024&&(t->moonplatformmask&1));shot("build/moon-ruin-entry.ppm");MR_ORBIT("entry");printf("PASS C lateral exit to mossy platforms\n");
 if(argc>4&&!strcmp(argv[4],"moonpillarprobe")){
  #define MP_SHOT(label) do{char file[80];snprintf(file,sizeof file,"build/moonpillar-%s.ppm",label);shot(file);printf("PILLAR %s frame %u root %d %d %d yaw %d heading %d zoom %u hp %u walls %u drop %u\n",label,t->frames,t->x,t->y,t->z,t->yaw,t->heading,t->zoom,t->dayhp,t->moonwalls,t->packetdrops);}while(0)
  for(int k=1;k<=14;k++){keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(1);if(k>=10){char label[32];snprintf(label,sizeof label,"walk-%02d",k);MP_SHOT(label);}}
  keys=0;TICKS(3);assert(t->x==-930&&t->z==2370&&t->y==0);MP_SHOT("idle");
  for(int zoom=0;zoom<2;zoom++){
   for(int k=1;k<=128;k++){keys=1u<<RETRO_DEVICE_ID_JOYPAD_R;TICKS(1);if(k%16==0){char label[32];snprintf(label,sizeof label,"orbit-%d-%03d",zoom,k);MP_SHOT(label);}}
   keys=0;TICKS(2);assert(t->x==-930&&t->z==2370&&t->yaw==1024&&!t->overflow);
   keys=1u<<RETRO_DEVICE_ID_JOYPAD_SELECT;TICKS(2);keys=0;TICKS(2);
  }
  unsigned walls=t->moonwalls;keys=1u<<RETRO_DEVICE_ID_JOYPAD_LEFT;TICKS(12);keys=0;TICKS(3);
  assert(t->x==-930&&t->z==2370&&t->moonwalls==walls+12);MP_SHOT("blocked");
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(5);keys=0;TICKS(2);assert(t->x==-930&&t->z==2320);MP_SHOT("retreat");
  printf("PASS PILLAR actual edge traversal, 256 orbit steps, blocked approach and retreat\n");retro_unload_game();retro_deinit();dlclose(h);return 0;
  #undef MP_SHOT
 }

 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(60);keys=0;TICKS(3);assert(t->x==-650&&t->y==0);shot("build/moon-ruin-edge.ppm");printf("PASS C platform brink blocks grounded walk into gap\n");
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(7);keys=0;TICKS(45);assert(t->x==-650&&t->y==0&&t->moonvoidreturns==1&&t->dayhp==4);printf("PASS C provisional void recovery retains health and last solid position\n");
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(14);shot("build/moon-ruin-gap.ppm");assert(t->y<0);keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(10);keys=0;TICKS(3);assert(t->x==-420&&t->y==-35&&t->moonplatformlands==1&&(t->moonplatformmask&2));shot("build/moon-ruin-torches.ppm");MR_ORBIT("second");printf("PASS C first gap jump lands on raised mossy platform\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(50);keys=0;TICKS(2);assert(t->x==-70&&t->y==-35);
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(24);keys=0;TICKS(4);assert(t->x==160&&t->y==-55&&t->moonplatformlands==2&&(t->moonplatformmask&4));shot("build/moon-ruin-third.ppm");MR_ORBIT("third");printf("PASS C second gap jump lands on higher platform\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(100);keys=0;TICKS(3);assert(t->x==970&&t->y==-55&&t->moonplatformmask==15&&t->moonlater&&t->dayhp==4&&!t->overflow);shot("build/moon-ruin-later.ppm");printf("PASS C return to stone corridor and previous wall boundary\n");
 if(argc>4&&!strcmp(argv[4],"moonruin")){printf("PASS RUIN three platform camera orbits, both gap jumps and brink blocking exact\n");retro_unload_game();retro_deinit();dlclose(h);return 0;}
 #undef MR_ORBIT

 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(13);keys=0;TICKS(3);assert(t->x==970&&t->z==2240&&(t->moongemmask&4)&&t->dayhp==4);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_DOWN;TICKS(21);keys=0;TICKS(3);assert(t->x==760&&t->moongemmask==7&&t->dayhp==4);shot("build/moon-final-gems.ppm");printf("PASS C three corridor gold objects and no inferred HUD reward\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(36);keys=0;TICKS(3);assert(t->x==1120&&t->moonzone==5&&t->moonfinal&&t->moongemmask==15);shot("build/moon-final-entry.ppm");printf("PASS C distinct chamber and first local gold object\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(40);keys=0;TICKS(3);assert(t->x==1210&&t->dayhp==4);shot("build/moon-final-pillar.ppm");printf("PASS C central carved pillar blocks movement\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_DOWN;TICKS(9);keys=0;TICKS(10);assert(t->x==1120);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(16);keys=0;TICKS(2);assert(t->z==2080);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(8);keys=0;TICKS(2);assert(t->x==1200&&(t->moongemmask&16));
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(7);keys=0;TICKS(2);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(6);keys=0;TICKS(3);assert(t->x==1260&&t->z==2010&&t->moonpurple&&t->dayhp==4);shot("build/moon-final-purple.ppm");printf("PASS C suspended magenta-gold object approached with no invented effect\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(1);keys=0;TICKS(8);assert(t->y<-55&&t->moonpurplejumps==1);shot("build/moon-final-purple-jump.ppm");TICKS(25);assert(t->y==-55&&t->dayhp==4&&t->moonpurple);printf("PASS C jump beside suspended object preserves object and HP\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(27);keys=0;TICKS(2);assert(t->x==1530&&(t->moongemmask&32));
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_LEFT;TICKS(6);keys=0;TICKS(3);assert(t->z==2070&&(t->moongemmask&64));
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(19);keys=0;TICKS(2);assert(t->x==1720);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_LEFT;TICKS(32);keys=0;TICKS(3);assert(t->z==2390&&t->dayhp==4);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_DOWN;TICKS(9);keys=0;TICKS(3);assert(t->x==1630&&t->moongemmask==255&&t->dayhp==4);shot("build/moon-final-eight.ppm");printf("PASS C eight independently placed local gold shapes uniquely encountered\n");
 unsigned st=t->moonsweep;TICKS(11);assert(t->moonsweep!=st&&t->dayhp==4);shot("build/moon-final-sweep.ppm");printf("PASS C animated luminous sweep without imposed damage before local contact\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(20);keys=0;TICKS(5);assert(!t->dayhp&&t->moonend==1&&t->daydamage==5);shot("build/moon-final-zero.ppm");printf("PASS C observed 4/5 to 0/5 terminal contact reaction\n");
 int ex=t->x,ez=t->z;keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(30);keys=0;TICKS(3);assert(t->x==ex&&t->z==ez);shot("build/moon-final-fade.ppm");TICKS(50);assert(t->moonend==2&&!t->polys&&!t->dayhp&&!t->overflow);shot("build/moon-final-black.ppm");printf("PASS C local ending fades to black, no invented next area\n");



 keys=1u<<RETRO_DEVICE_ID_JOYPAD_START;TICKS(2);keys=0;TICKS(3);assert(t->moonphase==1&&!t->moonreached&&!t->moonwalls&&!t->moonlands&&!t->moonorbhits&&!t->moongold&&!t->moonside&&!t->moonplatformmask&&!t->moonplatformlands&&!t->moonvoidreturns&&!t->moonlater&&!t->moonfinal&&!t->moongemmask&&!t->moonpurple&&!t->moonpurplejumps&&!t->moonend&&t->dayhp==5&&t->x==0&&t->z==0);printf("PASS C local reset restarts eclipse\n");
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT)|(1u<<RETRO_DEVICE_ID_JOYPAD_START);TICKS(2);keys=0;TICKS(3);assert(t->menustate==1);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_X;TICKS(2);keys=0;TICKS(3);assert(t->scene==1&&!t->menustate&&!t->overflow);shot("build/moon-return-a.ppm");printf("PASS C return from corridor restores previous study\n");
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT)|(1u<<RETRO_DEVICE_ID_JOYPAD_START);TICKS(2);keys=0;TICKS(3);assert(t->menustate==1);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(2);keys=0;TICKS(3);assert(t->menustate==2&&t->menusub==6&&t->menulevel==3);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(1);keys=0;TICKS(1);
 while(t->menuarea!=1){keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(1);keys=0;TICKS(1);}
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_DOWN;TICKS(1);keys=0;TICKS(2);shot("build/wing-selector.ppm");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(2);keys=0;TICKS(3);assert(t->scene==5&&!t->menustate&&t->wingpage==1&&t->dayhp==5);printf("PASS C selector 6/1/1 opens distinct forest tutorial\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(65);keys=0;TICKS(2);assert(t->x==0&&t->z==0&&t->wingpage==1);shot("build/wing-page1.ppm");printf("PASS C tutorial freezes steering; native caption one\n");
 for(int pg=2;pg<=6;pg++){
  keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(1);keys=0;TICKS(65);assert(t->wingpage==(unsigned)pg&&t->x==0&&t->z==0);
  char fn[80];snprintf(fn,sizeof fn,"build/wing-page%d.ppm",pg);shot(fn);
 }
 assert(t->wingpages==63);printf("PASS C all six observed instruction pages\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(1);keys=0;TICKS(4);assert(!t->wingpage&&t->wingrun>1&&t->z>0&&t->dayhp==5);shot("build/wing-run.ppm");printf("PASS C tutorial releases to advancing tethered forest run\n");
 while(t->z<490)TICKS(1);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(2);keys=0;TICKS(2);assert(t->wingcrouch>0&&t->y==0&&!t->wingjumps);shot("build/wing-crouch.ppm");printf("PASS C Cross starts grounded crouch delay before leap\n");
 TICKS(11);assert(t->wingjumps==1&&t->y<0);shot("build/wing-jump.ppm");printf("PASS C delayed leap animation\n");
 while(t->z<1040)TICKS(1);assert(!t->wingdown&&!t->winghits&&!t->wingmask&&t->dayhp==5&&t->y==0);printf("PASS C timed jump clears first provisional creature obstacle\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(14);keys=0;TICKS(2);assert(t->x==182);shot("build/wing-steer.ppm");printf("PASS C normal horizontal steering during automatic advance\n");
 unsigned wl=70;while(!t->wingdown&&wl--)TICKS(1);assert(t->wingdown&&t->winghits==1&&t->dayhp==4&&(t->wingmask&2));TICKS(7);shot("build/wing-down.ppm");printf("PASS C collision knocks rider over with one visible health loss\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(1);keys=0;TICKS(5);assert(t->wingdown&&!t->wingrecoveries);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(1);keys=0;TICKS(4);assert(!t->wingdown&&t->wingrecoveries==1&&t->dayhp==4);shot("build/wing-recover.ppm");printf("PASS C double tap Cross recovers upright; single tap does not\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_LEFT;TICKS(14);keys=0;TICKS(2);assert(t->x==0);
 while(t->z<3300)TICKS(1);
 assert(t->z==3300&&t->winglate&&t->dayhp==4&&t->wingmask==2&&!t->overflow);shot("build/wing-limit.ppm");printf("PASS C reaches prior forest boundary with lateral avoidance\n");
 while(t->z<3540)TICKS(1);
 assert(t->winggems&1);shot("build/wing-late-gold.ppm");printf("PASS C local gold contact sparks without inferred health reward\n");
 while(t->z<3680)TICKS(1);shot("build/wing-late-arch.ppm");
 while(t->z<4100)TICKS(1);assert(t->dayhp==4&&!(t->wingmask&8));shot("build/wing-late-sign.ppm");printf("PASS C first fire arch avoided; warning sign route\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(2);keys=0;TICKS(11);assert(t->wingjumps==2&&t->y<0);shot("build/wing-late-stump.ppm");
 while(t->z<4660)TICKS(1);assert(t->dayhp==4&&!(t->wingmask&16)&&t->y==0);printf("PASS C delayed leap clears second local stump obstacle\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(14);keys=0;TICKS(3);assert(t->x==182&&(t->winggems&4));
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_LEFT;TICKS(14);keys=0;TICKS(2);assert(t->x==0);
 while(t->z<5420)TICKS(1);assert(t->dayhp==4&&!(t->wingmask&32));printf("PASS C steering between side gold object and second fire arch\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_LEFT;TICKS(14);keys=0;TICKS(3);assert(t->x==-182&&(t->winggems&8));
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(14);keys=0;TICKS(2);assert(t->x==0);
 while(t->z<6540)TICKS(1);assert(t->wingheart&&t->dayhp==4&&!(t->wingmask&64));shot("build/wing-late-heart.ppm");printf("PASS C red heart approach remains visible with no unsupported health change\n");
 while(t->z<7150)TICKS(1);assert(t->wingtunnel&&!t->wingtunnelexit);shot("build/wing-late-tunnel.ppm");printf("PASS C red striated interior reached under normal input\n");
 while(t->z<7590)TICKS(1);assert(t->wingtunnelexit&&(t->winggems&32)&&t->dayhp==4);shot("build/wing-late-exit.ppm");printf("PASS C local tunnel exits to forest; gold contact and health retained\n");
 while(!t->wingfinish)TICKS(1);assert(t->z==7900&&t->wingfinish==1&&t->dayhp==4);shot("build/wing-late-end.ppm");
 TICKS(20);assert(t->wingendtick>=18&&!t->menustate);shot("build/wing-late-fade.ppm");
 TICKS(18);assert(!t->polys&&!t->menustate&&t->wingfinish==1);shot("build/wing-late-black.ppm");
 TICKS(20);assert(t->menustate==4&&t->wingfinish==2&&t->menuchoice==0&&t->dayhp==4);shot("build/wing-late-continue.ppm");printf("PASS C terminal fade reaches observed Continue menu with HP unchanged\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(2);keys=0;TICKS(3);assert(!t->menustate&&t->scene==5&&t->wingpage==1&&t->dayhp==5&&!t->winglate&&!t->winggems&&!t->wingtunnel);printf("PASS C Continue Yes restarts tutorial like source\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_START;TICKS(2);keys=0;TICKS(3);assert(t->wingpage==1&&t->wingpages==1&&!t->wingrun&&!t->winghits&&!t->wingdown&&!t->wingrecoveries&&!t->wingfinish&&t->dayhp==5&&t->z==0);printf("PASS C forest run reset restores tutorial\n");
 TICKS(65);
 for(int pg=2;pg<=6;pg++){keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(1);keys=0;TICKS(65);assert(t->wingpage==(unsigned)pg);}
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(1);keys=0;TICKS(3);
 unsigned wb=1500;while(t->menustate!=4&&wb--)TICKS(1);assert(t->menustate==4&&t->wingfinish==2);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(1);keys=0;TICKS(2);assert(t->menuchoice==1);shot("build/wing-late-continue-no.ppm");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(2);keys=0;TICKS(3);assert(t->menustate==2&&t->menuarea==1&&t->scene==1);printf("PASS C Continue No returns to selector as provisional choice\n");

 keys=1u<<RETRO_DEVICE_ID_JOYPAD_X;TICKS(2);keys=0;TICKS(3);assert(t->scene==1&&!t->menustate&&!t->overflow);printf("PASS C wing study returns to original A forest mode\n");



 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT)|(1u<<RETRO_DEVICE_ID_JOYPAD_START);TICKS(2);keys=0;TICKS(3);assert(t->menustate==1);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(2);keys=0;TICKS(3);assert(t->menustate==2&&t->menusub==6&&t->menulevel==3);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(1);keys=0;TICKS(1);
 while(t->menuarea!=7){keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(1);keys=0;TICKS(1);}
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_DOWN;TICKS(1);keys=0;TICKS(2);shot("build/sand-selector.ppm");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(2);keys=0;TICKS(3);assert(t->scene==6&&!t->menustate&&t->dayhp==5&&t->y==133);shot("build/sand-entry.ppm");printf("PASS C selector 6/1/7 distinct dark sandy area\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(65);keys=0;TICKS(2);assert(t->z==650&&t->y==0&&(t->sandmask&1)&&t->sandflash&&t->dayhp==5);shot("build/sand-clearing.ppm");printf("PASS C slope to ochre clearing, golden contact without health change\n");
 TICKS(30);assert(!t->sandflash&&t->sandmask==1);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(50);keys=0;TICKS(2);assert(t->z==1090&&t->sandwalls&&t->y==0);shot("build/sand-rock-edge.ppm");printf("PASS C raised mossy rock blocks grounded movement\n");
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(11);keys=0;TICKS(18);assert(t->z==1160&&t->y==-65&&t->sandrocks==1&&(t->sandmask&4));shot("build/sand-rock.ppm");printf("PASS C jump lands on rock and contacts second route gold object\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(14);keys=0;TICKS(2);assert(t->z==1300&&t->y==-65);
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(24);keys=0;TICKS(9);assert(t->z==1540&&t->y==-6&&t->sandlands>=2);printf("PASS C jump off raised rock onto ramp base\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(32);keys=0;TICKS(2);assert(t->z==1860&&t->sandramp&&(t->sandmask&8)&&t->dayhp==5);shot("build/sand-ramp.ppm");printf("PASS C traversable violet ramp, local gold spark\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(30);keys=0;TICKS(2);assert(t->z==2160&&t->sandplant&&(t->sandmask&16)&&t->dayhp==5);shot("build/sand-plant.ppm");printf("PASS C orange-green plant approach, no unverified damage or reward\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(130);keys=0;TICKS(3);assert(t->z==3460&&t->y==0&&t->sandlate&&(t->sandmask&128)&&t->sandfeet>0&&t->dayhp==5);shot("build/sand-late-clearing.ppm");printf("PASS C local descent to wider ochre clearing and ground gold contact\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(60);keys=0;TICKS(2);assert(t->z==3890&&t->y==0);shot("build/sand-late-rock-edge.ppm");printf("PASS C taller mossy rock blocks grounded movement\n");
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(14);keys=0;TICKS(18);assert(t->z>=3980&&t->z<=4000&&t->y==-82&&t->sandlatelands==1&&(t->sandmask&64));shot("build/sand-late-rock.ppm");printf("PASS C leap onto later high mossy rock, original HP retained\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(20);keys=0;TICKS(2);assert(t->z==4100);
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(20);keys=0;TICKS(18);assert(t->z==4300&&t->y==0);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(34);keys=0;TICKS(2);assert(t->x==340&&t->sandlamp&&t->dayhp==5);shot("build/sand-late-lamp.ppm");printf("PASS C yellow light pool and white bulb reached without invented action\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_LEFT;TICKS(120);keys=0;TICKS(3);assert(t->x==-690&&t->sandpale&&t->sandfeet>10);shot("build/sand-late-wall.ppm");printf("PASS C pale mottled wall collision and transient trail marks\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(69);keys=0;TICKS(2);assert(t->x==0);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(70);keys=0;TICKS(2);assert(t->z==4950&&t->y==0);
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(15);keys=0;TICKS(18);assert(t->z>=5050&&t->y==-75&&t->sandshelf&&t->sandlatelands>=2);shot("build/sand-late-shelf.ppm");printf("PASS C jump reaches local purple shelf before recording blackout\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(50);keys=0;TICKS(3);assert(t->z==5200&&t->scene==6&&!t->overflow&&t->dayhp==5);shot("build/sand-limit.ppm");printf("PASS C local boundary, no invented next map or forced crash\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_START;TICKS(2);keys=0;TICKS(3);assert(t->z==0&&t->y==133&&!t->sandmask&&!t->sandramp&&!t->sandplant&&!t->sandrocks&&!t->sandlate&&!t->sandlamp&&!t->sandpale&&!t->sandshelf&&!t->sandfeet&&t->dayhp==5);printf("PASS C local reset clears contacts and restores initial state\n");
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT)|(1u<<RETRO_DEVICE_ID_JOYPAD_START);TICKS(2);keys=0;TICKS(3);assert(t->menustate==1);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_X;TICKS(2);keys=0;TICKS(3);assert(t->scene==1&&!t->menustate&&!t->overflow);shot("build/sand-return-a.ppm");printf("PASS C sandy study exits to original A forest\n");


 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT)|(1u<<RETRO_DEVICE_ID_JOYPAD_START);TICKS(2);keys=0;TICKS(3);assert(t->menustate==1);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(2);keys=0;TICKS(3);assert(t->menustate==2&&t->menusub==6&&t->menulevel==3);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(1);keys=0;TICKS(1);
 while(t->menuarea!=9){keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(1);keys=0;TICKS(1);}
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_DOWN;TICKS(1);keys=0;TICKS(2);shot("build/fire-selector.ppm");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(2);keys=0;TICKS(3);assert(t->scene==7&&!t->menustate&&t->dayhp==5&&t->z==0);shot("build/fire-entry.ppm");printf("PASS C selector 6/1/9 opens distinct warm inner corridor\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(48);keys=0;TICKS(2);assert(t->z==480&&t->firering&&t->dayhp==5);shot("build/fire-rings.ppm");printf("PASS C red concentric pad reached from opening\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_LEFT;TICKS(18);keys=0;TICKS(2);assert(t->x==-180);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(20);keys=0;TICKS(2);assert(t->z==680&&(t->firemask&1)&&t->fireflash&&t->dayhp==5);shot("build/fire-gold.ppm");printf("PASS C first local gold object and spark, HP retained\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(18);keys=0;TICKS(2);assert(t->x==0);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(22);keys=0;TICKS(2);assert(t->z==900&&(t->firemask&2));shot("build/fire-yellow.ppm");printf("PASS C yellow side opening and second local gold contact\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(37);keys=0;TICKS(2);assert(t->z==1270&&t->fireroom&&t->dayhp==5);shot("build/fire-room.ppm");printf("PASS C red chamber approached through dark inner route\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(4);keys=0;TICKS(3);assert(t->z==1310&&t->dayhp==4&&t->firedamage&&t->daydamage==1);shot("build/fire-damage.ppm");printf("PASS C observed 5/5 to 4/5 sequence with provisional local trigger\n");
 TICKS(65);assert(t->dayhp==4&&t->daydamage==1&&!t->dayinvuln);shot("build/fire-health4.ppm");printf("PASS C no repeated damage after provisional one-time contact\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(16);keys=0;TICKS(2);assert(t->x==160);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(30);keys=0;TICKS(2);assert(t->z==1500&&t->y==0&&t->firewalls);shot("build/fire-shelf-edge.ppm");printf("PASS C purple raised shelf blocks grounded walk\n");
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(20);keys=0;TICKS(18);assert(t->z>=1640&&t->y==-85&&t->fireshelf&&t->firelands==1&&(t->firemask&8)&&t->dayhp==4);shot("build/fire-shelf.ppm");printf("PASS C jump lands on violet shelf and gold sparkle\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(40);keys=0;TICKS(2);assert(t->z==1790&&t->y==-85);
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(29);keys=0;TICKS(5);assert(t->z==2080&&t->y==0&&t->dayhp==4&&!t->overflow);shot("build/fire-old-limit.ppm");printf("PASS C previous boundary reaches later dark interior\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(17);keys=0;TICKS(2);assert(t->z==2250&&t->firelate&&t->dayhp==3&&t->firelatedamage==1&&t->firepuff&&t->daydamage==2);shot("build/fire-late-puff.ppm");printf("PASS C pale puff and observed 4/5 to 3/5 sequence\n");
 TICKS(44);assert(t->dayhp==3&&!t->firepuff&&!t->dayinvuln);shot("build/fire-late-health3.ppm");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_LEFT;TICKS(16);keys=0;TICKS(2);assert(t->x==0);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(25);keys=0;TICKS(2);assert(t->z==2500&&t->dayhp==0&&t->firelatedamage==3&&t->daydamage==5);shot("build/fire-late-zero.ppm");printf("PASS C observed 3/5 to 0/5 remains in playable scene\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(28);keys=0;TICKS(2);assert(t->z==2780&&t->dayhp==0&&t->firezeromoves>=28&&(t->firemask&32));shot("build/fire-late-move-zero.ppm");printf("PASS C continued movement and gold contact at zero HUD, no inferred end\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(25);keys=0;TICKS(2);assert(t->x==250&&t->fireleaf&&t->dayhp==0);shot("build/fire-late-leaf.ppm");printf("PASS C green leaf form approached without invented reward or attack\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_LEFT;TICKS(45);keys=0;TICKS(2);assert(t->x==-200);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(45);keys=0;TICKS(2);assert((t->z==3080||t->z==3000)&&t->y==0);
 int wedge_extra=(3080-t->z)/10;keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(16+wedge_extra);keys=0;TICKS(18-wedge_extra);assert(t->z>=3190&&t->y==-80&&t->firelateshelf&&t->firezerojumps==1&&t->dayhp==0);shot("build/fire-late-wedge.ppm");printf("PASS C jump at 0/5 lands on local triangular purple ledge\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(20);keys=0;TICKS(2);assert(t->z==3310&&t->y==-80);
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(24);keys=0;TICKS(15);assert(t->z==3550&&t->y==0&&t->firelatering&&t->dayhp==0);shot("build/fire-late-rings.ppm");printf("PASS C later red concentric pad and hanging forms reachable at 0/5\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(33);keys=0;TICKS(3);assert(t->z==3880&&t->dayhp==0&&!t->overflow);shot("build/fire-old-late-limit.ppm");printf("PASS C narrow continuation from previous local boundary\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(33);keys=0;TICKS(3);assert(t->z==4210&&t->dayhp==1&&t->firerecover&&t->daydamage==5);shot("build/fire-final-health1.ppm");printf("PASS C observed zero to one HUD recovery with provisional trigger\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(55);keys=0;TICKS(3);assert(t->z==4660&&t->dayhp==1);shot("build/fire-final-cluster.ppm");printf("PASS C overhead violet cluster and local narrow passage boundary\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_DOWN;TICKS(111);keys=0;TICKS(2);assert(t->z==3550&&t->firereturnring&&t->firepuff&&t->dayhp==1);shot("build/fire-final-ring-return.ppm");printf("PASS C return to concentric pad and pale puff, HP retained\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(115);keys=0;TICKS(3);assert(t->x==950&&t->firebranch&&!t->fireportal&&t->dayhp==1);shot("build/fire-final-yellow.ppm");printf("PASS C lateral route to bright yellow polygon\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(15);keys=0;TICKS(2);assert(t->x==1100&&t->fireportal==1&&t->dayhp==1);shot("build/fire-final-enter.ppm");printf("PASS C bright opening reached; no original destination asserted\n");
 TICKS(20);assert(t->fireportal==2&&!t->polys&&t->dayhp==1);shot("build/fire-final-black.ppm");printf("PASS C black transition consistent with recording\n");
 TICKS(90);assert(t->fireportal==3&&t->firereturns==1&&!t->x&&!t->z&&t->dayhp==1&&t->scene==7);shot("build/fire-final-return.ppm");printf("PASS C local replay of observed interior return retaining 1/5; skipped unverified exterior\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(48);keys=0;TICKS(3);assert(t->z==480&&t->dayhp==0&&t->firereturnhit&&t->daydamage==6&&t->scene==7&&!t->overflow);shot("build/fire-limit.ppm");printf("PASS C observed 1/5 to 0/5 reaction after return, no invented ending\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_START;TICKS(2);keys=0;TICKS(3);assert(!t->z&&!t->firemask&&!t->firedamage&&!t->fireroom&&!t->fireshelf&&!t->firelate&&!t->firelatedamage&&!t->firepuff&&!t->firezeromoves&&!t->firezerojumps&&!t->fireleaf&&!t->firelateshelf&&!t->firelatering&&!t->firerecover&&!t->firereturnring&&!t->fireportal&&!t->firereturns&&!t->firereturnhit&&!t->firebranch&&t->dayhp==5);printf("PASS C reset restores fiery-area initial state\n");
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT)|(1u<<RETRO_DEVICE_ID_JOYPAD_START);TICKS(2);keys=0;TICKS(3);assert(t->menustate==1);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_X;TICKS(2);keys=0;TICKS(3);assert(t->scene==1&&!t->menustate&&!t->overflow);shot("build/fire-return-a.ppm");printf("PASS C fiery study returns to original A forest\n");


 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT)|(1u<<RETRO_DEVICE_ID_JOYPAD_START);TICKS(2);keys=0;TICKS(3);assert(t->menustate==1);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(2);keys=0;TICKS(3);assert(t->menustate==2&&t->menusub==6&&t->menulevel==3);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(1);keys=0;TICKS(1);
 while(t->menuarea!=13){keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(1);keys=0;TICKS(1);}
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_DOWN;TICKS(1);keys=0;TICKS(2);shot("build/escort-selector.ppm");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(2);keys=0;TICKS(3);assert(t->scene==8&&!t->menustate&&t->dayhp==5&&t->z==0);shot("build/escort-entry.ppm");printf("PASS C selector 6/1/13 opens distinct dark foliage area\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(45);keys=0;TICKS(2);assert(t->z==450&&t->escortroot&&t->dayhp==5);shot("build/escort-root.ppm");printf("PASS C traversable curved turquoise root\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(50);keys=0;TICKS(3);assert(t->z==810&&t->escortpillar&&t->escortwalls&&t->y==0);shot("build/escort-pillar-base.ppm");printf("PASS C carved pillar approached, raised step collision\n");
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(20);keys=0;TICKS(18);assert(t->z>=960&&t->z<=990&&t->y==-50&&t->escorttiers==1);shot("build/escort-tier1.ppm");printf("PASS C first local blue stone tier jump\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(30);keys=0;TICKS(2);assert(t->z==1040);
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(20);keys=0;TICKS(18);assert(t->z>=1190&&t->y==-100&&t->escorttiers==3);shot("build/escort-tier2.ppm");printf("PASS C second local blue stone tier jump\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(25);keys=0;TICKS(2);assert(t->z==1260);
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(20);keys=0;TICKS(18);assert(t->z>=1410&&t->y==-150&&t->escorttiers==7);shot("build/escort-tier3.ppm");printf("PASS C third local blue stone tier jump\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(10);keys=0;TICKS(2);assert(t->z==1440);
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(20);keys=0;TICKS(18);assert(t->z>=1600&&t->y==-185&&t->escorttiers==15&&t->escortlands==4);shot("build/escort-ledge.ppm");printf("PASS C upper mossy ledge reached by normal input\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(30);keys=0;TICKS(3);assert(t->z==1650&&t->escortdialog&&t->escortseen&&!t->escortactive&&t->dayhp==5);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(65);keys=0;TICKS(2);assert(t->escortdialog&&!t->x&&t->z==1650);shot("build/escort-dialog.ppm");printf("PASS C observed escort caption, input frozen during reading\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(1);keys=0;TICKS(4);assert(!t->escortdialog&&t->escortactive&&t->escortmoves);shot("build/escort-accepted.ppm");printf("PASS C local request acceptance releases normal movement\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(36);keys=0;TICKS(3);assert(t->z==2010&&t->escortmoves>15&&t->escortnpcz>1650&&t->dayhp==5);shot("build/escort-follow.ppm");printf("PASS C pale winged form flutters near Alice during movement\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(65);keys=0;TICKS(3);assert(t->z==2300&&t->escortactive&&t->dayhp==5&&!t->overflow);shot("build/escort-gap-edge.ppm");printf("PASS C ledge brink prevents grounded movement into gap\n");
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(6);keys=0;TICKS(55);assert(t->z==2300&&t->escortvoids==1&&t->dayhp==5);printf("PASS C provisional recovery from gap keeps health and escort state\n");
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(22);keys=0;TICKS(18);assert(t->z==2520&&t->y==-185&&t->escortlate&&t->escortactive);shot("build/escort-gap-land.ppm");printf("PASS C local gap jump reaches blue-wall clearing\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(14);keys=0;TICKS(3);assert(t->z==2660&&(t->escortgold&1)&&t->escortgoldflash&&t->dayhp==5);shot("build/escort-gold.ppm");printf("PASS C gold contact near blue wall, no invented reward\n");
 unsigned ew=100;while(!t->escortfoecontacts&&ew--)TICKS(1);assert(t->escortfoecontacts==1&&t->dayhp==5&&t->escortfoestage==2);shot("build/escort-first-reaction.ppm");printf("PASS C first bright winged encounter and red reaction, HUD stays 5/5\n");
 TICKS(48);assert(t->escortfoestage==3&&t->dayhp==5&&t->escortfoecontacts==1);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(49);keys=0;TICKS(2);assert(t->z==3150&&t->escortfoestage==4&&t->dayhp==5);shot("build/escort-second-approach.ppm");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(15);keys=0;TICKS(2);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_Y;TICKS(1);keys=0;TICKS(4);assert(t->escortfoehits>=1);shot("build/escort-bat-reaction.ppm");printf("PASS C provisional close Bat reaction on bright faceted form\n");
 ew=110;while(t->escortfoecontacts<2&&ew--)TICKS(1);assert(t->escortfoecontacts==2&&t->dayhp==4&&t->daydamage==1);TICKS(4);assert(t->dayhp==4);shot("build/escort-hp4.ppm");printf("PASS C second encounter produces observed 5/5 to 4/5 change\n");
 TICKS(55);assert(t->dayhp==4&&t->escortfoecontacts==2);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(10);keys=0;TICKS(2);assert(t->x==250);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(9);keys=0;TICKS(2);assert(t->z==3240&&(t->escortgold&2));shot("build/escort-gold2.ppm");printf("PASS C second local gold contact, 4/5 retained\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_LEFT;TICKS(37);keys=0;TICKS(2);assert(t->x==-120);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(68);keys=0;TICKS(2);assert(t->z==3920&&t->escortflowers&&(t->escortgold&4)&&t->dayhp==4);shot("build/escort-pink.ppm");printf("PASS C pink faceted blooms reached beyond dark foliage\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(60);keys=0;TICKS(2);assert(t->z==4300&&t->y==-185);
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(20);keys=0;TICKS(18);assert(t->z>4400&&t->y==-215&&t->escortstone&&t->dayhp==4);shot("build/escort-stone.ppm");printf("PASS C raised stone threshold reached, no inferred nest delivery\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(90);keys=0;TICKS(3);assert(t->z==5040&&t->escortinner&&t->dayhp==4&&t->y==-215);shot("build/escort-inner.ppm");printf("PASS C blue carved interior and further raised threshold\n");
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(20);keys=0;TICKS(18);assert(t->z>=5200&&t->y==-260&&t->escortnewlands==1);shot("build/escort-inner-climb.ppm");printf("PASS C local ascent out of carved passage\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(20);keys=0;TICKS(2);assert(t->z==5270);
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(20);keys=0;TICKS(18);assert(t->z>=5440&&t->y==-290&&t->escortgreen&&t->escortnewlands==2&&t->dayhp==4);shot("build/escort-green-entry.ppm");printf("PASS C brighter mossy clearing reached, 4/5 unchanged\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(30);keys=0;TICKS(2);assert(t->x==180);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(6);keys=0;TICKS(2);assert(t->z>=5500&&(t->escortgold&8));shot("build/escort-green-gold.ppm");printf("PASS C later local gold contact with no invented reward\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(45);keys=0;TICKS(2);assert(t->escortstem&&t->z>=5950&&t->dayhp==4);shot("build/escort-green-stem.ppm");printf("PASS C slender blue stalk on lit foliage reached\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(40);keys=0;TICKS(2);assert(t->z==6040&&t->y==-290);shot("build/escort-lower-edge.ppm");
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(10);keys=0;TICKS(35);assert(t->z==6140&&t->y==-220&&t->escortlower&&t->dayhp==4);shot("build/escort-lower.ppm");printf("PASS C provisional lower passage reached by jump without health loss\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(20);keys=0;TICKS(2);assert(t->z==6210);
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(20);keys=0;TICKS(18);assert(t->z>=6350&&t->y==-290&&t->escortupper&&t->dayhp==4);shot("build/escort-upper.ppm");printf("PASS C jump back to raised green flower platform\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(85);keys=0;TICKS(3);assert(t->z==7220&&t->escortleafseen&&t->dayhp==4&&t->escortactive);shot("build/escort-final-leaf.ppm");printf("PASS C luminous angular green form approached without invented effect\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(60);keys=0;TICKS(2);assert(t->z==7790&&t->y==-290);
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(12);keys=0;TICKS(35);assert(t->z==7910&&t->y==-230&&t->escortlastlower&&t->dayhp==4);shot("build/escort-final-lower.ppm");printf("PASS C last local lower passage reached at unchanged 4/5\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(20);keys=0;TICKS(2);assert(t->z==7990);
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(20);keys=0;TICKS(18);assert(t->z>=8140&&t->y==-290&&t->escortlastupper&&t->dayhp==4);shot("build/escort-final-flowers.ppm");printf("PASS C last green ledge with pink blooms and carved form reached\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(70);keys=0;TICKS(2);assert(t->z>=8840&&t->escortlaststem&&t->dayhp==4);shot("build/escort-final-stem.ppm");printf("PASS C curved stem with purple cap and final green root\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(50);keys=0;TICKS(3);assert(t->z==9100&&t->escortactive&&t->dayhp==4&&!t->overflow&&!t->escortreturn);shot("build/escort-limit.ppm");printf("PASS C local final boundary retains control and HP, no quest-success trigger\n");
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT)|(1u<<RETRO_DEVICE_ID_JOYPAD_START);TICKS(2);keys=0;TICKS(4);assert(!t->menustate&&t->escortreturn==1&&!t->polys&&t->dayhp==4);shot("build/escort-final-black.ppm");printf("PASS C explicit development return displays black as observed\n");
 TICKS(40);assert(t->menustate==2&&t->menuarea==13&&t->menusub==6&&t->menulevel==3&&t->dayhp==4&&t->escortreturn==2);shot("build/escort-final-selector.ppm");printf("PASS C return to observed area-13 selector, no inferred original cause\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_B;TICKS(2);keys=0;TICKS(3);assert(!t->menustate&&t->scene==8&&!t->z&&!t->escortseen&&!t->escortactive&&!t->escortdialog&&!t->escorttiers&&!t->escortmoves&&!t->escortlate&&!t->escortvoids&&!t->escortgold&&!t->escortfoestage&&!t->escortfoecontacts&&!t->escortflowers&&!t->escortstone&&!t->escortinner&&!t->escortgreen&&!t->escortstem&&!t->escortlower&&!t->escortupper&&!t->escortnewlands&&!t->escortleafseen&&!t->escortlastlower&&!t->escortlastupper&&!t->escortlaststem&&!t->escortreturn&&t->dayhp==5);printf("PASS C selector replay restores escort opening and all local state\n");
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(10);keys=0;TICKS(2);assert(t->z==100);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_START;TICKS(2);keys=0;TICKS(3);assert(!t->z&&t->dayhp==5);printf("PASS C local escort reset restores opening\n");
 keys=(1u<<RETRO_DEVICE_ID_JOYPAD_SELECT)|(1u<<RETRO_DEVICE_ID_JOYPAD_START);TICKS(2);keys=0;TICKS(3);assert(t->menustate==1);
 keys=1u<<RETRO_DEVICE_ID_JOYPAD_X;TICKS(2);keys=0;TICKS(3);assert(t->scene==1&&!t->menustate&&!t->overflow);shot("build/escort-return-a.ppm");printf("PASS C escort study returns to original A forest\n");

 retro_unload_game();retro_deinit();return 0;
}
