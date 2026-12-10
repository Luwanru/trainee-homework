#!/bin/bash
dir="${1:-.}"
find "$dir" -name "*.txt" | wc -l
