#!/bin/zsh
# 사본을 A의 변경까지 담은 변경 목록과 함께 검사한다. verify_one_theme.py는 같은 폴더의 changes-<주제>.yaml을 읽으므로 임시 폴더에 둘을 나란히 둔다(작업 폴더의 변경 목록은 건드리지 않음).
W=${0:a:h}; D=$(mktemp -d); cp $W/_reviewB_or-anaphylaxis_after.yaml $D/after.yaml; cp $W/_reviewB_or-anaphylaxis_changes-merged.yaml $D/changes-or-anaphylaxis.yaml
python3 $W/../../../verify_one_theme.py or $D/after.yaml; R=$?; rm -rf $D; exit $R
