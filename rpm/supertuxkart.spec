Name:       supertuxkart

# set this to %%{nil} if it's not a beta release:
# betarelease;-beta1
%define betarelease %{nil}
# set this so the data packages do not need to be updated when only the binary changed:
# we can't use %%version because OBS mangles that:
%define data_version 1.5

%define orgname net.supertuxkart
%define appname supertuxkart
%define angelscript_sover 2.35.1
%define squish_sover 0.0
%define __provides_exclude_from ^%{_datadir}/%{name}/lib/.*$
%define __requires_exclude ^lib(squish|angelscript).*$

# build with asset data file
%bcond_with assets
# enable SDL3's sdl2compat library instead of SDL2
%bcond_with sdl2compat
# per default this is installed.
# We remove it post-install - but if you need to package it,
# use the bcond::
%bcond_with  angelscript

Summary:    3D Kart Racing Game
Version:    1.5
Release:    1
Group:      Games
License:    GPLv3+
URL:        https://supertuxkart.net/Main_Page

# !! Release packages are ~650MB
#Source0:    https://github.com/supertuxkart/stk-code/releases/download/%%{version}/SuperTuxKart-%%{version}-src.tar.xz
#Source0:    https://github.com/supertuxkart/stk-code/archive/refs/tags/%%{version}%%{betarelease}.tar.gz
Source0:    %{name}-%{version}%{betarelease}.tar.gz
%if %{with assets}
Source1:    https://github.com/supertuxkart/stk-assets-mobile/releases/download/%{version}%{betarelease}/stk-assets-lq.zip
Nosource: 1
%endif
Source2:    %{name}.svg

# Lets do PatchN for upstream things
Patch1:       revert-1fb491f-disable-donation-button-on-mobile.patch

# Lets do Patch100 +N for Sailfish things
Patch100:     SailfishOS-Pulseaudio.patch
Patch101:     SailfishOS-SailJail.patch

Provides:   %{name}-bin  = %{data_version}

Requires:   %{name}-data = %{data_version}

%if %{with sdl2compat}
BuildRequires:  pkgconfig(sdl2-compat)
%else
BuildRequires:  pkgconfig(sdl2)
BuildRequires:  pkgconfig(SDL2_mixer)
BuildRequires:  pkgconfig(SDL2_ttf)
%endif

BuildRequires:  pkgconfig(egl)
BuildRequires:  pkgconfig(glesv2)
BuildRequires:  pkgconfig(wayland-client)
BuildRequires:  pkgconfig(wayland-egl)
BuildRequires:  pkgconfig(openal)
BuildRequires:  pkgconfig(openssl)
BuildRequires:  pkgconfig(freetype2)
BuildRequires:  pkgconfig(harfbuzz)
BuildRequires:  pkgconfig(libcurl)
#BuildRequires:  pkgconfig(libenet)
BuildRequires:  pkgconfig(libturbojpeg)
BuildRequires:  pkgconfig(libpng)
BuildRequires:  pkgconfig(ogg)
BuildRequires:  pkgconfig(vorbis)
BuildRequires:  pkgconfig(sqlite3)
BuildRequires:  pkgconfig(zlib)
BuildRequires:  cmake
BuildRequires:  unzip
BuildRequires:  patchelf
BuildRequires:  sailfish-svg2png
%ifarch aarch64
BuildRequires:  astc-encoder-devel
%endif
BuildRequires:  desktop-file-utils
BuildRequires:  fdupes

# experimental vulkan support:
# BuildRequires: pkgconfig(shaderc)

%description
SuperTuxKart is a 3D open-source arcade racer with a variety of characters,
tracks, and modes to play.

WARNING: This will require about 200MB on the root partition!

On first launch, be sure to go into the Settings and adjust resolution,
graphics settings, and enable touch screen support.

See the SFOS Forum (discussion link) for details.

This build for Sailfish OS uses the locations:

    Assets: /usr/share/supertuxkart/data

    User Config: ~/.config/net.supertuxkart/supertuxkart

    User Data:   ~/.local/share/net.supertuxkart/supertuxkart

Low resolution assets are included. You can download higher quality ones
and use them. A link to the download location is provided as a Launcher
icon.

%if 0%{?_chum}
Title: SuperTuxKart
Type: desktop-application
PackagedBy: nephros and JimKnopfIoT
Categories:
 - Game
Custom:
  Repo: %{url}
  PackagingRepo: https://github.com/sailfishos-chum/sailfish-supertuxkart.git (fetch)
PackageIcon: https://supertuxkart.net/assets/images/logo.png
Screenshots:
  - https://supertuxkart.net/generated/assets/wiki/STK1.3_6-800-b585c4962.jpg
  - https://supertuxkart.net/generated/assets/wiki/STK1.3_5-800-59815c9d9.jpg
  - https://supertuxkart.net/generated/assets/wiki/STK1.3_4-800-2af6c383a.jpg
  - https://supertuxkart.net/generated/assets/wiki/STK1.3_3-800-0ac38fe5a.jpg
  - https://supertuxkart.net/generated/assets/wiki/STK1.3_2-800-08bbf5c0c.jpg
  - https://supertuxkart.net/generated/assets/wiki/STK1.3_1-800-a45abd9dd.jpg
Links:
  Homepage: %{url}
  Help: https://forum.sailfishos.org/t/22897
AIScore: C
AINote: Some patches written by or assisted-by AI. Upstream policy or code not checked.
%endif


%if %{with assets}
%package data
Summary:    Game data and assets for %{name}
License:    GPLv3+ and CC-BY and CC-BY-SA and Public Domain
Group:      Games
BuildArch:  noarch
AutoProv:   0
Requires:   %{name}-bin    = %{data_version}

Requires:   %{name}-music  = %{data_version}
Requires:   %{name}-tracks = %{data_version}
Requires:   %{name}-fonts  = %{data_version}
Provides:   %{name}-data   = %{data_version}

%description data
%{summary}.

%package music
Summary:    Extra Game data and assets for %{name}
License:    GPLv3+ and CC-BY and CC-BY-SA and Public Domain
Group:      Games
BuildArch:  noarch
AutoProv:   0
Requires:   %{name}-bin   = %{data_version}

Requires:   %{name}-data  = %{data_version}
Provides:   %{name}-music = %{data_version}

%description music
%{summary}.

%package tracks
Summary:    Extra Game data and assets for %{name}
License:    GPLv3+ and CC-BY and CC-BY-SA and Public Domain
Group:      Games
BuildArch:  noarch
AutoProv:   0
Requires:   %{name}-bin    = %{data_version}

Requires:   %{name}-data   = %{data_version}
Provides:   %{name}-tracks = %{data_version}

%description tracks
%{summary}.

%package fonts
Summary:    Extra Game data and assets for %{name}
License:    GPLv3+ and CC-BY and CC-BY-SA and Public Domain
Group:      Games
BuildArch:  noarch
AutoProv:   0
Requires:   %{name}-bin   = %{data_version}

Requires:   %{name}-data  = %{data_version}
Provides:   %{name}-fonts = %{data_version}

%description fonts
%{summary}.
%endif

%if %{with angelscript}
%package -n libangelscript
Summary:    A game-oriented compiled scripting language
License:    zlib
Requires(post): /sbin/ldconfig
Requires(postun): /sbin/ldconfig

%description -n libangelscript
%{summary}.

%package -n libangelscript-devel
Summary:    Development files for libangelscript
License:    zlib
Requires:   libangelscript = %{version}-%{release}

%description -n libangelscript-devel
%{summary}.
%endif

# more macros:
%if 0%{?sailfishos_version} < 50000
%define cmake_build %__cmake --build . %{?_smp_mflags} --verbose
%define cmake_install DESTDIR="%{buildroot}" %__cmake --install .
%endif
# something breaks here in older build envs (4.4)
#%%undefine _missing_build_ids_terminate_build

%prep
#%%autosetup -p1 -n  stk-code-%%{version}%%{betarelease}/stk
%autosetup -p1 -n %{name}-%{version}%{betarelease}/stk

%if %{with assets}
%__unzip -qq -d ../stk-assets %{S:1}
%endif

%build
export CFLAGS="${CFLAGS} -DMESA_EGL_NO_X11_HEADERS -DEGL_NO_X11"
export CXXFLAGS="${CXXFLAGS} -DMESA_EGL_NO_X11_HEADERS -DEGL_NO_X11"


# Config notes:
# if you don't set this you get a very large unstripped binary:
# -DCMAKE_INSTALL_DO_STRIP=ON
#
# enet and ipv6 are mutually exclusive:
# -DUSE_SYSTEM_ENET=ON
# -DUSE_IPV6=OFF
#
# build tries to use this when a vulkan platform is detected.
# While we have a package on (nephros) obs, building with it doesn't enable Vulkan on SFOS.
# So turn it off for now.
# -DNO_SHADERC=ON

%cmake .  \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_INSTALL_DO_STRIP=ON \
    -DCMAKE_INSTALL_FULL_LIBDIR=%{_datadir}/%{name}/lib \
    -DCMAKE_INSTALL_RPATH=%{_datadir}/%{name}/lib/ \
    -DCMAKE_SKIP_BUILD_RPATH=ON \
    -DCMAKE_SKIP_INSTALL_RPATH=OFF \
    -DOpenGL_GL_PREFERENCE=GLVND \
    -DBUILD_RECORDER=OFF \
    -DUSE_WIIUSE=OFF \
    -DUSE_SYSTEM_ENET=OFF \
    -DUSE_IPV6=ON \
    -DNO_SHADERC=ON

%cmake_build

%install
%cmake_install

# for some reason it does not get stripped on arm64:
#%%ifarch aarch64
#%%__strip %%{buildroot}/usr/bin/supertuxkart
#%%endif
# -DCMAKE_INSTALL_RPATH does not work in all build envs:
patchelf --set-rpath "%{_datadir}/%{name}/lib" %{buildroot}/usr/bin/supertuxkart

install -d %{buildroot}%{_datadir}/%{name}/lib
install -pm0644 lib/libsquish/*.so.%{squish_sover} %{buildroot}%{_datadir}/%{name}/lib/

%if %{without angelscript}
install -pm0644 %{buildroot}%{_prefix}/lib/libangelscript.so.%{angelscript_sover} %{buildroot}%{_datadir}/%{name}/lib/

# remove the installed angelscript
rm -rf %{buildroot}%{_prefix}/lib/libangelscript.*
rm -rf %{buildroot}%{_includedir}/angelscript.h
rm -rf %{buildroot}%{_prefix}/lib/cmake/Angelscript/
%endif

# generate some icons
rm -rf %{buildroot}%{_datadir}/icons/hicolor
install -d %{buildroot}%{_datadir}/icons/hicolor/scalable/apps/
install -pm644 %{S:2} %{buildroot}%{_datadir}/icons/hicolor/scalable/apps/
for size in 86 108 128 172 256 512; do
sailfish_svg2png -z 1.0 -f rgba -s 1 1 1 1 1 1 ${size} %{buildroot}%{_datadir}/icons/hicolor/scalable/apps/ %{buildroot}%{_datadir}/icons/hicolor/${size}x${size}/apps/
done

# Edit the main .desktop file for Sailjail
desktop-file-edit  \
--set-key=Exec \
--set-value="/usr/bin/supertuxkart --no-console-log --log=4" \
--set-key=X-Nemo-Application-Type \
--set-value=generic \
--remove-key=PrefersNonDefaultGPU \
%{buildroot}%{_datadir}/applications/supertuxkart.desktop
printf '\n\n[X-Sailjail]\nOrganizationName=%{orgname}\nApplicationName=%{appname}\nPermissions=Audio;Internet\n' \
>> %{buildroot}%{_datadir}/applications/supertuxkart.desktop
printf '\n\n[X-HarbourBackup]\nBackupPathList=~/.config/net.supertuxkart/supertuxkart/config-0.10/\n' \
>> %{buildroot}%{_datadir}/applications/supertuxkart.desktop

# Create a download link for the assets:
touch %{buildroot}%{_datadir}/applications/supertuxkart-asset-download.desktop
desktop-file-edit \
--set-name="STK Asset Download" \
--set-icon=supertuxkart \
--set-key=Type \
--set-value=Link \
--set-key=URL \
--set-value="https://github.com/supertuxkart/stk-assets-mobile/releases/download/%{version}%{betarelease}/stk-assets.zip" \
%{buildroot}%{_datadir}/applications/supertuxkart-asset-download.desktop

desktop-file-install --delete-original       \
  --dir %{buildroot}%{_datadir}/applications             \
   %{buildroot}%{_datadir}/applications/*.desktop

%fdupes  %{buildroot}/ %{_datadir}/%{name}

%if %{with angelscript}
%post -n libangelscript -p /sbin/ldconfig

%postun -n libangelscript -p /sbin/ldconfig
%endif

%files
%license COPYING
%{_bindir}/*
%{_datadir}/applications/*.desktop
%{_datadir}/icons/*/*/apps/*
%dir %{_datadir}/%{name}
%dir %{_datadir}/%{name}/lib
%{_datadir}/%{name}/lib/*
%exclude %{_datadir}/metainfo/net.supertuxkart.SuperTuxKart.metainfo.xml

%if %{with assets}
%files data
%{_datadir}/%{name}/data/
# separate packages, own the dir but not the content:
%dir %{_datadir}/%{name}/data/music
%dir %{_datadir}/%{name}/data/tracks
%dir %{_datadir}/%{name}/data/ttf
%exclude %{_datadir}/%{name}/data/music/*
%exclude %{_datadir}/%{name}/data/tracks/*
%exclude %{_datadir}/%{name}/data/ttf/*
# unnecessary:, TODO: identify and add more to exclude, like icons
%exclude %{_datadir}/%{name}/data/po/.gitattributes
%exclude %{_datadir}/%{name}/data/po/.gitignore
%exclude %{_datadir}/%{name}/data/po/update*.py
%exclude %{_datadir}/%{name}/data/optimize_data.sh
%exclude %{_datadir}/%{name}/data/po/*.pot

%files music
%{_datadir}/%{name}/data/music/*

%files tracks
%{_datadir}/%{name}/data/tracks/*

%files fonts
%{_datadir}/%{name}/data/ttf/*
%endif

%if %{with angelscript}
%files -n libangelscript
%{_prefix}/lib/libangelscript.so.*

%files -n libangelscript-devel
%{_includedir}/angelscript.h
%{_prefix}/lib/libangelscript.so
%{_prefix}/lib/cmake/Angelscript/
%endif
