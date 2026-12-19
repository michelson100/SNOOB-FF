[app]
title = SNOOB FF BLACK HEART
package.name = snoobff
package.domain = org.blackheart
source.dir = .
source.include_exts = py,json,png,jpg,kv
version = 2.0
requirements = python3==3.12.10,hostpython3==3.12.10,kivy
orientation = portrait
fullscreen = 0

android.api = 35
android.ndk = 25b
android.minapi = 26
android.archs = arm64-v8a
android.accept_sdk_license = True
android.sdk_path = /usr/local/lib/android/sdk
android.skip_update = True

[buildozer]
log_level = 2
warn_on_root = 1

