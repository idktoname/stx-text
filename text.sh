#!/bin/bash
tmpfile=$(mktemp)
flag=$(python3 text.py "$1" "$tmpfile" | tail -n 1)
if [ "$flag" = "true" ]; then
    mv "$tmpfile" "$1"
    echo "Saved."
else
    rm "$tmpfile"
    echo "Canceled."
fi