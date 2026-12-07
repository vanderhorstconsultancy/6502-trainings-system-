#!/bin/sh
set -eu
for name in base.stl top.stl base.step top.step; do
 cat enclosure/"$name".xz.part* > "$name.xz"
 xz -t "$name.xz"
 xz -dc "$name.xz" > "$name"
done