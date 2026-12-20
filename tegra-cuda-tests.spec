# Use compatible GCC13 for CUDA 12.6; NVCC is not an annobin plugin host.
%undefine _annotated_build
%global _lto_cflags %{nil}

Name: tegra-cuda-tests
Version: 0.1
Release: 6%{?dist}
Summary: Bounded headless CUDA qualification for Xavier
License: MIT
ExclusiveArch: aarch64
BuildRequires: cmake
BuildRequires: gcc-c++
BuildRequires: gcc13-c++
BuildRequires: python3
BuildRequires: tegra-cuda-toolkit >= 12.6.68
Requires: python3
Requires: tegra-cuda-toolkit >= 12.6.68
Requires: tegra-l4t-compute >= 36.4.4

Source89: project-source.inc
%include %{_sourcedir}/project-source.inc

%description
Precompiled SM72 tests for memory, streams, events, graphs, atomics, textures,
cooperative launch, runtime and driver APIs, NVRTC, Thrust/CUB and cuBLAS GEMM.
Runs as a normal user, isolates each case, and retains failures and timeouts.
This is not a complete CUDA certification suite. No graphics interop is tested.

%prep
%setup -q -n %{project_source_dir}

%build
%cmake -DCUDAToolkit_ROOT=/usr/local/cuda-12.6 \
    -DCMAKE_CUDA_COMPILER=/usr/local/cuda-12.6/bin/nvcc \
    -DCMAKE_CUDA_HOST_COMPILER=/usr/bin/g++-13 \
    -DCMAKE_CUDA_FLAGS=-g \
    -DCMAKE_POSITION_INDEPENDENT_CODE=ON \
    -DCMAKE_SKIP_RPATH=ON
%cmake_build

%check
# No GPU access in the buildroot: enumerate and test the process runner only.
%ctest

%install
%cmake_install
install -d %{buildroot}%{_bindir}
ln -s ../libexec/tegra-cuda-tests/run.py %{buildroot}%{_bindir}/tegra-cuda-tests

%files
%license LICENSE
%doc README.md provenance.json
%{_bindir}/tegra-cuda-tests
%{_libexecdir}/tegra-cuda-tests

%changelog
* Wed Dec 16 2026 Tegra maintainers - 0.1-6
- Clear both Tegra and legacy Xavier driver overrides for acceptance

* Tue Dec 15 2026 Xavier maintainers - 0.1-5
- Preserve failed device enumeration and report partial CUDA results

* Mon Nov 09 2026 Dan Hansen <1077068+danhansen@users.noreply.github.com> - 0.1-4
- Use the configured bounded timeout for cold-library test enumeration
- Record enumeration duration without changing CUDA cases or case deadlines

* Sun Nov 08 2026 Dan Hansen <1077068+danhansen@users.noreply.github.com> - 0.1-3
- Emit normal host debug information without enabling CUDA device-debug mode

* Sun Nov 08 2026 Dan Hansen <1077068+danhansen@users.noreply.github.com> - 0.1-2
- Compile CUDA objects as position independent for Fedora linker hardening

* Sun Nov 08 2026 Dan Hansen <1077068+danhansen@users.noreply.github.com> - 0.1-1
- Build the source-maintained headless SM72 acceptance harness with CMake
