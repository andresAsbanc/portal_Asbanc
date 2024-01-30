#!/bin/bash
cd /c/inetpub/wwwroot/asbanc/frontend
until npm run devUpdated; do
    echo "El servidor se ha caído con el código de salida $?. Reiniciando..." >&2
    sleep 1
done
