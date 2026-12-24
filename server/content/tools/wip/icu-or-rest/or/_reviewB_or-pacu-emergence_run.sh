#!/bin/zsh
# 사본을 다시 만들고 검사까지 한 번에
cd "${0:A:h}"; T=or-pacu-emergence
python3 _reviewB_${T}_patch.py && python3 ../../../verify_one_theme.py or $PWD/_reviewB_${T}_verify/_reviewB_${T}_after.yaml
