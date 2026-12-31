# Independent emulator compatibility smoke (2026-12-31)

The exact publicly verified v0.110 PS-X EXE and BIN/CUE were tried in the independent [Beetle PSX software core](https://docs.libretro.com/library/beetle_psx/) 0.9.44.1 b4ec581, using its built-in OpenBIOS fallback. No proprietary BIOS was provided or downloaded.

Neither format reached the game trace within 1,800 emulated frames in that configuration; the CUE showed the BIOS cube, while direct EXE loading stayed black. A separate minimal, independently written PSn00bSDK control EXE reached its C main in Beetle, but stalled at ResetGraph(0). The same control passed immediately under PCSX-ReARMed HLE.

This is an unresolved OpenBIOS/core validation limitation. It is not a second-emulator pass and does not establish a game-specific defect or real-console incompatibility. The regular PCSX-ReARMed controller tests remain the verified baseline; physical PlayStation validation is pending. No production code was changed by this experiment.
