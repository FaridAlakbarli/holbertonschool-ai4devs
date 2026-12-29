#!/bin/bash
# Check whether a given file exists and print a summary

TARGET_FILE="notes.txt"

echo "Checking for file: $TARGET_FILE"

if [ -f "$TARGET_FILE" ]; then
    LINE_COUNT=$(wc -l < "$TARGET_FILE")
    echo "File found!"
    echo "Total lines: $LINE_COUNT"
else
    echo "File not found."
    echo "Please create $TARGET_FILE first."
fi

echo "Check complete."
