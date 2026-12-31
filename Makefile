SDK ?= .toolchain/sdk/PSn00bSDK-0.24-Linux
CC = $(SDK)/bin/mipsel-none-elf-gcc
LIB = $(SDK)/lib/libpsn00b
CFLAGS = -O2 -ffreestanding -fno-builtin -fno-pic -mno-abicalls -mno-gpopt -G0 -msoft-float -march=r3000 -mtune=r3000 -mabi=32 -mno-llsc -fdata-sections -ffunction-sections -I$(SDK)/include/libpsn00b
LIBS = -L$(LIB)/release -Wl,--start-group -lpsxgpu_exe_nogprel -lpsxgte_exe_nogprel -lpsxapi_exe_nogprel -lpsxetc_exe_nogprel -lpsxsio_exe_nogprel -lpsxcd_exe_nogprel -lpsxspu_exe_nogprel -lpsxpress_exe_nogprel -lc_exe_nogprel -lgcc -Wl,--end-group
all: build/malice-calibration.exe
build/malice-calibration.elf: src/calibration.c src/alice_model.h src/day_alice_model.h src/day_alice_textures.h src/day_alice_hair_texture.h src/day_alice_clothing_texture.h src/alice_face_texture.h src/forest_scene.h src/forest_textures.h src/menu_scene.h src/menu_textures.h src/cat_scene.h src/cat_textures.h src/cat_tail_texture.h src/cat_bark_texture.h src/cat_witch.h src/cat_witch_actor.h src/cat_pond.h src/pond_water_mesh.h src/day_scene.h src/day_textures.h src/day_horizon_texture.h src/title_world_texture.h src/day_skull_mesh.h src/texture_rle.h src/texture_indexed.h src/dialog_upload.h src/day_intro.h src/day_intro_hut_texture.h src/day_intro_cone_texture.h src/day_riddle_font.h src/day_cliff.h src/day_birds.h src/day_exit.h src/day_combat.h src/day_health_texture.h src/moon_scene.h src/moon_light_field.h src/moon_textures.h src/moon_platform_textures.h src/moon_chamber_texture.h src/wing_scene.h src/wing_textures.h src/wing_dialog_font.h src/wing_late_textures.h src/sand_scene.h src/sand_textures.h src/sand_late_textures.h src/sand_early_light.h src/sand_rock_texture.h src/sand_trunk_texture.h src/sand_late_light.h src/fire_scene.h src/fire_textures.h src/escort_scene.h src/escort_textures.h src/escort_green_textures.h src/escort_pillar_texture.h src/escort_root_texture.h src/escort_stone_texture.h src/escort_arch_texture.h src/escort_final_trunk_texture.h
	mkdir -p build
	$(CC) $(CFLAGS) -nostdlib -static -Wl,--gc-sections,-Map,build/calibration.map -T$(LIB)/ldscripts/exe.ld $< $(LIBS) -o $@
build/malice-calibration.exe: build/malice-calibration.elf
	$(SDK)/bin/elf2x $< $@
clean:
	rm -f build/malice-calibration.elf build/malice-calibration.exe build/calibration.map
disc: build/malice-calibration.bin
build/malice-calibration.bin: build/malice-calibration.exe src/SYSTEM.CNF disc.xml
	$(SDK)/bin/mkpsxiso -y disc.xml
