PYTHON ?= python3
SDK ?= .toolchain/sdk/PSn00bSDK-0.24-Linux
CC = $(SDK)/bin/mipsel-none-elf-gcc
LIB = $(SDK)/lib/libpsn00b
CFLAGS = -O2 -ffreestanding -fno-builtin -fno-pic -mno-abicalls -mno-gpopt -G0 -msoft-float -march=r3000 -mtune=r3000 -mabi=32 -mno-llsc -fdata-sections -ffunction-sections -I$(SDK)/include/libpsn00b
LIBS = -L$(LIB)/release -Wl,--start-group -lpsxgpu_exe_nogprel -lpsxgte_exe_nogprel -lpsxapi_exe_nogprel -lpsxetc_exe_nogprel -lpsxsio_exe_nogprel -lpsxcd_exe_nogprel -lpsxspu_exe_nogprel -lpsxpress_exe_nogprel -lc_exe_nogprel -lgcc -Wl,--end-group
all: build/malice-calibration.exe
# All native scene/texture headers are part of the one translation unit.
# Wildcard prerequisites also cover newly authored generated headers.
build/malice-calibration.elf: src/calibration.c $(wildcard src/*.h) Makefile
	mkdir -p build
	$(CC) $(CFLAGS) -nostdlib -static -Wl,--gc-sections,-Map,build/calibration.map -T$(LIB)/ldscripts/exe.ld $< $(LIBS) -o $@
build/malice-calibration.exe: build/malice-calibration.elf
	$(SDK)/bin/elf2x $< $@
clean:
	rm -f build/malice-calibration.elf build/malice-calibration.exe build/calibration.map
disc: build/malice-calibration.bin build/malice-calibration.cue
# mkpsxiso writes a BIN/CUE pair; either missing output must rebuild both.
# Grouped targets require GNU Make 4.3 or later.
build/malice-calibration.bin build/malice-calibration.cue &: build/malice-calibration.exe src/SYSTEM.CNF disc.xml tools/build_disc_reproducible.py
	$(PYTHON) tools/build_disc_reproducible.py "$(SDK)/bin/mkpsxiso"
