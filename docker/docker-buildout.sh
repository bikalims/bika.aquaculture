#!/bin/sh
set -eu
exec buildout "$@" 'buildout:parts=instance zeo plonesite console_scripts' \
    buildout:dev-eggs= buildout:allow-picked-versions=false \
    instance:http-address=8080 instance:wsgi=on 'instance:user=${buildout:user}' \
    instance:blob-storage=/data/blobstorage \
    instance:file-storage=/data/filestorage/Data.fs \
    zeo:blob-storage=/data/blobstorage zeo:file-storage=/data/filestorage/Data.fs
