# CUDA acceptance packaging

Normal Fedora CMake macros build the pinned MIT source from its separate repo.
The runtime is static; driver, NVRTC and cuBLAS resolve to the installed matched
RPM libraries. No CUDA stub runtime path or replacement libcuda is bundled.
GCC13 is the vendor compiler's supported host compiler. Annobin and host LTO
are disabled for this NVCC-built executable, not for other packages.

Build in an ARM64 Mock root with the local CUDA/L4T RPM repository available.
%check only enumerates cases and tests the runner with fake subprocesses. The
actual 23-case suite is a later, normal-user hardware acceptance gate. A source
RPM, successful compilation or CTest result does not establish CUDA functionality.
