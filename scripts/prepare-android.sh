#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
bash scripts/prepare-web.sh
[ -d node_modules ] || npm install
[ -d android ] || npx cap add android

# ไอคอนแอพ: หัวใจชมพูบนพื้นฟ้า
RES=android/app/src/main/res
mkdir -p $RES/drawable $RES/mipmap-anydpi-v26 $RES/values
cat > $RES/values/clover_icon_colors.xml <<'__X__'
<?xml version="1.0" encoding="utf-8"?>
<resources><color name="clover_icon_bg">#CFE9FF</color></resources>
__X__
cat > $RES/drawable/clover_icon_fg.xml <<'__X__'
<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="108dp" android:height="108dp" android:viewportWidth="48" android:viewportHeight="48">
  <group android:translateX="12" android:translateY="12" android:pivotX="12" android:pivotY="12" android:scaleX="1.25" android:scaleY="1.25">
    <path android:fillColor="#FF5FA8"
        android:pathData="M12,21.35l-1.45,-1.32C5.4,15.36 2,12.28 2,8.5 2,5.42 4.42,3 7.5,3c1.74,0 3.41,0.81 4.5,2.09C13.09,3.81 14.76,3 16.5,3 19.58,3 22,5.42 22,8.5c0,3.78 -3.4,6.86 -8.55,11.54L12,21.35z"/>
  </group>
</vector>
__X__
for n in ic_launcher ic_launcher_round; do
cat > $RES/mipmap-anydpi-v26/$n.xml <<'__X__'
<?xml version="1.0" encoding="utf-8"?>
<adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android">
  <background android:drawable="@color/clover_icon_bg"/>
  <foreground android:drawable="@drawable/clover_icon_fg"/>
</adaptive-icon>
__X__
done

npx cap sync android
