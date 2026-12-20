#!/bin/bash
B=~/workspace/tools/blender-4.2.3-linux-x64/blender
GLB=staging-ual2/public/motion/ual/UAL2_Standard.glb
> b4_render_second.log
for spec in "Farm_Watering 0.25" "Farm_Watering 0.75" "Idle_No_Loop 0.25" "Idle_No_Loop 0.75" "Idle_Shield_Break 0.25" "Idle_Shield_Break 0.75" "Melee_Hook 0.25" "Melee_Hook 0.75" "TreeChopping_Loop 0.25" "TreeChopping_Loop 0.75" "Yes 0.25" "Yes 0.75"; do
  set -- $spec; clip=$1; frac=$2; tag=$(echo $frac | tr '.' '_')
  echo "=== $clip $frac" >> b4_render_second.log
  $B -b --python b4_render.py -- $GLB previews/b4-ual2-$clip-$tag.png $frac $clip diag 2>&1 | grep -E "ACTION_FRANGE|FRAME|WROTE|action not found" >> b4_render_second.log
done
echo DONE >> b4_render_second.log
