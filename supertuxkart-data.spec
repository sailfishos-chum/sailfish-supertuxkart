Name:       supertuxkart-data

# set this to %%{nil} if it's not a beta release:
# betarelease;-beta1
%define betarelease %{nil}
# set this so the data packages do not need to be updated when only the binary changed:
# we can't use %%version because OBS mangles that:
%define data_version 1.5

%global stk_datadir %{_datadir}/supertuxkart/data

Summary:    Extra Game data and assets for %{name}
Version:    1.5
Release:    1
Group:      Games
License:    GPLv3+
URL:        https://supertuxkart.net/Main_Page

Source1:    https://github.com/supertuxkart/stk-assets-mobile/releases/download/%{version}%{betarelease}/stk-assets-lq.zip
Source2:    %{name}.svg
Source3:    %{name}-link.desktop

BuildRequires:  unzip
BuildRequires:  sailfish-svg2png
BuildRequires:  desktop-file-utils
BuildRequires:  fdupes

Requires:   %{name}-bin    = %{data_version}

Requires:   %{name}-music  = %{data_version}
Requires:   %{name}-tracks = %{data_version}
Requires:   %{name}-fonts  = %{data_version}

Provides:   %{name}-data   = %{data_version}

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

These are the Low resolution assets. You can download higher quality ones
and use them. A link to the download location is provided as a Launcher
icon.

%if 0%{?_chum}
Title: SuperTuxKart Data
Type: addon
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


%package -n music
Summary:    Extra Game data and assets for %{name}
License:    GPLv3+ and CC-BY and CC-BY-SA and Public Domain
Group:      Games
BuildArch:  noarch
AutoProv:   0
Requires:   %{name}-bin   = %{data_version}

Requires:   %{name}-data  = %{data_version}
Provides:   %{name}-music = %{data_version}

%description -n music
%{summary}.

%package -n tracks
Summary:    Extra Game data and assets for %{name}
License:    GPLv3+ and CC-BY and CC-BY-SA and Public Domain
Group:      Games
BuildArch:  noarch
AutoProv:   0
Requires:   %{name}-bin    = %{data_version}

Requires:   %{name}-data   = %{data_version}
Provides:   %{name}-tracks = %{data_version}

%description -n tracks
%{summary}.

%package -n fonts
Summary:    Extra Game data and assets for %{name}
License:    GPLv3+ and CC-BY and CC-BY-SA and Public Domain
Group:      Games
BuildArch:  noarch
AutoProv:   0
Requires:   %{name}-bin   = %{data_version}

Requires:   %{name}-data  = %{data_version}
Provides:   %{name}-fonts = %{data_version}

%description -n fonts
%{summary}.

%prep
%__unzip -qq -d data %{S:1}

%build

%install
install -d %{buildroot}/%{stk_datadir}/
cp -r data/* %{buildroot}/%{stk_datadir}/

# generate some icons
rm -rf %{buildroot}%{_datadir}/icons/hicolor
install -d %{buildroot}%{_datadir}/icons/hicolor/scalable/apps/
install -pm644 %{S:2} %{buildroot}%{_datadir}/icons/hicolor/scalable/apps/
for size in 86 108 128 172 256 512; do
sailfish_svg2png -z 1.0 -f rgba -s 1 1 1 1 1 1 ${size} %{buildroot}%{_datadir}/icons/hicolor/scalable/apps/ %{buildroot}%{_datadir}/icons/hicolor/${size}x${size}/apps/
done

# Create a download link for the assets:
install -d %{buildroot}%{_datadir}/applications/
install -Dpm644 %{S:3} %{buildroot}%{_datadir}/applications/

desktop-file-install --delete-original       \
  --dir %{buildroot}%{_datadir}/applications \
   %{buildroot}%{_datadir}/applications/*.desktop

%fdupes  %{buildroot}/%{stk_datadir}

%files
%{_datadir}/applications/supertuxkart-data-link.desktop
%{stk_datadir}/
# separate packages, own the dir but not the content:
%dir %{stk_datadir}/music
%dir %{stk_datadir}/tracks
%dir %{stk_datadir}/ttf
%exclude %{stk_datadir}/music/*
%exclude %{stk_datadir}/tracks/*
%exclude %{stk_datadir}/ttf/*
# unnecessary:, TODO: identify and add more to exclude, like icons
%exclude %{stk_datadir}/po/.gitattributes
%exclude %{stk_datadir}/po/.gitignore
%exclude %{stk_datadir}/po/update*.py
%exclude %{stk_datadir}/optimize_data.sh
%exclude %{stk_datadir}/po/*.pot

%files -n music
%{stk_datadir}/music/*

%files -n tracks
%{stk_datadir}/tracks/*

%files -n fonts
%{stk_datadir}/ttf/*
