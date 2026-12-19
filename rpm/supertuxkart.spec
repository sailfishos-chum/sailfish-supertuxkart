Name:       supertuxkart

# set this to %%{nil} if it's not a beta release:
# betarelease;-beta1
%define betarelease %{nil}

# set this so the data packages do not need to be updated when only the binary changed:
# we can't use %%version because OBS mangles that:
%define data_version 1.5
%global stk_datadir %{_datadir}/%{name}/data

%define orgname net.supertuxkart
%define appname supertuxkart
%define angelscript_sover 2.35.1
%define squish_sover 0.0
%define __provides_exclude_from ^%{_datadir}/%{name}/lib/.*$
%define __requires_exclude ^lib(squish|angelscript).*$

# enable SDL3's sdl2compat library instead of SDL2
%bcond_with sdl2compat
# per default this is installed.
# We remove it post-install - but if you need to package it,
# use the bcond::
%bcond_with  angelscript

# Some versions of the OBS builder do not generate a build-id, and rpmlint then
# chokes on this.
# Seen on: 4.5.0.24_aarch64 4.3.0.15_aarch64 4.2.0.21_aarch64

%if 0%{?sailfishos_version} <= 40500
%ifarch aarch64
%global _missing_build_ids_terminate_build 0
%endif
%endif

Summary:    3D Kart Racing Game
Version:    1.5
Release:    1
License:    GPLv3+
URL:        https://supertuxkart.net/Main_Page

# !! Release packages are ~650MB
#Source0:    https://github.com/supertuxkart/stk-code/releases/download/%%{version}/SuperTuxKart-%%{version}-src.tar.xz
#Source0:    https://github.com/supertuxkart/stk-code/archive/refs/tags/%%{version}%%{betarelease}.tar.gz
Source0:    %{name}-%{version}%{betarelease}.tar.gz
Source1:    %{name}.svg

# Lets do PatchN for upstream things
Patch1:       revert-1fb491f-disable-donation-button-on-mobile.patch

# Lets do Patch100 +N for Sailfish things
Patch100:     SailfishOS-Pulseaudio.patch
Patch101:     SailfishOS-SailJail.patch
Patch102:     SailfishOS-libhybris-TLS-workaround.patch
Patch103:     SailfishOS-recursive-data-dirs.patch
Patch104:     SailfishOS-sensors-tilt-steering.patch
Patch105:     SailfishOS-landscape.patch
Patch106:     SailfishOS-first-run-defaults.patch
Patch107:     SailfishOS-use-system-ca-bundle.patch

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
BuildRequires:  pkgconfig(xkbcommon)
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
BuildRequires:  pkgconfig(Qt5Sensors)
Requires:       qt5-qtsensors-plugin-sensorfw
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

The landscape rotation feature can be controlled with thid environment variable:

    STK_SFOS_ROTATION: 90 (default), 270, 0 = off.

If you have problems using the touch input, set STK_SFOS_TOUCH_DEBUG to any value.

We request the Camera permission, because that also grants access to the gyro
and accel Sensors.  Camera is not actually used by the App.

%if 0%{?_chum}
Title: SuperTuxKart
Type: desktop-application
PackagedBy: nephros and JimKnopfIoT
Categories:
 - Game
Custom:
  Repo: %{url}
  PackagingRepo: https://github.com/sailfishos-chum/sailfish-supertuxkart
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
AIRating: C
AINote: Some patches written by or assisted-by AI. Upstream policy or code not checked.
%endif



%package    data-fonts
Summary:    Game assets for %{name}
License:    OFL AND ASL 2.0 AND GPLv3 with exceptions
BuildArch:  noarch
AutoProv:   0
Requires:   %{name}-bin   = %{data_version}

Requires:   %{name}-data  = %{data_version}
Provides:   %{name}-data-fonts = %{data_version}

%description data-fonts
%{summary}.

%if 0%{?_chum}
Title: SuperTuxKart Font Data
Type: addon
PackagedBy: nephros and JimKnopfIoT
Categories:
 - Game
Custom:
  Repo: %{url}
  PackagingRepo: https://github.com/sailfishos-chum/sailfish-supertuxkart
PackageIcon: https://supertuxkart.net/assets/images/logo.png
AIRating: X
AINote: Upstream policy or code not checked.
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

%build
export CFLAGS="${CFLAGS} -DMESA_EGL_NO_X11_HEADERS -DEGL_NO_X11 -DSAILFISHOS"
export CXXFLAGS="${CXXFLAGS} -DMESA_EGL_NO_X11_HEADERS -DEGL_NO_X11 -DSAILFISHOS"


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
    -DCHECK_ASSETS=OFF \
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
    -DNO_SHADERC=ON \
    -DSAILFISHOS=ON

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
install -pm644 %{S:1} %{buildroot}%{_datadir}/icons/hicolor/scalable/apps/
for size in 86 108 128 172 256 512; do
sailfish_svg2png -z 1.0 -f rgba -s 1 1 1 1 1 1 ${size} %{buildroot}%{_datadir}/icons/hicolor/scalable/apps/ %{buildroot}%{_datadir}/icons/hicolor/${size}x${size}/apps/
done

# Edit the main .desktop file for Sailjail
# we need Sensors, but that is an internal permission.
# but, either Camera or Location pull in Sensors. So, request Camera.
desktop-file-edit  \
--set-key=Exec \
--set-value="/usr/bin/supertuxkart --no-console-log --log=4" \
--set-key=X-Nemo-Application-Type \
--set-value=generic \
--remove-key=PrefersNonDefaultGPU \
%{buildroot}%{_datadir}/applications/%{name}.desktop
printf '\n\n[X-Sailjail]\nOrganizationName=%{orgname}\nApplicationName=%{appname}\nPermissions=Audio;Internet;Camera\n' \
>> %{buildroot}%{_datadir}/applications/%{name}.desktop
printf '\n\n[X-HarbourBackup]\nBackupPathList=~/.config/net.supertuxkart/supertuxkart/config-0.10/\n' \
>> %{buildroot}%{_datadir}/applications/%{name}.desktop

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
# Game data: some we package, some is in the supertuxkart-data package:
%dir %{stk_datadir}
%doc %{stk_datadir}/CREDITS
# files in root:
%{stk_datadir}/*.xml
%{stk_datadir}/country_names.tsv
%{stk_datadir}/emoji_used.txt
%{stk_datadir}/localized_name.tsv
%{stk_datadir}/supertuxkart.1.5
%{stk_datadir}/thaidict.txt
# subdirs:
%{stk_datadir}/challenges/
%{stk_datadir}/gamerzilla/
%{stk_datadir}/gfx/
%{stk_datadir}/grandprix/
%{stk_datadir}/gui/
%{stk_datadir}/po
%{stk_datadir}/shaders/
%{stk_datadir}/skins/
%{stk_datadir}/replay/
# These should be in our subpackage:
%exclude %{stk_datadir}/ttf

# These are in the supertuxkart-data package:
#%%exclude %%{stk_datadir}/karts
#%%exclude %%{stk_datadir}/library
#%%exclude %%{stk_datadir}/models
#%%exclude %%{stk_datadir}/sfx
#%%exclude %%{stk_datadir}/textures
# These are in the supertuxkart-data subpackages:
#%%exclude %%{stk_datadir}/music
#%%exclude %%{stk_datadir}/tracks

# We don't need these:
%exclude %{_datadir}/metainfo/net.supertuxkart.SuperTuxKart.metainfo.xml
%exclude %{stk_datadir}/cacert.pem
%exclude %{stk_datadir}/SuperTuxKart-Info-iOS.plist
%exclude %{stk_datadir}/SuperTuxKart-Info.plist
%exclude %{stk_datadir}/supertuxkart.desktop
%exclude %{stk_datadir}/supertuxkart.icns
%exclude %{stk_datadir}/supertuxkart_1024.png
%exclude %{stk_datadir}/supertuxkart_128.png
%exclude %{stk_datadir}/supertuxkart_16.png
%exclude %{stk_datadir}/supertuxkart_256.jpg
%exclude %{stk_datadir}/supertuxkart_256.png
%exclude %{stk_datadir}/supertuxkart_32.png
%exclude %{stk_datadir}/supertuxkart_48.png
%exclude %{stk_datadir}/supertuxkart_512.png
%exclude %{stk_datadir}/supertuxkart_64.png
%exclude %{stk_datadir}/optimize_data.sh
%exclude %{stk_datadir}/po/.gitattributes
%exclude %{stk_datadir}/po/.gitignore
%exclude %{stk_datadir}/po/extract_strings_from_XML.py
%exclude %{stk_datadir}/po/update*.py
%exclude %{stk_datadir}/po/*.pot
%exclude %{stk_datadir}/skins/SKIN_MAKING.md

%files data-fonts
%dir %{stk_datadir}/ttf
%{stk_datadir}/ttf/*

%if %{with angelscript}
%files -n libangelscript
%{_prefix}/lib/libangelscript.so.*

%files -n libangelscript-devel
%{_includedir}/angelscript.h
%{_prefix}/lib/libangelscript.so
%{_prefix}/lib/cmake/Angelscript/
%endif

