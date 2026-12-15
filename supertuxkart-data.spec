Name:       supertuxkart-data

# set this to %%{nil} if it's not a beta release:
# betarelease;-beta1
%define betarelease %{nil}
# set this so the data packages do not need to be updated when only the binary changed:
# we can't use %%version because OBS mangles that:
%define data_version 1.5

%global stk_datadir %{_datadir}/supertuxkart/data

Summary:    Game data assets for SuperTuxKart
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

BuildArch:  noarch

Requires:   supertuxkart-bin = %{data_version}

Requires:   %{name}-music  = %{data_version}
Requires:   %{name}-tracks = %{data_version}
Requires:   %{name}-fonts  = %{data_version}

Provides:   supertuxkart-data      = %{data_version}
Provides:   supertuxkart-data-lq   = %{data_version}
Conflicts:  supertuxkart-data-hq

%description
SuperTuxKart is a 3D open-source arcade racer with a variety of characters,
tracks, and modes to play.

This package contains the Low resolution assets suitable for mobile use.
You can download higher quality ones and use them instead. A link to the download
location is provided as a Launcher icon.

WARNING: This will require about 200MB on the root partition!

%if 0%{?_chum}
Title: SuperTuxKart Data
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

%package music
Summary:    Game data assets for SuperTuxKart
License:    GPLv3+ and CC-BY and CC-BY-SA and Public Domain
Group:      Games
BuildArch:  noarch
AutoProv:   0
Requires:   supertuxkart-bin = %{data_version}
Requires:   supertuxkart-data = %{data_version}

Provides:   %{name}-music = %{data_version}
Provides:   %{name}-music-lq = %{data_version}
Conflicts:  %{name}-music-hq

%description music
%{summary}.

%if 0%{?_chum}
Title: SuperTuxKart Music Data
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


%package tracks
Summary:    Game data assets for SuperTuxKart
License:    GPLv3+ and CC-BY and CC-BY-SA and Public Domain
Group:      Games
BuildArch:  noarch
AutoProv:   0
Requires:   supertuxkart-bin = %{data_version}
Requires:   supertuxkart-data = %{data_version}

Provides:   %{name}-tracks = %{data_version}
Provides:   %{name}-tracks-lq = %{data_version}
Conflicts:  %{name}-tracks-hq

%description tracks
%{summary}.

%if 0%{?_chum}
Title: SuperTuxKart Track Data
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
%{_datadir}/icons/*/*/apps/*.png
%exclude %{_datadir}/icons/*/*/apps/*.svg
%{stk_datadir}/*
# separate packages, own the dir but not the content:
%dir %{stk_datadir}/music
%dir %{stk_datadir}/tracks
%exclude %{stk_datadir}/music/*
%exclude %{stk_datadir}/tracks/*

%files music
%{stk_datadir}/music/*

%files tracks
%{stk_datadir}/tracks/*
