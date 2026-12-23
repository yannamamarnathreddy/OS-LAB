#!/bin/bash

source_dir="."
backup_dir="Backup"
count=0

if [ ! -d "$backup_dir" ]
then
    mkdir "$backup_dir" || exit 1
    echo "Backup directory created"
else
    echo "Backup directory already exists"
fi

for file in "$source_dir"/*.txt
do
    if [ -f "$file" ]
    then
        if cp "$file" "$backup_dir/"
        then
            echo "Copied: $file"
            count=$((count + 1))
        fi
    fi
done

if [ "$count" -gt 0 ]
then
    echo "Backup completed"
    echo "Total files copied: $count"
else
    echo "No files were copied"
fi
