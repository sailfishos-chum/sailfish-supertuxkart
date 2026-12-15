# SuperTuxKart for Sailfish OS

This is a packaging repository for SuperTuxKart.

Read all about SuperTuxKart on its [Official Home Page](https://supertuxkart.net/Main_Page.html).

## Installing

Packages are distributed on
[SailfishOS:Chum](https://github.com/sailfishos-chum/main/blob/main/README.md)
and are best installed using the [Chum GUI Application](https://sailfishos-chum.github.io/apps/sailfishos-chum-gui/).

## Help and Discussion:

Please participate in [this thread](https://forum.sailfishos.org/t/22897) for
news about this package and help.

## Building

The repo is meant to be built using OBS at https://build.sailfishos.org using
the `tar_git` service.

This means the .spec files have some idiosynchrasies which may need to be
adapted to be able to build using something else, like the Sailfish SDK.

### Building on OBS

OBS can (and should) build both the main program as well as the assts from the
same (OBS) package source.

In addition to the `main` branch, there is a branch `stk-assets-lq` in this
repo which contains the .spec file and a couple of additional files for the
asset packages.

`stk-assets-lq` does not contain the source data zip file. This must be
downloaded from the correct release assets from
[stk-assets-mobile](https://github.com/supertuxkart/stk-assets-mobile) and
placed in the OBS package source.

The OBS package should also contain a `_service` file, containing one `tar_git`
service for each of the branches.

The OBS package should also contain a `_multibuild` file, adding the "flavor" for the assets:
```
<multibuild>
<flavor>supertuxkart-data</flavor>
</multibuild>
```

Your package source should then look like below iand is now ready to build:

```
_constraints
_multibuild
_service
stk-assets-lq.zip
... files created by tar_git ...
```

