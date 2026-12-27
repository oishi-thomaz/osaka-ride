#!/bin/bash
# 使い方: prev.sh スクリプト クリップ 飛ばし 画質 倍率 [モード]
F0=0 STEP=$3 CLIP=$2 MODE=$6 python3 $1.py $4 $5 2>&1 | grep -E 'OK|Error|error|line [0-9]' | tail -${7:-14}
