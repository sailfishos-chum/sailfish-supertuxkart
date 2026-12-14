
if [ -z "$1" ]; then
        printf 'USAGE: %d <<version>> <<outputfile>> [exclude]\n' "$0"
        printf 'Please specify a version.\n' >/dev/stderr
        exit 1
fi
version="$1"
if [ -z "$2" ]; then
        printf 'USAGE: %d <<version>> <<outputfile>> [exclude]\n' "$0"
        printf 'Please specify an output file!\n' >/dev/stderr
        exit 1
fi

version="$1"
out="$2"
exclude="false"

if [ !-z "$3" ]; then
        printf 'OK, generating an %%{exclude} version specify an output file!\n' >/dev/stderr
        exclude="true"
fi


if [ -e "${out}" ]; then
        printf 'Output file exists, refusing to overwrite!\n' >/dev/stderr
        exit 0
fi

tmpdir=$(mktemp -d)
pushd ${tmpdir} >/dev/null 2>/dev/null
printf 'Downloading, please wait...\n' >/dev/stderr
curl -s -LO https://github.com/supertuxkart/stk-assets-mobile/releases/download/${version}/stk-assets-lq.zip \
        && unzip -d unpack stk-assets-lq.zip \
        && find unpack -type f | sed 's/^unpack/%{stk_datadir}/' > _out.tmp
if [ "$exclude" = "true" ]; then
        sed 's/^%/%{exclude} %/' _out.tmp > "${out}"
else
        cat _out.tmp > "${out}"
fi
popd ${tmpdir} >/dev/null 2>/dev/null

printf 'Cleaning up temporary files...\n'
rm -rI ${tmpdir}

