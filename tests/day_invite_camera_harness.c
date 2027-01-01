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






 #define TAP(mask) do{keys=(mask);TICKS(2);keys=0;TICKS(2);}while(0)
 #define U (1u<<RETRO_DEVICE_ID_JOYPAD_UP)
 #define D (1u<<RETRO_DEVICE_ID_JOYPAD_DOWN)
 #define L (1u<<RETRO_DEVICE_ID_JOYPAD_LEFT)
 #define R (1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT)
 #define J (1u<<RETRO_DEVICE_ID_JOYPAD_B)
 #define START (1u<<RETRO_DEVICE_ID_JOYPAD_START)
 TAP(J);assert(t->menustate==2);TAP(U);for(int j=0;j<5;j++)TAP(R);TAP(U);TAP(L);TAP(U);TAP(L);TAP(U);
 assert(t->menusub==6&&t->menulevel==3&&t->menuarea==5&&t->menurow==3);
 keys=J;unsigned v=0;while((t->menustate||t->scene!=3)&&v++<600)retro_run();assert(v<600);keys=0;
 for(v=0;v<1300&&(!t->dayintroseen||t->dayintrotick);v++)retro_run();assert(v<1300);
 #define PAGES() do{assert(t->daypage==1);for(int k=1;k<=3;k++){TICKS(45);TAP(J);}assert(!t->daypage);}while(0)
 PAGES();
 #define RECORD(tag,j) do{printf("ROOT %s %d frame %u root %d %d %d vy %d yaw %d heading %d cols %u hp %u jumps %u land %u drop %u\n",tag,j,t->frames,t->x,t->y,t->z,t->vy,t->yaw,t->heading,t->collisions,t->dayhp,t->jumps,t->landings,t->packetdrops);assert(!t->overflow&&!t->packetdrops);if(j%8==0){char f[96];snprintf(f,sizeof f,"build/root-%s-%03d.ppm",tag,j);shot(f);}}while(0)
 #define ROUTE(tag,mask,n) do{keys=mask;for(int i=1;i<=n;i++){TICKS(1);RECORD(tag,i);}keys=0;TICKS(3);RECORD(tag,0);}while(0)
 
 #define CAP(tag,j) do{printf("CAP %s %d frame %u root %d %d %d vy %d yaw %d heading %d cols %u hp %u jumps %u land %u cap %u page %u invite %u ride %u drops %u\n",tag,j,t->frames,t->x,t->y,t->z,t->vy,t->yaw,t->heading,t->collisions,t->dayhp,t->jumps,t->landings,t->daymushlands,t->daypage,t->dayinvited,t->dayriding,t->packetdrops);assert(!t->overflow&&!t->packetdrops);if(j%4==0){char f[96];snprintf(f,sizeof f,"build/cap-%s-%03d.ppm",tag,j);shot(f);}}while(0)
 keys=U;TICKS(38);keys=0;TICKS(2);
 keys=L;TICKS(15);keys=0;TICKS(2);
 keys=U;for(int i=0;i<400&&t->z<590;i++)retro_run();keys=0;TICKS(2);assert(t->z>=590);
 keys=L;TICKS(25);keys=0;TICKS(2);
 keys=R;for(int i=0;i<500&&t->x<610;i++)retro_run();keys=0;TICKS(2);assert(t->x>=610&&t->y==0);CAP("shore",0);
 int start=t->yaw,old=start,orbitn=0;keys=1u<<RETRO_DEVICE_ID_JOYPAD_R;
 for(int i=0;orbitn<128&&i<144;i++){TICKS(1);int d=(t->yaw-old)&4095;assert(d==0||d==32);old=t->yaw;if(d){orbitn++;CAP("orbit",orbitn);}}
 assert(orbitn==128);keys=0;TICKS(48);CAP("settle",0);
 assert(angdiff(t->yaw,start)<=64);
 keys=R|J;for(int i=1;i<=14;i++){TICKS(1);CAP("jump",i);}
 keys=0;for(int i=1;i<=24;i++){TICKS(1);CAP("land",i);}
 assert(t->y==-68&&t->daymushlands==1&&t->daypage==4&&t->dayinvited);
 int px=t->x,py=t->y,pz=t->z;keys=0;
 for(int i=1;i<=64;i++){TICKS(1);CAP("reveal",i);assert(t->daypage==4&&t->x==px&&t->y==py&&t->z==pz&&!t->overflow);char f[96];snprintf(f,sizeof f,"build/reveal-%03d.ppm",i);shot(f);}
 TAP(J);assert(!t->daypage&&t->x==px&&t->y==py&&t->z==pz);CAP("dismiss",0);
 #define FLIGHT(tag,j) do{printf("FLIGHT %s %d frame %u root %d %d %d vy %d yaw %d heading %d cols %u hp %u jumps %u land %u cap %u page %u invite %u ride %u tick %u haze %u cam %d %d %d drop %u\n",tag,j,t->frames,t->x,t->y,t->z,t->vy,t->yaw,t->heading,t->collisions,t->dayhp,t->jumps,t->landings,t->daymushlands,t->daypage,t->dayinvited,t->dayriding,t->dayridetick,t->hazelevel,t->camx,t->camy,t->camz,t->packetdrops);assert(!t->overflow&&!t->packetdrops);char f[96];snprintf(f,sizeof f,"build/flight-%s-%03d.ppm",tag,j);shot(f);}while(0)
 keys=0;TICKS(2);FLIGHT("dismiss",0);
 if(argc>4&&!strcmp(argv[4],"orbit")){
 int yaw0=t->yaw,last=yaw0,count=0;keys=1u<<RETRO_DEVICE_ID_JOYPAD_R;
 for(int k=0;k<144&&count<128;k++){TICKS(1);int d=(t->yaw-last)&4095;assert(d==0||d==32);if(d){count++;FLIGHT("caporbit",count);}last=t->yaw;}
 assert(count==128&&t->yaw==yaw0);keys=0;TICKS(3);
 }

 keys=J;TICKS(1);FLIGHT("launch",1);keys=0;
 for(int i=2;i<=5;i++){TICKS(1);FLIGHT("launch",i);}
 assert(t->dayriding);
 for(int i=1;i<=128&&t->dayriding;i++){TICKS(1);FLIGHT("ride",i);}
  printf("PASS CAP shore orbit, jump and landing with existing invite and rebound\n");retro_unload_game();retro_deinit();dlclose(h);return 0;
}
