[app]
title = Forest Radar
package.name = forestradar
package.domain = org.ronu37
source.dir = .
source.include_exts = py,png,jpg,kv,atlas
version = 0.1
requirements = python3==3.11.6,hostpython3==3.11.6,kivy==2.3.0
orientation = portrait
fullscreen = 0
android.permissions = INTERNET
android.accept_sdk_license = True
android.ndk = 25b
android.api = 33
android.minapi = 21
android.archs = arm64-v8a

[buildozer]
log_level = 2
warn_on_root = 1

