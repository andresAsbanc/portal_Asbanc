#!/bin/bash

# Obtenemos los PIDs asociados con el puerto 8700
PIDS_8700=$(netstat -tuln | grep ':8700' | awk '{print $7}' | cut -d/ -f1)

# Obtenemos los PIDs asociados con el puerto 8000
PIDS_8000=$(netstat -tuln | grep ':8000' | awk '{print $7}' | cut -d/ -f1)

# Unimos ambos conjuntos de PIDs
ALL_PIDS=$(echo "$PIDS_8700 $PIDS_8000")

# Matamos cada proceso
for PID in $ALL_PIDS; do
    if [ -n "$PID" ]; then
        kill -9 $PID
        echo "Proceso $PID terminado"
    fi
done

echo "Todos los procesos asociados con los puertos 8700 y 8000 han sido terminados."
