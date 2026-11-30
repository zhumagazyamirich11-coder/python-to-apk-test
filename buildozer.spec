[app]
title = Chess Master
package.name = chessmaster
package.domain = org.test
source.dir = .
source.include_exts = py,png,jpg,kv,atlas
version = 0.1
requirements = python3,kivy,charset-normalizer==2.1.1
orientation = portrait
fullscreen = 1
android.permissions = INTERNET
android.archs = arm64-v8a
android.api = 33
android.minapi = 24
android.ndk = 25b
android.prebuild_install = pip install --no-binary :all: charset_normalizer
p4a.branch = master